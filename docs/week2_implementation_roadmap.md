# Week 2 implementation roadmap (portfolio-quality product)

This week converts the repo from “analysis notebook” to a **recruiter-ready analytics product** with a Tableau Public dashboard and executive-friendly artifacts.

## Week 2 goals → deliverables mapping

### 1) Dashboard (Tableau Public): skimmable in 60 seconds
**Sections**
1. Executive Overview
2. Operational Drivers
3. Model Insights

**Metrics**
- On-time rate
- Late delivery rate
- Avg delay days (late only)
- AOV
- Late rate trends
- Regional late delivery analysis

**Operational analytics**
- Price band vs late rate
- Freight ratio vs late rate
- Weekday vs late rate
- Customer state vs seller state (“lanes”)
- Heatmaps

**Model insights**
- Baseline vs Random Forest comparison
- Feature importance visualization + plain-English interpretation

**Deliverables**
- Single dashboard extract (Parquet): `reports/exports/olist_dashboard_extract.parquet`
- Tableau spec: `docs/dashboard_recommendations.md`
- Screenshots folder: `dashboards/tableau/screenshots/`

### 2) Data engineering standards (portfolio realism)
**Deliverables**
- One command generates everything: `python -m src.pipelines.week2`
- Stable export contract with:
  - dashboard extract parquet
  - dashboard helper tables (for tooltips/interpretation) in `reports/exports/`

### 3) Documentation standards
**Deliverables**
- Leakage guardrails + target definition + assumptions + limitations:
  - `docs/decision_log.md`
  - `docs/metrics.md`
- Executive summary:
  - `reports/executive_summary.md`
- Business recommendations embedded in:
  - `reports/executive_summary.md`
  - README “Recommendations” section

### 4) README strategy (30-second recruiter scan)
**Deliverables**
- README includes:
  - business problem
  - methodology (1 paragraph)
  - top operational findings (3–5 bullets)
  - link to executive summary
  - dashboard link placeholder
  - 2–3 screenshots

## Week 2 execution (high level)
1) Lock dashboard extract schema (Parquet contract)
2) Generate dashboard helper tables for Tableau
3) Standardize visuals + captions
4) Update README to portfolio format + add screenshots placeholders
5) Optional: refactor notebook into “presentation notebook” that references exported artifacts

