# Tableau workbook status

Workbook found:
- `/Users/tobiloba202/Documents/My Tableau Repository/Workbooks/olist_delivery_dashboard.twb`

## Existing sheets detected
- `KPI - Avg Delay Days`
- `KPI - AOV`
- `KPI - Late Delivery Rate`
- `KPI - On Time Rate`
- `State Risk`
- `Trend - Late Delivery`

## Existing dashboards detected
- `Dashboard 1`

## Current state
The workbook already covers the core `Executive Overview` section:
- KPI cards
- state-level risk view
- late delivery trend

Automated repo-local workbook copy:
- `dashboards/tableau/olist_delivery_dashboard_automated.twb`
- `dashboards/tableau/olist_delivery_dashboard_automated.twbx`
- `dashboards/tableau/olist_delivery_dashboard_tableau_ready.twb`
- `dashboards/tableau/olist_delivery_dashboard_tableau_ready.twbx`
- `dashboards/tableau/E-Commerce Delivery Risk Intelligence.twbx`

The automated copy:
- renames `Dashboard 1` to `Executive Overview`
- replaces the stale temp extract metadata with a generated `olist_dashboard_extract.hyper`
- keeps the CSV connection path
- adds updated extract fields to the copy
- adds `Price Band Risk`, `Freight Ratio Risk`, and `Weekday Risk`
- adds `Operational Drivers`
- shortens KPI sheet titles to `Late Rate`, `On-Time Rate`, `Avg Delay`, and `AOV`
- fixes Avg Delay formatting to a numeric 2-decimal value instead of percentage
- packages the Hyper extract at Tableau's expected internal path: `Data/Extracts/olist_dashboard_extract.hyper`
- passes XML parse checks and the D2E8DA72 workbook-load regression checks:
  - datasource columns are written before Tableau `object-graph`
  - dashboard windows include the required `active` node before `simple-id`
- writes a second `tableau_ready` package with a fresh filename to avoid Tableau recovery state attached to earlier broken workbook attempts
- packages both `Data/olist_dashboard_extract.csv` and `Data/Extracts/olist_dashboard_extract.hyper`

This does not change the original workbook under Documents.

## Publication status

Published Tableau Public dashboard:
- https://public.tableau.com/app/profile/tobi.oniyide/viz/E-CommerceDeliveryRiskIntelligence/OperationalDrivers

Verified:
- `Operational Drivers` renders from the packaged Hyper extract.
- Workbook upload completed through Tableau Public Desktop.
- The public page resolves under the `tobi.oniyide` profile.
- The public workbook title is recruiter-readable: `E-Commerce Delivery Risk Intelligence`.
- Local workbook package now uses the corrected Avg Delay formula: `SUM(late delay days) / SUM(late deliveries)`.

Pending:
- Re-publish the corrected local workbook if the public Executive Overview still shows Avg Delay as an integer instead of approximately `9.6`.

## Portfolio packaging status

Completed:
- Final dashboard screenshots are saved under `dashboards/tableau/screenshots/`.
- `README.md` includes the Tableau Public link, screenshots, and resume-ready proof bullets.
- `docs/portfolio_launch_assets.md` includes resume bullets and a LinkedIn project post.

Remaining:
- Re-publish the corrected local workbook if the public Executive Overview still shows Avg Delay as an integer instead of approximately `9.6`.
