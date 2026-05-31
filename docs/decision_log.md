# Decision log

## Target definition
- `late_delivery = delivered_customer_date > estimated_delivery_date`

## Leakage guardrails
- Features should be available **at prediction time** (e.g., at purchase or ship time).
- Avoid post-outcome fields (e.g., delivered date itself, anything computed after delivery).

## Assumptions (portfolio)
- We assume late deliveries increase customer dissatisfaction; validate with real refund/CSAT data in production.
- We assume historical relationships remain stable; in reality, monitor drift by region/seller.

