# Metrics dictionary (Week 2)

## Operational metrics
- **Late delivery rate** = late_deliveries / total_deliveries
- **Avg delay days (late only)** = mean(delivered_date - estimated_date) for late deliveries
- **On-time rate** = 1 - late delivery rate

## Modeling metrics (binary classification)
- **PR-AUC**: preferred for imbalanced classes (late deliveries often minority)
- **ROC-AUC**: secondary; can look “good” even when PR-AUC is mediocre
- **Precision / Recall at threshold**: choose threshold based on business action capacity

## Notes
- Keep definitions consistent between notebook, exports, and dashboard.

