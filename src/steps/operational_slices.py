from __future__ import annotations

import pandas as pd

from src.utils.io import ensure_dir, processed_dir, reports_dir


def _band(series: pd.Series, bins: list[float], labels: list[str]) -> pd.Categorical:
    return pd.cut(series, bins=bins, labels=labels, include_lowest=True, right=True)


def export_operational_slices() -> None:
    df = pd.read_parquet(processed_dir() / "olist" / "modeling_dataset.parquet")
    df = df.copy()

    df["payment_value"] = df["payment_value"].fillna(0.0)
    if "freight_value_sum" in df.columns:
        denom = df["payment_value"].replace(0, pd.NA)
        df["freight_ratio"] = (df["freight_value_sum"] / denom).fillna(0.0)
    else:
        df["freight_ratio"] = 0.0

    price_bins = [-0.01, 50, 100, 200, 500, 1000, float("inf")]
    price_labels = ["<=50", "50-100", "100-200", "200-500", "500-1000", "1000+"]
    df["price_band"] = _band(df["payment_value"], price_bins, price_labels)

    freight_bins = [-0.01, 0.05, 0.1, 0.2, 0.5, float("inf")]
    freight_labels = ["<=5%", "5-10%", "10-20%", "20-50%", "50%+"]
    df["freight_ratio_band"] = _band(df["freight_ratio"].fillna(0.0), freight_bins, freight_labels)

    df["order_delivered_customer_date"] = pd.to_datetime(df["order_delivered_customer_date"])
    df["delivery_weekday"] = df["order_delivered_customer_date"].dt.day_name()

    out_tables = ensure_dir(reports_dir() / "tables")

    (
        df.groupby("price_band", dropna=False)["late_delivery"]
        .mean()
        .reset_index(name="late_delivery_rate")
        .to_csv(out_tables / "late_delivery_by_price_band.csv", index=False)
    )

    (
        df.groupby("freight_ratio_band", dropna=False)["late_delivery"]
        .mean()
        .reset_index(name="late_delivery_rate")
        .to_csv(out_tables / "late_delivery_by_freight_ratio_band.csv", index=False)
    )

    (
        df.groupby("delivery_weekday", dropna=False)["late_delivery"]
        .mean()
        .reset_index(name="late_delivery_rate")
        .to_csv(out_tables / "late_delivery_by_delivery_weekday.csv", index=False)
    )

    (
        df.groupby("customer_state", dropna=False)["late_delivery"]
        .mean()
        .reset_index(name="late_delivery_rate")
        .sort_values("late_delivery_rate", ascending=False)
        .to_csv(out_tables / "late_delivery_by_customer_state.csv", index=False)
    )

    if "primary_seller_state" in df.columns:
        top_states = (
            df["customer_state"].value_counts().head(10).index.tolist()
            + df["primary_seller_state"].value_counts().head(10).index.tolist()
        )
        heat = (
            df[df["customer_state"].isin(top_states) & df["primary_seller_state"].isin(top_states)]
            .groupby(["customer_state", "primary_seller_state"], dropna=False)["late_delivery"]
            .mean()
            .reset_index(name="late_delivery_rate")
        )
        heat.to_csv(out_tables / "late_delivery_lane_heatmap.csv", index=False)
