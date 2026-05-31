from __future__ import annotations

from pathlib import Path

import os

from src.utils.io import ensure_dir, reports_dir

# Ensure matplotlib can write its cache/config in sandboxed environments.
os.environ.setdefault("MPLCONFIGDIR", str(ensure_dir(reports_dir() / ".mplconfig")))

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns


def _style() -> None:
    plt.style.use("seaborn-v0_8-whitegrid")
    plt.rcParams.update(
        {
            "figure.figsize": (12, 7),
            "axes.titlesize": 16,
            "axes.labelsize": 12,
        }
    )


def _bar(df: pd.DataFrame, x: str, y: str, title: str, out: Path) -> None:
    _style()
    ax = df.plot(kind="bar", x=x, y=y, legend=False, color="#2E86AB")
    ax.set_title(title)
    ax.set_xlabel("")
    ax.set_ylabel(y)
    plt.xticks(rotation=45, ha="right")
    plt.tight_layout()
    plt.savefig(out, dpi=160)
    plt.close()


def write_standard_figures() -> None:
    tables_dir = reports_dir() / "tables"
    fig_dir = ensure_dir(reports_dir() / "figures")

    mappings = [
        (
            tables_dir / "late_delivery_by_price_band.csv",
            "price_band",
            "late_delivery_rate",
            "Late delivery rate by price band",
            fig_dir / "late_delivery_by_price_band.png",
        ),
        (
            tables_dir / "late_delivery_by_freight_ratio_band.csv",
            "freight_ratio_band",
            "late_delivery_rate",
            "Late delivery rate by freight ratio band",
            fig_dir / "late_delivery_by_freight_ratio_band.png",
        ),
        (
            tables_dir / "late_delivery_by_delivery_weekday.csv",
            "delivery_weekday",
            "late_delivery_rate",
            "Late delivery rate by delivery weekday",
            fig_dir / "late_delivery_by_delivery_weekday.png",
        ),
    ]

    for path, x, y, title, out in mappings:
        if not path.exists():
            continue
        df = pd.read_csv(path)
        _bar(df, x=x, y=y, title=title, out=out)

    lane_path = tables_dir / "late_delivery_lane_heatmap.csv"
    if lane_path.exists():
        _style()
        lanes = pd.read_csv(lane_path)
        pivot = lanes.pivot(
            index="customer_state", columns="primary_seller_state", values="late_delivery_rate"
        )
        plt.figure(figsize=(12, 9))
        sns.heatmap(pivot, cmap="Reds", linewidths=0.5, linecolor="white")
        plt.title("Late delivery rate by lane (customer_state × seller_state)")
        plt.tight_layout()
        plt.savefig(fig_dir / "late_delivery_lane_heatmap.png", dpi=160)
        plt.close()
