from __future__ import annotations

from src.utils.io import reports_dir


def write_report_index() -> None:
    lines: list[str] = []
    lines.append("# Reports index")
    lines.append("")
    lines.append("## Executive")
    lines.append("- `executive_summary.md`")
    lines.append("")
    lines.append("## Key artifacts")
    lines.append("- `metrics/late_delivery_model_metrics.csv`")
    lines.append("- `tables/late_delivery_by_customer_state.csv`")
    lines.append("- `exports/olist_dashboard_extract.csv`")
    lines.append("- `tableau/manifest.json`")
    lines.append("- `tableau/workbook_audit.md`")
    lines.append("")
    lines.append("## Figures (generated)")
    lines.append("- `figures/late_delivery_by_price_band.png`")
    lines.append("- `figures/late_delivery_by_freight_ratio_band.png`")
    lines.append("- `figures/late_delivery_by_delivery_weekday.png`")
    lines.append("- `figures/late_delivery_lane_heatmap.png`")
    lines.append("- `../dashboards/tableau/screenshots/executive_overview.png`")
    lines.append("- `../dashboards/tableau/screenshots/operational_drivers.png`")
    lines.append("- `../dashboards/tableau/screenshots/model_insights.png`")
    lines.append("")
    lines.append("## Notes")
    lines.append("- Week 1 exploratory artifacts are kept in `legacy_week1/`.")

    (reports_dir() / "README.md").write_text("\n".join(lines), encoding="utf-8")
