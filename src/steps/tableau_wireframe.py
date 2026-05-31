from __future__ import annotations

from html import escape

import pandas as pd

from src.utils.io import ensure_dir, project_root, reports_dir


def _table(path: str, columns: list[str], limit: int = 8) -> str:
    df = pd.read_csv(reports_dir() / "tableau" / path).head(limit)
    header = "".join(f"<th>{escape(col)}</th>" for col in columns)
    rows = []
    for _, row in df.iterrows():
        cells = "".join(f"<td>{escape(str(row.get(col, '')))}</td>" for col in columns)
        rows.append(f"<tr>{cells}</tr>")
    return f"<table><thead><tr>{header}</tr></thead><tbody>{''.join(rows)}</tbody></table>"


def write_tableau_wireframe() -> None:
    out_dir = ensure_dir(project_root() / "dashboards" / "tableau")
    kpi = pd.read_csv(reports_dir() / "tableau" / "kpi_summary.csv").iloc[0]

    html = f"""<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>Olist Late Delivery Dashboard Wireframe</title>
  <style>
    body {{ font-family: Arial, sans-serif; margin: 32px; color: #1f2933; }}
    h1, h2 {{ margin: 0 0 16px; }}
    section {{ border-top: 1px solid #d9dee3; padding: 24px 0; }}
    .grid {{ display: grid; grid-template-columns: repeat(4, minmax(0, 1fr)); gap: 12px; }}
    .card {{ border: 1px solid #d9dee3; border-radius: 6px; padding: 16px; }}
    .label {{ font-size: 12px; color: #52616b; text-transform: uppercase; }}
    .value {{ font-size: 28px; font-weight: 700; margin-top: 8px; }}
    table {{ width: 100%; border-collapse: collapse; margin-top: 12px; font-size: 13px; }}
    th, td {{ border-bottom: 1px solid #e7ebef; text-align: left; padding: 8px; }}
    th {{ background: #f5f7f9; }}
  </style>
</head>
<body>
  <h1>Olist Late Delivery Intelligence</h1>
  <p>Use this wireframe as the Tableau layout target. Source files live in <code>reports/tableau/</code>.</p>

  <section>
    <h2>Executive Overview</h2>
    <div class="grid">
      <div class="card"><div class="label">On-time rate</div><div class="value">{kpi['on_time_rate']:.1%}</div></div>
      <div class="card"><div class="label">Late delivery rate</div><div class="value">{kpi['late_delivery_rate']:.1%}</div></div>
      <div class="card"><div class="label">Avg delay days</div><div class="value">{kpi['avg_delay_days_late_only']:.1f}</div></div>
      <div class="card"><div class="label">AOV</div><div class="value">${kpi['aov']:.2f}</div></div>
    </div>
    <h3>Late rate trend</h3>
    {_table("late_rate_trend_monthly.csv", ["order_purchase_month", "orders", "late_delivery_rate", "on_time_rate"])}
    <h3>Regional late delivery</h3>
    {_table("regional_late_delivery.csv", ["customer_state", "orders", "late_delivery_rate", "avg_delay_days_late_only"])}
  </section>

  <section>
    <h2>Operational Drivers</h2>
    <h3>Price band</h3>
    {_table("price_band_late_rate.csv", ["price_band", "orders", "late_delivery_rate", "aov"])}
    <h3>Freight ratio</h3>
    {_table("freight_ratio_late_rate.csv", ["freight_ratio_band", "orders", "late_delivery_rate", "aov"])}
    <h3>Delivery weekday</h3>
    {_table("weekday_late_rate.csv", ["delivery_weekday", "orders", "late_delivery_rate", "avg_delay_days_late_only"])}
    <h3>Customer state x seller state</h3>
    {_table("customer_seller_lane_heatmap.csv", ["customer_state", "primary_seller_state", "orders", "late_delivery_rate"])}
  </section>

  <section>
    <h2>Model Insights</h2>
    <h3>Model comparison</h3>
    {_table("model_metrics.csv", ["model", "roc_auc", "pr_auc", "precision", "recall", "f1"])}
    <h3>Feature importance</h3>
    {_table("feature_importance_top15.csv", list(pd.read_csv(reports_dir() / "tableau" / "feature_importance_top15.csv").columns), 15)}
  </section>
</body>
</html>
"""
    (out_dir / "tableau_dashboard_wireframe.html").write_text(html, encoding="utf-8")

