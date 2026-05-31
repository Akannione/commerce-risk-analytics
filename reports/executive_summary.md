# Executive summary — Late delivery (Olist)

_Generated: 2026-05-31_

## What we’re solving
Late deliveries are an operational risk: they reduce customer satisfaction and increase support burden.

## Key findings (Week 2 baseline product)
- Best model by PR-AUC: **logistic_regression** (PR-AUC=0.132, ROC-AUC=0.644)
- At threshold=0.50: precision=0.126, recall=0.511
- Highest late-delivery states (customer):
  - AL: 23.0%
  - MA: 18.9%
  - PI: 15.4%
  - CE: 14.7%
  - SE: 14.6%
  - BA: 13.5%
  - RJ: 12.9%
  - TO: 12.5%
  - ES: 12.0%
  - PA: 12.0%

## Recommended actions (portfolio framing)
- Prioritize operational deep-dives in high late-rate regions and lanes.
- Create carrier/seller-level SLA monitoring and exception workflows.
- Use the model as a triage signal (not an autopilot) to allocate proactive outreach.

## What I would validate with real business data
- True business cost of late deliveries (refunds, repeat purchase impact, CS contacts).
- Stability over time (seasonality) and performance drift by region/seller.