from __future__ import annotations

from datetime import date
from pathlib import Path

import pandas as pd
from tableauhyperapi import (
    Connection,
    CreateMode,
    HyperProcess,
    Inserter,
    SqlType,
    TableDefinition,
    TableName,
    Telemetry,
)

from src.utils.io import ensure_dir, reports_dir


HYPER_PATH = reports_dir() / "exports" / "olist_dashboard_extract.hyper"


def _sql_type(column: str) -> SqlType:
    if column in {"order_purchase_date", "delivery_date"}:
        return SqlType.date()
    if column in {"late_delivery", "on_time_delivery"}:
        return SqlType.int()
    if column in {
        "payment_value",
        "items_price_sum",
        "freight_value_sum",
        "item_count",
        "num_sellers",
        "review_score",
        "delay_days",
        "late_delay_days",
        "avg_delay_days_late_only",
        "freight_ratio",
    }:
        return SqlType.double()
    return SqlType.text()


def _clean_value(value):
    if pd.isna(value):
        return None
    if isinstance(value, pd.Timestamp):
        return value.date()
    if isinstance(value, date):
        return value
    return value


def write_tableau_hyper_extract(output_path: Path = HYPER_PATH) -> None:
    csv_path = reports_dir() / "exports" / "olist_dashboard_extract.csv"
    if not csv_path.exists():
        return

    ensure_dir(output_path.parent)
    if output_path.exists():
        output_path.unlink()

    df = pd.read_csv(
        csv_path,
        parse_dates=["order_purchase_date", "delivery_date"],
        keep_default_na=False,
        na_values=[""],
    )

    table_name = TableName("Extract", "Extract")
    table = TableDefinition(
        table_name=table_name,
        columns=[
            TableDefinition.Column(column_name, _sql_type(column_name))
            for column_name in df.columns
        ],
    )

    with HyperProcess(
        telemetry=Telemetry.DO_NOT_SEND_USAGE_DATA_TO_TABLEAU
    ) as hyper:
        with Connection(
            endpoint=hyper.endpoint,
            database=str(output_path),
            create_mode=CreateMode.CREATE_AND_REPLACE,
        ) as connection:
            connection.catalog.create_schema("Extract")
            connection.catalog.create_table(table)
            with Inserter(connection, table) as inserter:
                inserter.add_rows(
                    [
                        [_clean_value(value) for value in row]
                        for row in df.itertuples(index=False, name=None)
                    ]
                )
                inserter.execute()
