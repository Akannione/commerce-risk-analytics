# Portfolio readiness review

## Executive Overview dashboard score

**8/10**

What is working:
- KPI sheets render with corrected values: Late Rate `7.9%`, On-Time Rate `92.1%`, Avg Delay `9.55`, and AOV `$160.99`.
- KPI sheet titles are shortened to reduce wrapping.
- Trend view exists and uses monthly order purchase date.
- State Risk view exists and shows state-level delivery risk.
- Dashboard is functional enough for a portfolio publication candidate.

What needs cleanup:
- KPI value font sizes should be increased to approximately 36-48 pt.
- State Risk should be confirmed as Top 10 by Late Delivery Rate after saving the updated workbook.

## Operational Drivers dashboard score

**8/10**

What is automated:
- `Price Band Risk` worksheet renders as a sorted horizontal bar chart.
- `Freight Ratio Risk` worksheet renders as a sorted horizontal bar chart.
- `Weekday Risk` worksheet renders as a sorted horizontal bar chart.
- `Operational Drivers` dashboard renders these sections in a skimmable vertical layout.
- Static portfolio screenshot generated: `dashboards/tableau/screenshots/operational_drivers.png`.

What needs verification:
- Confirm final dashboard sizing after reopening the regenerated `.twbx`.
- Optional: add a short executive text box with 2-3 business takeaways.

## Remaining tasks before Tableau Public publication

1. Open the regenerated `dashboards/tableau/olist_delivery_dashboard_automated.twbx`.
3. Verify the generated dashboards:
   - `Executive Overview`
   - `Operational Drivers`
4. Increase KPI value font sizes to approximately 36-48 pt in Tableau if needed.
5. Publish to Tableau Public.
6. Copy the Tableau Public link into `README.md`.

## Remaining tasks before GitHub portfolio publication

1. Add the Tableau Public link to `README.md`.
2. Keep the generated screenshots embedded in `README.md`.
3. Add 3-5 specific operational findings under the README findings section.
4. Commit the final project structure after removing local-only artifacts if needed.
5. Optional: add a short LinkedIn post draft in `docs/`.
