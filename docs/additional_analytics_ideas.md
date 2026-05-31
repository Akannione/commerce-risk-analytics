# Additional analytics ideas (high value, low complexity)

## Operational analytics (recommended)
- **Promised lead time buckets**: compute (estimated_delivery_date − purchase_date) and compare late rate by bucket.
- **Delay severity**: among late deliveries, avg delay days by state, price band, lane.
- **Volume-weighted impact**: rank segments by `late_rate × volume` to find “biggest fires”.
- **Seller concentration**: identify whether a small number of sellers drive a large share of late deliveries (Pareto).
- **Customer experience linkage**: late vs on-time differences in review score distribution (not just mean).

## Business framing (executive-friendly)
- **Simple cost model** (proxy): expected late deliveries per week × assumed cost per late delivery → “impact estimate”.
- **Capacity planning**: if ops team can handle N proactive outreaches/day, select threshold that flags ~N/day.

## Analytics engineering best practices
- Create a single “metrics contract” file: `docs/metrics.md` and keep it consistent across:
  - exported tables
  - dashboard labels/tooltips
  - executive summary

