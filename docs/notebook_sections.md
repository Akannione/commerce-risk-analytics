# Portfolio notebook sections (Week 2 refactor)

If you keep a notebook for presentation, structure it like a client deliverable:

## 1) Executive summary (top)
- What problem are we solving?
- What did we find?
- What should the business do next?

## 2) Data + assumptions
- Source tables used + join diagram (simple is fine)
- Target definition (`late_delivery`)
- Leakage rules (what is known at prediction time)

## 3) KPI baseline (operations)
- late delivery rate
- avg delay days (late only)
- breakdown by customer state + time trend (if included)

## 4) Driver analysis (actionable)
- price bands
- freight ratio bands (or shipping cost proxy)
- weekday behavior
- top “lanes” (customer_state × seller_state)

## 5) Modeling (keep it light)
- Baseline vs 1 stronger model
- Metrics: PR-AUC + precision/recall at a business threshold
- Explain what decisions the model supports (triage / outreach)

## 6) Recommendations + measurement plan
- 3 recommended actions
- 3 metrics to monitor weekly
- how you’d validate impact (A/B or phased rollout)

