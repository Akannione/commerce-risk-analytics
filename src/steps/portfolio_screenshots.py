from __future__ import annotations

import matplotlib

matplotlib.use("Agg")

import matplotlib.pyplot as plt
import pandas as pd

from src.utils.io import ensure_dir, project_root, reports_dir


SCREENSHOT_DIR = project_root() / "dashboards" / "tableau" / "screenshots"


def _read_tableau_csv(name: str) -> pd.DataFrame:
    return pd.read_csv(reports_dir() / "tableau" / name)


def _pct_axis(ax) -> None:
    ax.yaxis.set_major_formatter(lambda value, _: f"{value:.0%}")


def _save(fig, filename: str) -> None:
    out_dir = ensure_dir(SCREENSHOT_DIR)
    fig.tight_layout()
    fig.savefig(out_dir / filename, dpi=180, bbox_inches="tight")
    plt.close(fig)


def write_executive_overview_screenshot() -> None:
    kpi = _read_tableau_csv("kpi_summary.csv").iloc[0]
    trend = _read_tableau_csv("late_rate_trend_monthly.csv")
    region = _read_tableau_csv("regional_late_delivery.csv").head(10)

    fig = plt.figure(figsize=(14, 9))
    grid = fig.add_gridspec(3, 4, height_ratios=[0.9, 2.2, 2.2])
    fig.suptitle("Olist Late Delivery Intelligence", fontsize=20, fontweight="bold", x=0.02, ha="left")

    kpis = [
        ("On-time rate", f"{kpi['on_time_rate']:.1%}"),
        ("Late delivery rate", f"{kpi['late_delivery_rate']:.1%}"),
        ("Avg delay days", f"{kpi['avg_delay_days_late_only']:.1f}"),
        ("AOV", f"${kpi['aov']:.2f}"),
    ]
    for index, (label, value) in enumerate(kpis):
        ax = fig.add_subplot(grid[0, index])
        ax.axis("off")
        ax.text(0, 0.68, label.upper(), fontsize=10, color="#52616b")
        ax.text(0, 0.08, value, fontsize=24, fontweight="bold", color="#1f2933")

    ax_trend = fig.add_subplot(grid[1, :])
    ax_trend.plot(trend["order_purchase_month"], trend["late_delivery_rate"], color="#2E86AB", linewidth=2.5)
    ax_trend.set_title("Late Delivery Rate Trend", loc="left", fontsize=14, fontweight="bold")
    ax_trend.set_ylabel("Late rate")
    ax_trend.tick_params(axis="x", rotation=45)
    _pct_axis(ax_trend)

    ax_region = fig.add_subplot(grid[2, :])
    ax_region.barh(region["customer_state"], region["late_delivery_rate"], color="#2E86AB")
    ax_region.invert_yaxis()
    ax_region.set_title("Highest Late Delivery States", loc="left", fontsize=14, fontweight="bold")
    ax_region.set_xlabel("Late rate")
    ax_region.xaxis.set_major_formatter(lambda value, _: f"{value:.0%}")

    _save(fig, "executive_overview.png")


