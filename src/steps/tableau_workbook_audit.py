from __future__ import annotations

import json
from pathlib import Path
import xml.etree.ElementTree as ET

from src.utils.io import ensure_dir, reports_dir


DEFAULT_WORKBOOK = Path(
    "/Users/tobiloba202/Documents/My Tableau Repository/Workbooks/olist_delivery_dashboard.twb"
)

EXPECTED_SHEETS = [
    "KPI - Avg Delay Days",
    "KPI - AOV",
    "KPI - Late Delivery Rate",
    "KPI - On Time Rate",
    "State Risk",
    "Trend - Late Delivery",
    "Operational - Price Band",
    "Operational - Freight Ratio",
    "Operational - Weekday",
    "Operational - Lane Heatmap",
    "Model - Baseline vs Random Forest",
    "Model - Feature Importance",
]

EXPECTED_DASHBOARDS = [
    "Executive Overview",
    "Operational Drivers",
    "Model Insights",
]


def audit_tableau_workbook(workbook_path: Path = DEFAULT_WORKBOOK) -> dict:
    result = {
        "workbook_path": str(workbook_path),
        "exists": workbook_path.exists(),
        "worksheets": [],
        "dashboards": [],
        "datasources": [],
        "missing_sheets": EXPECTED_SHEETS.copy(),
        "missing_dashboards": EXPECTED_DASHBOARDS.copy(),
    }
    if not workbook_path.exists():
        return result

    root = ET.parse(workbook_path).getroot()
    worksheets = [node.attrib.get("name", "").strip() for node in root.findall(".//worksheet")]
    dashboards = [node.attrib.get("name", "").strip() for node in root.findall(".//dashboard")]
    datasources = [
        node.attrib.get("caption") or node.attrib.get("name", "")
        for node in root.findall(".//datasource")
    ]

    result["worksheets"] = worksheets
    result["dashboards"] = dashboards
    result["datasources"] = sorted(set(datasources))
    result["missing_sheets"] = [name for name in EXPECTED_SHEETS if name not in worksheets]
    result["missing_dashboards"] = [
        name for name in EXPECTED_DASHBOARDS if name not in dashboards
    ]
    if "Dashboard 1" in dashboards and "Executive Overview" in result["missing_dashboards"]:
        result["rename_recommendation"] = "Rename Dashboard 1 to Executive Overview."
    return result


def write_tableau_workbook_audit() -> None:
    out_dir = ensure_dir(reports_dir() / "tableau")
    result = audit_tableau_workbook()
    (out_dir / "workbook_audit.json").write_text(
        json.dumps(result, indent=2), encoding="utf-8"
    )

    lines = [
        "# Tableau workbook audit",
        "",
        f"Workbook: `{result['workbook_path']}`",
        f"Exists: `{result['exists']}`",
        "",
        "## Existing worksheets",
    ]
    lines.extend([f"- `{name}`" for name in result["worksheets"]] or ["- None detected"])
    lines.extend(["", "## Existing dashboards"])
    lines.extend([f"- `{name}`" for name in result["dashboards"]] or ["- None detected"])
    lines.extend(["", "## Missing worksheets"])
    lines.extend([f"- `{name}`" for name in result["missing_sheets"]] or ["- None"])
    lines.extend(["", "## Missing dashboards"])
    lines.extend([f"- `{name}`" for name in result["missing_dashboards"]] or ["- None"])
    if result.get("rename_recommendation"):
        lines.extend(["", "## Recommendation", f"- {result['rename_recommendation']}"])

    (out_dir / "workbook_audit.md").write_text("\n".join(lines), encoding="utf-8")
