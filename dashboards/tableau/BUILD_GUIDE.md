# Tableau Public build guide

This project automates the data prep and chart-ready exports. Tableau Desktop still requires final visual layout and publishing through the UI.

For the automation boundaries and workaround options, see:
- `docs/tableau_automation_strategy.md`

## Run automation first

```bash
./scripts/run_week2.sh
```

Equivalent:

```bash
make tableau
```

Generated Tableau files:
- `reports/exports/olist_dashboard_extract.parquet`
- `reports/tableau/kpi_summary.csv`
- `reports/tableau/late_rate_trend_monthly.csv`
- `reports/tableau/regional_late_delivery.csv`
- `reports/tableau/price_band_late_rate.csv`
- `reports/tableau/freight_ratio_late_rate.csv`
- `reports/tableau/weekday_late_rate.csv`
- `reports/tableau/customer_seller_lane_heatmap.csv`
- `reports/tableau/model_metrics.csv`
- `reports/tableau/feature_importance_top15.csv`
- `dashboards/tableau/tableau_dashboard_wireframe.html`

## Workbook structure

Name the workbook:
- `olist_late_delivery_intelligence.twbx`

Current workbook detected:
- `/Users/tobiloba202/Documents/My Tableau Repository/Workbooks/olist_delivery_dashboard.twb`

Current status:
- `dashboards/tableau/WORKBOOK_STATUS.md`

Create three dashboards:
1. `Executive Overview`
2. `Operational Drivers`
3. `Model Insights`

## Executive Overview

Data sources:
- `reports/tableau/kpi_summary.csv`
- `reports/tableau/late_rate_trend_monthly.csv`
- `reports/tableau/regional_late_delivery.csv`

Views:
- KPI tiles: `on_time_rate`, `late_delivery_rate`, `avg_delay_days_late_only`, `aov`
- Line chart: `order_purchase_month` vs `late_delivery_rate`
- Bar chart: `customer_state` vs `late_delivery_rate`, sorted descending, filter top 10 by `orders`

## Operational Drivers

Data sources:
- `reports/tableau/price_band_late_rate.csv`
- `reports/tableau/freight_ratio_late_rate.csv`
- `reports/tableau/weekday_late_rate.csv`
- `reports/tableau/customer_seller_lane_heatmap.csv`

Views:
- Bar: `price_band` vs `late_delivery_rate`
- Bar: `freight_ratio_band` vs `late_delivery_rate`
- Bar: `delivery_weekday` vs `late_delivery_rate`
- Heatmap: rows `customer_state`, columns `primary_seller_state`, color `late_delivery_rate`, size or label `orders`

## Model Insights

Data sources:
- `reports/tableau/model_metrics.csv`
- `reports/tableau/feature_importance_top15.csv`

Views:
- Baseline vs Random Forest comparison table: `model`, `roc_auc`, `pr_auc`, `precision`, `recall`, `f1`
- Feature importance bar chart: feature name vs importance, sorted descending

## Formatting rules

- Use percentages for rates.
- Use currency formatting for AOV.
- Add sample size (`orders`) to tooltips.
- Keep dashboard width around 1200px for Tableau Public.
- Use one accent color for late-delivery risk and neutral colors for context.
