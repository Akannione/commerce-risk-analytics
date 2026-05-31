from __future__ import annotations

from src.steps.olist_modeling_dataset import build_olist_modeling_dataset
from src.steps.train_late_delivery_models import train_models_and_export
from src.steps.operational_slices import export_operational_slices
from src.steps.dashboard_extract import write_dashboard_extract
from src.steps.dashboard_helpers import write_dashboard_helpers
from src.steps.figures import write_standard_figures
from src.steps.portfolio_screenshots import write_portfolio_screenshots
from src.steps.executive_summary import write_executive_summary
from src.steps.report_index import write_report_index
from src.steps.tableau_package import write_tableau_package
from src.steps.tableau_hyper_extract import write_tableau_hyper_extract
from src.steps.tableau_workbook_audit import write_tableau_workbook_audit
from src.steps.tableau_workbook_patch import write_tableau_workbook_copy
from src.steps.tableau_wireframe import write_tableau_wireframe


def main() -> int:
    build_olist_modeling_dataset()
    train_models_and_export()
    export_operational_slices()
    write_dashboard_extract()
    write_dashboard_helpers()
    write_tableau_package()
    write_tableau_hyper_extract()
    write_tableau_workbook_audit()
    write_tableau_workbook_copy()
    write_tableau_wireframe()
    write_standard_figures()
    write_portfolio_screenshots()
    write_executive_summary()
    write_report_index()
    print("Week 2 pipeline complete. See ./reports/")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
