from __future__ import annotations

import pandas as pd

from src.utils.io import ensure_dir, processed_dir, reports_dir


def _band(series: pd.Series, bins: list[float], labels: list[str]) -> pd.Categorical:
    return pd.cut(series, bins=bins, labels=labels, include_lowest=True, right=True)


def write_dashboard_extract() -> None:
    df = pd.read_parquet(processed_dir() / "olist" / "modeling_dataset.parquet")
    df = df.copy()

    df["order_purchase_timestamp"] = pd.to_datetime(df["order_purchase_timestamp"])
    df["order_purchase_date"] = df["order_purchase_timestamp"].dt.date.astype(str)
    df["order_purchase_month"] = df["order_purchase_timestamp"].dt.to_period("M").astype(str)
    df["purchase_weekday"] = df["order_purchase_timestamp"].dt.day_name()
    if "order_delivered_customer_date" in df.columns:
        df["order_delivered_customer_date"] = pd.to_datetime(df["order_delivered_customer_date"])
        df["delivery_date"] = df["order_delivered_customer_date"].dt.date.astype(str)
        df["delivery_weekday"] = df["order_delivered_customer_date"].dt.day_name()
    else:
        df["delivery_date"] = pd.NA
        df["delivery_weekday"] = pd.NA

    if {"order_delivered_customer_date", "order_estimated_delivery_date"}.issubset(df.columns):
        df["order_estimated_delivery_date"] = pd.to_datetime(df["order_estimated_delivery_date"])
        delay_days = (
            (df["order_delivered_customer_date"] - df["order_estimated_delivery_date"])
            .dt.total_seconds()
            .div(86400)
        )
        df["delay_days"] = delay_days.round(2)
    else:
        df["delay_days"] = pd.NA

    df["late_delay_days"] = df["delay_days"].where(df["late_delivery"].eq(1), 0).clip(lower=0)
    df["avg_delay_days_late_only"] = (
        round(df["late_delay_days"].sum() / df["late_delivery"].sum(), 2)
        if df["late_delivery"].sum()
        else 0
    )
    df["on_time_delivery"] = 1 - df["late_delivery"]

    df["payment_value"] = df["payment_value"].fillna(0.0)
    df["freight_value_sum"] = df.get("freight_value_sum", pd.Series(0.0, index=df.index)).fillna(0.0)
    denom = df["payment_value"].replace(0, pd.NA)
    df["freight_ratio"] = (df["freight_value_sum"] / denom).fillna(0.0).round(4)

    price_bins = [-0.01, 50, 100, 200, 500, 1000, float("inf")]
    price_labels = ["<=50", "50-100", "100-200", "200-500", "500-1000", "1000+"]
    df["price_band"] = _band(df["payment_value"], price_bins, price_labels).astype(str)

    freight_bins = [-0.01, 0.05, 0.10, 0.20, 0.50, float("inf")]
    freight_labels = ["<=5%", "5-10%", "10-20%", "20-50%", "50%+"]
    df["freight_ratio_band"] = _band(df["freight_ratio"], freight_bins, freight_labels).astype(str)

    keep_cols = [
        "order_id",
        "order_purchase_date",
        "order_purchase_month",
        "purchase_weekday",
        "delivery_date",
        "delivery_weekday",
        "customer_state",
        "primary_seller_state",
        "payment_value",
        "items_price_sum",
        "freight_value_sum",
        "item_count",
        "num_sellers",
        "review_score",
        "late_delivery",
        "on_time_delivery",
        "delay_days",
        "late_delay_days",
        "avg_delay_days_late_only",
        "freight_ratio",
        "price_band",
        "freight_ratio_band",
    ]
    extract = df[[c for c in keep_cols if c in df.columns]].copy()

    out_dir = ensure_dir(reports_dir() / "exports")
    extract.to_parquet(out_dir / "olist_dashboard_extract.parquet", index=False)
    # CSV is optional for Tableau compatibility; parquet is the contract.
    extract.to_csv(out_dir / "olist_dashboard_extract.csv", index=False)
