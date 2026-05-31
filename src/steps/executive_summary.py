from __future__ import annotations

from datetime import date

import pandas as pd

from src.utils.io import reports_dir


def write_executive_summary() -> None:
    metrics_path = reports_dir() / "metrics" / "late_delivery_model_metrics.csv"
    confusion_path = reports_dir() / "metrics" / "late_delivery_confusion_matrix.csv"
    tables_dir = reports_dir() / "tables"

    metrics = pd.read_csv(metrics_path) if metrics_path.exists() else pd.DataFrame()
    confusion = pd.read_csv(confusion_path) if confusion_path.exists() else pd.DataFrame()

    late_by_state_path = tables_dir / "late_delivery_by_customer_state.csv"
    late_by_state = (
        pd.read_csv(late_by_state_path).head(10) if late_by_state_path.exists() else pd.DataFrame()
    )

    best_model = (
        metrics.sort_values("pr_auc", ascending=False).head(1).to_dict("records")[0]
        if not metrics.empty
        else None
    )

    lines: list[str] = []
    lines.append(f"# Executive summary — Late delivery (Olist)")
    lines.append("")
    lines.append(f"_Generated: {date.today().isoformat()}_")
    lines.append("")
    lines.append("## What we’re solving")
    lines.append(
        "Late deliveries are an operational risk: they reduce customer satisfaction and increase support burden."
    )
    lines.append("")
    lines.append("## Key findings (Week 2 baseline product)")
    if best_model:
        lines.append(
            f"- Best model by PR-AUC: **{best_model['model']}** (PR-AUC={best_model['pr_auc']:.3f}, ROC-AUC={best_model['roc_auc']:.3f})"
        )
        lines.append(
            f"- At threshold={best_model['threshold']:.2f}: precision={best_model['precision']:.3f}, recall={best_model['recall']:.3f}"
        )
    else:
        lines.append("- Model metrics not found (run `python -m src.pipelines.week2`).")

    if not late_by_state.empty:
        lines.append("- Highest late-delivery states (customer):")
        for row in late_by_state.to_dict("records"):
            lines.append(f"  - {row['customer_state']}: {row['late_delivery_rate']:.1%}")
    lines.append("")
    lines.append("## Recommended actions (portfolio framing)")
    lines.append("- Prioritize operational deep-dives in high late-rate regions and lanes.")
    lines.append("- Create carrier/seller-level SLA monitoring and exception workflows.")
    lines.append("- Use the model as a triage signal (not an autopilot) to allocate proactive outreach.")
    lines.append("")
    lines.append("## What I would validate with real business data")
    lines.append("- True business cost of late deliveries (refunds, repeat purchase impact, CS contacts).")
    lines.append("- Stability over time (seasonality) and performance drift by region/seller.")

    (reports_dir() / "executive_summary.md").write_text("\n".join(lines), encoding="utf-8")

