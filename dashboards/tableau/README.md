# Tableau Public dashboard (Week 2)

Recommended workflow:

1) Run the pipeline to generate the extract:
   - `python -m src.pipelines.week2`
2) Use the main file:
   - `reports/exports/olist_dashboard_extract.parquet`
3) Use automated helper files from:
   - `reports/tableau/`
4) Publish a Tableau Public dashboard using the spec:
   - `docs/dashboard_recommendations.md`
   - `dashboards/tableau/BUILD_GUIDE.md`

## Suggested calculated fields
- `late_delivery_rate` = AVG([late_delivery])
- `aov` = AVG([payment_value])

## Screenshots
Save 2–3 screenshots to:
- `dashboards/tableau/screenshots/`

Recommended names:
- `executive_overview.png`
- `operational_drivers.png`
- `model_insights.png`
