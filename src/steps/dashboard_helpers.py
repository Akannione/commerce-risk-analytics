from __future__ import annotations

import pandas as pd

from src.utils.io import ensure_dir, reports_dir


def write_dashboard_helpers() -> None:
    """
    Writes small helper tables to support Tableau tooltips and interpretation without
    duplicating logic inside the dashboard.
    """
    exports_dir = ensure_dir(reports_dir() / "exports")

    # Model metrics (for “Model Insights” section)
    metrics_path = reports_dir() / "metrics" / "late_delivery_model_metrics.csv"
    if metrics_path.exists():
        pd.read_csv(metrics_path).to_csv(exports_dir / "model_metrics.csv", index=False)

    # Feature importance: surface the Week 1 RF importances if available
    legacy_rf = reports_dir() / "legacy_week1" / "random_forest_feature_importance.csv"
    if legacy_rf.exists():
        imp = pd.read_csv(legacy_rf)
        imp = imp.sort_values(imp.columns[-1], ascending=False).head(15)
        imp.to_csv(exports_dir / "feature_importance_top15.csv", index=False)

    # Metric definitions (kept as a simple CSV for dashboard tooltips)
    metric_defs = pd.DataFrame(
        [
            {
                "metric": "late_delivery_rate",
                "definition": "AVG(late_delivery) where late_delivery is 1 if delivered_date > estimated_delivery_date",
            },
            {"metric": "on_time_rate", "definition": "1 - late_delivery_rate"},
            {
                "metric": "avg_delay_days_late_only",
                "definition": "AVG(delay_days) filtered to late_delivery = 1 (delay_days is delivered_date - estimated_date)",
            },
            {"metric": "aov", "definition": "AVG(payment_value) at order level"},
        ]
    )
    metric_defs.to_csv(exports_dir / "metric_definitions.csv", index=False)

