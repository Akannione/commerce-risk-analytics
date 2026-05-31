# Tableau automation strategy

## What is fully automated here
- Build the modeling dataset.
- Build the dashboard extract.
- Build chart-ready CSVs for Tableau.
- Build helper files for model metrics, feature importance, and metric definitions.
- Generate a Tableau manifest.

Run:

```bash
make tableau
```

Outputs:
- `reports/exports/olist_dashboard_extract.parquet`
- `reports/tableau/*.csv`
- `reports/tableau/manifest.json`

## What Tableau does not expose cleanly
Tableau Desktop/Public does not provide a stable, supported Python API for creating full dashboard layouts from scratch.

Supported Tableau automation generally covers:
- data/extract creation (`.hyper`, `.parquet`, `.csv`)
- publishing and server/cloud operations through Tableau APIs
- editing or refreshing existing assets in specific supported workflows

It does not provide a reliable public API for programmatically dragging worksheets onto dashboards, setting every layout container, and publishing a polished workbook from zero without opening Desktop.

## Practical workaround: template workbook
The best workflow is:
1. Use this repo to generate stable Tableau-ready files.
2. Build the dashboard once in Tableau Desktop/Public.
3. Save it as `dashboards/tableau/olist_late_delivery_intelligence.twbx`.
4. Re-run `make tableau` whenever data changes.
5. Reopen the workbook and refresh data sources.

This gives near-repeatable automation without relying on brittle Tableau XML edits.

## Riskier workaround: generate or patch `.twb` XML
Tableau workbook files are XML-based, so it is technically possible to generate or patch them. The tradeoff is high fragility:
- Tableau can change workbook XML across versions.
- Small XML mistakes can make a workbook fail to open.
- Dashboard layout behavior is not documented as a stable authoring API.

Use XML generation only if the goal is experimentation, not a portfolio artifact that must be reliable.

## UI automation option
macOS UI automation can click through Tableau, but it is fragile and screen-dependent. It is useful for repetitive refresh/export tasks after a workbook already exists, not for designing a dashboard cleanly from scratch.

