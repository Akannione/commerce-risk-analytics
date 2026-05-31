from __future__ import annotations

import json
from pathlib import Path

import pandas as pd

from src.utils.io import ensure_dir, reports_dir


TABLEAU_DIR = reports_dir() / "tableau"


def _rate_table(df: pd.DataFrame, dimensions: list[str]) -> pd.DataFrame:
    grouped = (
        df.groupby(dimensions, dropna=False)
        .agg(
            orders=("order_id", "nunique"),
            late_delivery_rate=("late_delivery", "mean"),
            on_time_rate=("on_time_delivery", "mean"),
            avg_delay_days_late_only=("late_delay_days", lambda s: s[s > 0].mean()),
            aov=("payment_value", "mean"),
            avg_review_score=("review_score", "mean"),
        )
        .reset_index()
    )
    grouped["late_delivery_rate"] = grouped["late_delivery_rate"].round(4)
    grouped["on_time_rate"] = grouped["on_time_rate"].round(4)
    grouped["avg_delay_days_late_only"] = grouped["avg_delay_days_late_only"].round(2)
    grouped["aov"] = grouped["aov"].round(2)
    grouped["avg_review_score"] = grouped["avg_review_score"].round(2)
    return grouped


def _write_csv(df: pd.DataFrame, path: Path) -> str:
    df.to_csv(path, index=False)
    return str(path.relative_to(reports_dir().parent))


def write_tableau_package() -> None:
    exports_dir = reports_dir() / "exports"
    extract_path = exports_dir / "olist_dashboard_extract.parquet"
    df = pd.read_parquet(extract_path)

    out_dir = ensure_dir(TABLEAU_DIR)

    kpi = pd.DataFrame(
        [
            {
                "orders": df["order_id"].nunique(),
                "on_time_rate": round(df["on_time_delivery"].mean(), 4),
                "late_delivery_rate": round(df["late_delivery"].mean(), 4),
                "avg_delay_days_late_only": round(df.loc[df["late_delivery"].eq(1), "late_delay_days"].mean(), 2),
                "aov": round(df["payment_value"].mean(), 2),
                "avg_review_score": round(df["review_score"].mean(), 2),
            }
        ]
    )

    trend = _rate_table(df, ["order_purchase_month"])
    state = _rate_table(df, ["customer_state"]).sort_values(
        ["late_delivery_rate", "orders"], ascending=[False, False]
    )
    price = _rate_table(df, ["price_band"])
    freight = _rate_table(df, ["freight_ratio_band"])
    weekday = _rate_table(df, ["delivery_weekday"])

    top_customers = df["customer_state"].value_counts().head(12).index
    top_sellers = df["primary_seller_state"].value_counts().head(12).index
    lane = _rate_table(
        df[
            df["customer_state"].isin(top_customers)
            & df["primary_seller_state"].isin(top_sellers)
        ],
        ["customer_state", "primary_seller_state"],
    )

    model_metrics = pd.read_csv(exports_dir / "model_metrics.csv")
    feature_importance = pd.read_csv(exports_dir / "feature_importance_top15.csv")

    files = {
        "kpi_summary": _write_csv(kpi, out_dir / "kpi_summary.csv"),
        "late_rate_trend_monthly": _write_csv(trend, out_dir / "late_rate_trend_monthly.csv"),
        "regional_late_delivery": _write_csv(state, out_dir / "regional_late_delivery.csv"),
        "price_band_late_rate": _write_csv(price, out_dir / "price_band_late_rate.csv"),
        "freight_ratio_late_rate": _write_csv(freight, out_dir / "freight_ratio_late_rate.csv"),
        "weekday_late_rate": _write_csv(weekday, out_dir / "weekday_late_rate.csv"),
        "customer_seller_lane_heatmap": _write_csv(lane, out_dir / "customer_seller_lane_heatmap.csv"),
        "model_metrics": _write_csv(model_metrics, out_dir / "model_metrics.csv"),
        "feature_importance_top15": _write_csv(feature_importance, out_dir / "feature_importance_top15.csv"),
    }

    manifest = {
        "dashboard": "Olist Late Delivery Intelligence",
        "sections": ["Executive Overview", "Operational Drivers", "Model Insights"],
        "primary_extract": "reports/exports/olist_dashboard_extract.parquet",
        "tableau_files": files,
        "recommended_workbook_name": "olist_late_delivery_intelligence.twbx",
    }
    (out_dir / "manifest.json").write_text(json.dumps(manifest, indent=2), encoding="utf-8")

