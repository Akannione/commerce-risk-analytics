from __future__ import annotations

from pathlib import Path

import pandas as pd

from src.utils.io import ensure_dir, processed_dir


def build_olist_modeling_dataset() -> Path:
    base = processed_dir() / "olist"
    orders = pd.read_parquet(base / "olist_orders_dataset.parquet")
    customers = pd.read_parquet(base / "olist_customers_dataset.parquet")
    payments = pd.read_parquet(base / "olist_order_payments_dataset.parquet")
    reviews = pd.read_parquet(base / "olist_order_reviews_dataset.parquet")
    order_items = pd.read_parquet(base / "olist_order_items_dataset.parquet")
    sellers = pd.read_parquet(base / "olist_sellers_dataset.parquet")

    orders["order_delivered_customer_date"] = pd.to_datetime(
        orders["order_delivered_customer_date"]
    )
    orders["order_estimated_delivery_date"] = pd.to_datetime(
        orders["order_estimated_delivery_date"]
    )

    df = orders.merge(customers, on="customer_id", how="left")

    payment_summary = payments.groupby("order_id", as_index=False)["payment_value"].sum()
    df = df.merge(payment_summary, on="order_id", how="left")

    review_summary = reviews.groupby("order_id", as_index=False)["review_score"].mean()
    df = df.merge(review_summary, on="order_id", how="left")

    item_summary = (
        order_items.groupby("order_id", as_index=False)
        .agg(
            item_count=("order_item_id", "count"),
            items_price_sum=("price", "sum"),
            freight_value_sum=("freight_value", "sum"),
        )
        .reset_index(drop=True)
    )
    df = df.merge(item_summary, on="order_id", how="left")

    items_with_seller_state = order_items.merge(
        sellers[["seller_id", "seller_state"]], on="seller_id", how="left"
    )
    seller_state_mode = (
        items_with_seller_state.groupby("order_id")["seller_state"]
        .agg(lambda s: s.mode().iloc[0] if not s.mode().empty else "UNKNOWN")
        .reset_index(name="primary_seller_state")
    )
    num_sellers = (
        items_with_seller_state.groupby("order_id")["seller_id"]
        .nunique()
        .reset_index(name="num_sellers")
    )
    df = df.merge(seller_state_mode, on="order_id", how="left").merge(
        num_sellers, on="order_id", how="left"
    )

    df["late_delivery"] = (
        df["order_delivered_customer_date"] > df["order_estimated_delivery_date"]
    ).astype(int)

    out_dir = ensure_dir(processed_dir() / "olist")
    out_path = out_dir / "modeling_dataset.parquet"
    df.to_parquet(out_path, index=False)
    return out_path
