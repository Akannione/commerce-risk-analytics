from __future__ import annotations

from dataclasses import asdict, dataclass
from pathlib import Path

import numpy as np
import pandas as pd
from sklearn.compose import ColumnTransformer
from sklearn.ensemble import RandomForestClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import (
    average_precision_score,
    confusion_matrix,
    precision_recall_fscore_support,
    roc_auc_score,
)
from sklearn.model_selection import train_test_split
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import OneHotEncoder, StandardScaler

from src.utils.io import ensure_dir, processed_dir, reports_dir


@dataclass(frozen=True)
class ModelMetrics:
    model: str
    roc_auc: float
    pr_auc: float
    precision: float
    recall: float
    f1: float
    threshold: float


def _prepare_xy(df: pd.DataFrame) -> tuple[pd.DataFrame, pd.Series]:
    # Keep features simple and low-leakage for portfolio purposes.
    data = df.copy()
    data["order_purchase_timestamp"] = pd.to_datetime(data["order_purchase_timestamp"])
    data["purchase_dow"] = data["order_purchase_timestamp"].dt.dayofweek
    data["purchase_hour"] = data["order_purchase_timestamp"].dt.hour

    features = [
        "payment_value",
        "items_price_sum",
        "freight_value_sum",
        "item_count",
        "num_sellers",
        "customer_state",
        "primary_seller_state",
        "purchase_dow",
        "purchase_hour",
    ]
    present = [c for c in features if c in data.columns]
    X = data[present].copy()
    X = X.fillna(
        {
            "payment_value": 0.0,
            "items_price_sum": 0.0,
            "freight_value_sum": 0.0,
            "item_count": 0,
            "num_sellers": 0,
            "customer_state": "UNKNOWN",
            "primary_seller_state": "UNKNOWN",
        }
    )
    y = data["late_delivery"].astype(int)
    return X, y


def _build_preprocessor(categorical: list[str], numeric: list[str]) -> ColumnTransformer:
    transformers = []
    if categorical:
        transformers.append(("cat", OneHotEncoder(handle_unknown="ignore"), categorical))
    if numeric:
        transformers.append(("num", StandardScaler(), numeric))
    return ColumnTransformer(transformers=transformers)


def _evaluate_probabilities(
    y_true: np.ndarray, y_prob: np.ndarray, threshold: float
) -> tuple[float, float, float, float, float]:
    roc = float(roc_auc_score(y_true, y_prob))
    pr = float(average_precision_score(y_true, y_prob))
    y_pred = (y_prob >= threshold).astype(int)
    precision, recall, f1, _ = precision_recall_fscore_support(
        y_true, y_pred, average="binary", zero_division=0
    )
    return roc, pr, float(precision), float(recall), float(f1)


def train_models_and_export(threshold: float = 0.5, random_state: int = 42) -> None:
    df = pd.read_parquet(processed_dir() / "olist" / "modeling_dataset.parquet")
    X, y = _prepare_xy(df)

    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=random_state, stratify=y
    )

    categorical = [c for c in ["customer_state", "primary_seller_state"] if c in X.columns]
    numeric = [c for c in X.columns if c not in categorical]
    pre = _build_preprocessor(categorical, numeric)

    models: list[tuple[str, Pipeline]] = [
        (
            "logistic_regression",
            Pipeline(
                steps=[
                    ("pre", pre),
                    (
                        "clf",
                        LogisticRegression(max_iter=200, class_weight="balanced"),
                    ),
                ]
            ),
        ),
        (
            "random_forest",
            Pipeline(
                steps=[
                    ("pre", pre),
                    (
                        "clf",
                        RandomForestClassifier(
                            n_estimators=300,
                            random_state=random_state,
                            class_weight="balanced_subsample",
                            n_jobs=-1,
                        ),
                    ),
                ]
            ),
        ),
    ]

    metrics: list[ModelMetrics] = []
    confusion_rows: list[dict] = []

    for name, pipe in models:
        pipe.fit(X_train, y_train)
        y_prob = pipe.predict_proba(X_test)[:, 1]
        roc, pr, precision, recall, f1 = _evaluate_probabilities(
            y_test.to_numpy(), y_prob, threshold=threshold
        )
        metrics.append(
            ModelMetrics(
                model=name,
                roc_auc=roc,
                pr_auc=pr,
                precision=precision,
                recall=recall,
                f1=f1,
                threshold=threshold,
            )
        )
        tn, fp, fn, tp = confusion_matrix(y_test, (y_prob >= threshold).astype(int)).ravel()
        confusion_rows.append(
            {"model": name, "tn": int(tn), "fp": int(fp), "fn": int(fn), "tp": int(tp)}
        )

    out_metrics = ensure_dir(reports_dir() / "metrics")
    pd.DataFrame([asdict(m) for m in metrics]).to_csv(
        out_metrics / "late_delivery_model_metrics.csv", index=False
    )
    pd.DataFrame(confusion_rows).to_csv(
        out_metrics / "late_delivery_confusion_matrix.csv", index=False
    )