def write_operational_drivers_screenshot() -> None:
    price = _read_tableau_csv("price_band_late_rate.csv")
    freight = _read_tableau_csv("freight_ratio_late_rate.csv")
    weekday = _read_tableau_csv("weekday_late_rate.csv")
    lane = _read_tableau_csv("customer_seller_lane_heatmap.csv")
    price["price_band"] = price["price_band"].fillna("Unknown").astype(str)
    freight["freight_ratio_band"] = freight["freight_ratio_band"].fillna("Unknown").astype(str)
    weekday["delivery_weekday"] = weekday["delivery_weekday"].fillna("Unknown").astype(str)
    lane["customer_state"] = lane["customer_state"].fillna("Unknown").astype(str)
    lane["primary_seller_state"] = lane["primary_seller_state"].fillna("Unknown").astype(str)

    fig = plt.figure(figsize=(14, 10))
    grid = fig.add_gridspec(2, 2)
    fig.suptitle("Operational Drivers", fontsize=20, fontweight="bold", x=0.02, ha="left")

    ax_price = fig.add_subplot(grid[0, 0])
    ax_price.bar(price["price_band"], price["late_delivery_rate"], color="#2E86AB")
    ax_price.set_title("Price Band vs Late Rate", loc="left", fontweight="bold")
    ax_price.tick_params(axis="x", rotation=30)
    _pct_axis(ax_price)

    ax_freight = fig.add_subplot(grid[0, 1])
    ax_freight.bar(freight["freight_ratio_band"], freight["late_delivery_rate"], color="#6C757D")
    ax_freight.set_title("Freight Ratio vs Late Rate", loc="left", fontweight="bold")
    _pct_axis(ax_freight)

    ax_weekday = fig.add_subplot(grid[1, 0])
    ax_weekday.bar(weekday["delivery_weekday"], weekday["late_delivery_rate"], color="#2E86AB")
    ax_weekday.set_title("Weekday vs Late Rate", loc="left", fontweight="bold")
    ax_weekday.tick_params(axis="x", rotation=30)
    _pct_axis(ax_weekday)

    ax_lane = fig.add_subplot(grid[1, 1])
    pivot = lane.pivot(
        index="customer_state",
        columns="primary_seller_state",
        values="late_delivery_rate",
    )
    image = ax_lane.imshow(pivot.fillna(0), cmap="Reds", aspect="auto")
    ax_lane.set_title("Customer State x Seller State", loc="left", fontweight="bold")
    ax_lane.set_xticks(range(len(pivot.columns)))
    ax_lane.set_xticklabels(pivot.columns, rotation=45, ha="right", fontsize=8)
    ax_lane.set_yticks(range(len(pivot.index)))
    ax_lane.set_yticklabels(pivot.index, fontsize=8)
    fig.colorbar(image, ax=ax_lane, fraction=0.046, pad=0.04)

    _save(fig, "operational_drivers.png")


def write_model_insights_screenshot() -> None:
    metrics = _read_tableau_csv("model_metrics.csv")
    metrics = metrics.copy()
    metrics["model"] = metrics["model"].replace(
        {
            "logistic_regression": "Logistic Reg.",
            "random_forest": "Random Forest",
        }
    )
    importance = _read_tableau_csv("feature_importance_top15.csv")
    feature_col, value_col = importance.columns[0], importance.columns[-1]
    importance = importance.sort_values(value_col, ascending=True).tail(12)

    fig = plt.figure(figsize=(15, 8))
    grid = fig.add_gridspec(1, 2, width_ratios=[1, 1.4])
    fig.suptitle("Model Insights", fontsize=20, fontweight="bold", x=0.02, ha="left")

    ax_metrics = fig.add_subplot(grid[0, 0])
    ax_metrics.axis("off")
    display = metrics[["model", "roc_auc", "pr_auc", "precision", "recall", "f1"]].round(3)
    table = ax_metrics.table(
        cellText=display.values,
        colLabels=display.columns,
        cellLoc="center",
        loc="center",
        colWidths=[0.28, 0.14, 0.14, 0.16, 0.14, 0.14],
    )
    table.auto_set_font_size(False)
    table.set_fontsize(9)
    table.scale(1, 1.6)
    ax_metrics.set_title("Baseline vs Random Forest", loc="left", fontweight="bold")

    ax_importance = fig.add_subplot(grid[0, 1])
    ax_importance.barh(importance[feature_col], importance[value_col], color="#2E86AB")
    ax_importance.set_title("Top Feature Importance", loc="left", fontweight="bold")
    ax_importance.set_xlabel("Importance")

    _save(fig, "model_insights.png")


def write_portfolio_screenshots() -> None:
    write_executive_overview_screenshot()
    write_operational_drivers_screenshot()
    write_model_insights_screenshot()
