# Dashboard recommendations (Tableau Public)

## Dashboard goal
Create an **executive + operations** dashboard that is skimmable in under 60 seconds.

## Pages (recommended)

### 1) Executive overview
- KPI tiles: On-time rate, Late rate, Avg delay days (late only), AOV
- Trend: late rate over time
- Map or bar: late rate by customer state (top 10)

### 2) Operational drivers
- Price band vs late rate
- Freight ratio band vs late rate
- Weekday vs late rate
- Customer state × seller state heatmap (focus on top states)

### 3) Model insights (optional, lightweight)
- Baseline vs RF performance table
- Top 10 drivers (feature importance) with tooltips

## Interactivity (minimal but high value)
- Filters: date range, customer state, payment type (if used)
- Hover tooltips: definition + sample size (n)

## Data contract
Use a single extract produced by the pipeline:
- `reports/exports/olist_dashboard_extract.parquet`

For faster Tableau Desktop building, use chart-ready helper files:
- `reports/tableau/kpi_summary.csv`
- `reports/tableau/late_rate_trend_monthly.csv`
- `reports/tableau/regional_late_delivery.csv`
- `reports/tableau/price_band_late_rate.csv`
- `reports/tableau/freight_ratio_late_rate.csv`
- `reports/tableau/weekday_late_rate.csv`
- `reports/tableau/customer_seller_lane_heatmap.csv`
- `reports/tableau/model_metrics.csv`
- `reports/tableau/feature_importance_top15.csv`
