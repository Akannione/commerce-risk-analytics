from __future__ import annotations

from pathlib import Path
import uuid
import xml.etree.ElementTree as ET
import zipfile

from src.steps.tableau_workbook_audit import DEFAULT_WORKBOOK
from src.steps.tableau_hyper_extract import HYPER_PATH

PACKAGED_HYPER_PATH = "Data/Extracts/olist_dashboard_extract.hyper"
from src.utils.io import ensure_dir, project_root, reports_dir


OUTPUT_WORKBOOK = (
    project_root() / "dashboards" / "tableau" / "olist_delivery_dashboard_automated.twb"
)
OUTPUT_PACKAGED_WORKBOOK = (
    project_root() / "dashboards" / "tableau" / "olist_delivery_dashboard_automated.twbx"
)
TABLEAU_READY_WORKBOOK = (
    project_root() / "dashboards" / "tableau" / "olist_delivery_dashboard_tableau_ready.twb"
)
TABLEAU_READY_PACKAGED_WORKBOOK = (
    project_root() / "dashboards" / "tableau" / "olist_delivery_dashboard_tableau_ready.twbx"
)

USER_NS = "http://www.tableausoftware.com/xml/user"
ET.register_namespace("user", USER_NS)

CSV_COLUMNS = [
    ("order_id", "string", "dimension", "nominal"),
    ("order_purchase_date", "date", "dimension", "ordinal"),
    ("order_purchase_month", "string", "dimension", "ordinal"),
    ("purchase_weekday", "string", "dimension", "nominal"),
    ("delivery_date", "date", "dimension", "ordinal"),
    ("delivery_weekday", "string", "dimension", "nominal"),
    ("customer_state", "string", "dimension", "nominal"),
    ("primary_seller_state", "string", "dimension", "nominal"),
    ("payment_value", "real", "measure", "quantitative"),
    ("items_price_sum", "real", "measure", "quantitative"),
    ("freight_value_sum", "real", "measure", "quantitative"),
    ("item_count", "real", "measure", "quantitative"),
    ("num_sellers", "real", "measure", "quantitative"),
    ("review_score", "real", "measure", "quantitative"),
    ("late_delivery", "integer", "measure", "quantitative"),
    ("on_time_delivery", "integer", "measure", "quantitative"),
    ("delay_days", "real", "measure", "quantitative"),
    ("late_delay_days", "real", "measure", "quantitative"),
    ("avg_delay_days_late_only", "real", "measure", "quantitative"),
    ("freight_ratio", "real", "measure", "quantitative"),
    ("price_band", "string", "dimension", "nominal"),
    ("freight_ratio_band", "string", "dimension", "nominal"),
]

CAPTIONS = {
    "order_id": "Order Id",
    "order_purchase_date": "Order Purchase Date",
    "order_purchase_month": "Order Purchase Month",
    "purchase_weekday": "Purchase Weekday",
    "delivery_date": "Delivery Date",
    "delivery_weekday": "Delivery Weekday",
    "customer_state": "Customer State",
    "primary_seller_state": "Primary Seller State",
    "payment_value": "Payment Value",
    "items_price_sum": "Items Price Sum",
    "freight_value_sum": "Freight Value Sum",
    "item_count": "Item Count",
    "num_sellers": "Num Sellers",
    "review_score": "Review Score",
    "late_delivery": "Late Delivery",
    "on_time_delivery": "On Time Delivery",
    "delay_days": "Delay Days",
    "late_delay_days": "Late Delay Days",
    "avg_delay_days_late_only": "Avg Delay Days Late Only",
    "freight_ratio": "Freight Ratio",
    "price_band": "Price Band",
    "freight_ratio_band": "Freight Ratio Band",
}

KPI_SHEET_RENAMES = {
    "KPI - Late Delivery Rate": "Late Rate",
    "KPI - On Time Rate": "On-Time Rate",
    " KPI - Avg Delay Days": "Avg Delay",
    "KPI - Avg Delay Days": "Avg Delay",
    "KPI - AOV": "AOV",
}

CALCULATION_DEFINITIONS = {
    "[Calculation_1819354894028800]": ("Late Delivery Rate", "p0.0%", "AVG([late_delivery])"),
    "[Calculation_1819354894090241]": ("On Time Rate", "p0.0%", "1 - AVG([late_delivery])"),
    "[Calculation_1819354894143490]": (
        "Avg Delay Days Late Only",
        "n2",
        "AVG([avg_delay_days_late_only])",
    ),
    "[Calculation_1819354894188547]": ("AOV", "C1033%", "AVG([payment_value])"),
}


def _uuid() -> str:
    return "{" + str(uuid.uuid4()).upper() + "}"


def _ds_name(root: ET.Element) -> str:
    datasource = root.find("./datasources/datasource")
    if datasource is None:
        raise ValueError("No datasource found in Tableau workbook.")
    return datasource.attrib["name"]


def _qualified(datasource: str, instance: str) -> str:
    return f"[{datasource}].{instance}"


def _metadata_type(datatype: str) -> tuple[str, str, str]:
    if datatype == "date":
        return "133", "date", "Year"
    if datatype == "integer":
        return "20", "integer", "Sum"
    if datatype == "real":
        return "5", "real", "Sum"
    return "129", "string", "Count"


def _metadata_record(name: str, datatype: str, ordinal: int) -> ET.Element:
    remote_type, local_type, aggregation = _metadata_type(datatype)
    record = ET.Element("metadata-record", {"class": "column"})
    values = [
        ("remote-name", name),
        ("remote-type", remote_type),
        ("local-name", f"[{name}]"),
        ("parent-name", "[Extract]"),
        ("remote-alias", name),
        ("ordinal", str(ordinal)),
        ("family", "olist_dashboard_extract.csv"),
        ("local-type", local_type),
        ("aggregation", aggregation),
        ("approx-count", "0"),
        ("contains-null", "true"),
    ]
    for tag, value in values:
        ET.SubElement(record, tag).text = value
    if datatype == "string":
        ET.SubElement(record, "collation", {"flag": "0", "name": "LEN_RUS"})
    ET.SubElement(
        record,
        "object-id",
    ).text = "[olist_dashboard_extract.csv_88053E909FAA434EAE7C97A69BEDCFA8]"
    return record


def _upsert_hyper_extract(root: ET.Element) -> None:
    datasource = root.find("./datasources/datasource")
    if datasource is None:
        return

    extract = datasource.find("extract")
    if extract is None:
        extract = ET.Element(
            "extract",
            {"count": "-1", "enabled": "true", "object-id": "", "units": "records"},
        )
        children = list(datasource)
        try:
            insert_index = next(
                index
                for index, child in enumerate(children)
                if child.tag in {"layout", "style", "semantic-values", "object-graph"}
            )
        except StopIteration:
            insert_index = len(children)
        datasource.insert(insert_index, extract)

    extract.attrib.update({"count": "-1", "enabled": "true", "object-id": "", "units": "records"})
    for child in list(extract):
        extract.remove(child)

    connection = ET.SubElement(
        extract,
        "connection",
        {
            "access_mode": "readonly",
            "author-locale": "en_US",
            "class": "hyper",
            "dbname": PACKAGED_HYPER_PATH,
            "default-settings": "hyper",
            "schema": "Extract",
            "sslmode": "",
            "tablename": "Extract",
            "username": "tableau_internal_user",
        },
    )
    ET.SubElement(connection, "relation", {"name": "Extract", "table": "[Extract].[Extract]", "type": "table"})
    records = ET.SubElement(connection, "metadata-records")
    for ordinal, (name, datatype, _, _) in enumerate(CSV_COLUMNS):
        records.append(_metadata_record(name, datatype, ordinal))


def _update_relation_columns(root: ET.Element) -> None:
    relation_columns = root.findall(".//relation/columns")
    if not relation_columns:
        return

    for columns in relation_columns:
        columns.clear()
        columns.attrib.update(
            {"character-set": "UTF-8", "header": "yes", "locale": "en_US", "separator": ","}
        )
        for ordinal, (name, datatype, _, _) in enumerate(CSV_COLUMNS):
            ET.SubElement(
                columns,
                "column",
                {"datatype": datatype, "name": name, "ordinal": str(ordinal)},
            )


def _upsert_datasource_columns(root: ET.Element) -> None:
    datasource = root.find("./datasources/datasource")
    if datasource is None:
        return

    def insert_before_object_graph(element: ET.Element) -> None:
        children = list(datasource)
        ordered_after_columns = {
            "extract",
            "layout",
            "style",
            "semantic-values",
            "date-options",
            "default-date-format",
            "default-sorts",
            "field-sort-info",
            "datasource-dependencies",
            "explainability",
            "filter",
            "object-graph",
        }
        try:
            insert_index = next(
                index
                for index, child in enumerate(children)
                if child.tag in ordered_after_columns
            )
        except StopIteration:
            insert_index = len(children)
        datasource.insert(insert_index, element)

    for name, datatype, role, type_ in CSV_COLUMNS:
        column_name = f"[{name}]"
        existing = datasource.find(f"./column[@name='{column_name}']")
        if existing is None:
            existing = ET.Element("column")
            insert_before_object_graph(existing)
        existing.attrib.update(
            {
                "caption": CAPTIONS[name],
                "datatype": datatype,
                "name": column_name,
                "role": role,
                "type": type_,
            }
        )
        if name in {"customer_state", "primary_seller_state"}:
            existing.attrib["semantic-role"] = "[State].[Name]"

    for name, (caption, default_format, formula) in CALCULATION_DEFINITIONS.items():
        column = datasource.find(f"./column[@name='{name}']")
        if column is None:
            continue
        column.attrib.update(
            {
                "caption": caption,
                "datatype": "real",
                "default-format": default_format,
                "role": "measure",
                "type": "quantitative",
            }
        )
        calc = column.find("calculation")
        if calc is None:
            calc = ET.SubElement(column, "calculation", {"class": "tableau"})
        calc.attrib["formula"] = formula


def _fix_kpi_formatting_and_titles(root: ET.Element) -> None:
    for element in root.iter():
        for attribute in ("name", "friendly-name"):
            value = element.attrib.get(attribute)
            if value in KPI_SHEET_RENAMES:
                element.set(attribute, KPI_SHEET_RENAMES[value])

    for column in root.findall(".//column"):
        calculation_name = column.attrib.get("name")
        if calculation_name not in CALCULATION_DEFINITIONS:
            continue
        caption, default_format, formula = CALCULATION_DEFINITIONS[calculation_name]
        column.set("caption", caption)
        column.set("default-format", default_format)
        calculation = column.find("calculation")
        if calculation is not None:
            calculation.set("formula", formula)


def _bind_avg_delay_to_physical_metric(root: ET.Element) -> None:
    datasource = _ds_name(root)
    worksheet = root.find("./worksheets/worksheet[@name='Avg Delay']")
    if worksheet is None:
        return

    deps = worksheet.find(".//datasource-dependencies")
    if deps is None:
        return

    for child in list(deps):
        if child.tag == "column-instance" and child.attrib.get("name") == "[usr:Calculation_1819354894143490:qk]":
            deps.remove(child)

    physical_column = deps.find("./column[@name='[avg_delay_days_late_only]']")
    if physical_column is None:
        ET.SubElement(
            deps,
            "column",
            {
                "caption": "Avg Delay Days Late Only",
                "datatype": "real",
                "default-format": "n2",
                "name": "[avg_delay_days_late_only]",
                "role": "measure",
                "type": "quantitative",
            },
        )

    if deps.find("./column-instance[@name='[avg:avg_delay_days_late_only:qk]']") is None:
        ET.SubElement(
            deps,
            "column-instance",
            {
                "column": "[avg_delay_days_late_only]",
                "derivation": "Avg",
                "name": "[avg:avg_delay_days_late_only:qk]",
                "pivot": "key",
                "type": "quantitative",
            },
        )

    for text in worksheet.findall(".//encodings/text"):
        text.set("column", _qualified(datasource, "[avg:avg_delay_days_late_only:qk]"))


def _dimension_worksheet(
    datasource: str,
    sheet_name: str,
    dimension: str,
    mark: str = "Automatic",
) -> ET.Element:
    dimension_instance = f"[none:{dimension}:nk]"
    late_rate_instance = "[usr:Calculation_1819354894028800:qk]"
    worksheet = ET.Element("worksheet", {"name": sheet_name})
    table = ET.SubElement(worksheet, "table")
    view = ET.SubElement(table, "view")
    datasources = ET.SubElement(view, "datasources")
    ET.SubElement(datasources, "datasource", {"caption": "olist_dashboard_extract", "name": datasource})
    deps = ET.SubElement(view, "datasource-dependencies", {"datasource": datasource})
    col = ET.SubElement(
        deps,
        "column",
        {
            "caption": "Late Delivery Rate",
            "datatype": "real",
            "default-format": "p0.0%",
            "name": "[Calculation_1819354894028800]",
            "role": "measure",
            "type": "quantitative",
        },
    )
    ET.SubElement(col, "calculation", {"class": "tableau", "formula": "AVG([late_delivery])"})
    ET.SubElement(
        deps,
        "column",
        {
            "caption": CAPTIONS[dimension],
            "datatype": "string",
            "name": f"[{dimension}]",
            "role": "dimension",
            "type": "nominal",
        },
    )
    ET.SubElement(
        deps,
        "column",
        {
            "caption": "Late Delivery",
            "datatype": "integer",
            "name": "[late_delivery]",
            "role": "measure",
            "type": "quantitative",
        },
    )
    ET.SubElement(
        deps,
        "column-instance",
        {"column": f"[{dimension}]", "derivation": "None", "name": dimension_instance, "pivot": "key", "type": "nominal"},
    )
    ET.SubElement(
        deps,
        "column-instance",
        {
            "column": "[Calculation_1819354894028800]",
            "derivation": "User",
            "name": late_rate_instance,
            "pivot": "key",
            "type": "quantitative",
        },
    )
    shelf_sorts = ET.SubElement(view, "shelf-sorts")
    ET.SubElement(
        shelf_sorts,
        "shelf-sort-v2",
        {
            "dimension-to-sort": _qualified(datasource, dimension_instance),
            "direction": "DESC",
            "is-on-innermost-dimension": "true",
            "measure-to-sort-by": _qualified(datasource, late_rate_instance),
            "shelf": "rows",
        },
    )
    slices = ET.SubElement(view, "slices")
    ET.SubElement(slices, "column").text = _qualified(datasource, dimension_instance)
    ET.SubElement(view, "aggregation", {"value": "true"})
    ET.SubElement(table, "style")
    panes = ET.SubElement(table, "panes")
    pane = ET.SubElement(panes, "pane", {"selection-relaxation-option": "selection-relaxation-allow"})
    pane_view = ET.SubElement(pane, "view")
    ET.SubElement(pane_view, "breakdown", {"value": "auto"})
    ET.SubElement(pane, "mark", {"class": mark})
    ET.SubElement(table, "rows").text = _qualified(datasource, dimension_instance)
    ET.SubElement(table, "cols").text = _qualified(datasource, late_rate_instance)
    ET.SubElement(worksheet, "simple-id", {"uuid": _uuid()})
    return worksheet


def _window(name: str, class_: str = "worksheet") -> ET.Element:
    window = ET.Element("window", {"class": class_, "name": name})
    cards = ET.SubElement(window, "cards")
    left = ET.SubElement(cards, "edge", {"name": "left"})
    strip = ET.SubElement(left, "strip", {"size": "160"})
    ET.SubElement(strip, "card", {"type": "pages"})
    ET.SubElement(strip, "card", {"type": "filters"})
    ET.SubElement(strip, "card", {"type": "marks"})
    top = ET.SubElement(cards, "edge", {"name": "top"})
    strip = ET.SubElement(top, "strip", {"size": "2147483647"})
    ET.SubElement(strip, "card", {"type": "columns"})
    strip = ET.SubElement(top, "strip", {"size": "2147483647"})
    ET.SubElement(strip, "card", {"type": "rows"})
    strip = ET.SubElement(top, "strip", {"size": "31"})
    ET.SubElement(strip, "card", {"type": "title"})
    ET.SubElement(window, "simple-id", {"uuid": _uuid()})
    return window


def _operational_dashboard() -> ET.Element:
    dashboard = ET.Element(
        "dashboard", {"enable-sort-zone-taborder": "true", "name": "Operational Drivers"}
    )
    ET.SubElement(dashboard, "style")
    ET.SubElement(
        dashboard,
        "size",
        {"maxheight": "930", "maxwidth": "1200", "minheight": "800", "minwidth": "1200", "sizing-mode": "range"},
    )
    zones = ET.SubElement(dashboard, "zones")
    zone_specs = [
        ("Price Band Risk", "3", "33333", "0"),
        ("Freight Ratio Risk", "4", "33333", "33333"),
        ("Weekday Risk", "5", "33334", "66666"),
    ]
    for name, id_, h, y in zone_specs:
        ET.SubElement(zones, "zone", {"h": h, "id": id_, "name": name, "w": "100000", "x": "0", "y": y})
    ET.SubElement(dashboard, "simple-id", {"uuid": _uuid()})
    return dashboard


def _operational_dashboard_window() -> ET.Element:
    window = ET.Element("window", {"class": "dashboard", "maximized": "true", "name": "Operational Drivers"})
    viewpoints = ET.SubElement(window, "viewpoints")
    ET.SubElement(viewpoints, "viewpoint", {"name": "Price Band Risk"})
    ET.SubElement(viewpoints, "viewpoint", {"name": "Freight Ratio Risk"})
    ET.SubElement(viewpoints, "viewpoint", {"name": "Weekday Risk"})
    ET.SubElement(window, "active", {"id": "0"})
    ET.SubElement(window, "simple-id", {"uuid": _uuid()})
    return window


def _append_missing_workbook_objects(root: ET.Element) -> None:
    datasource = _ds_name(root)
    worksheets = root.find("./worksheets")
    dashboards = root.find("./dashboards")
    windows = root.find("./windows")
    if worksheets is None or dashboards is None or windows is None:
        return

    existing_sheets = {node.attrib.get("name", "").strip() for node in worksheets.findall("worksheet")}
    sheet_specs = [
        ("Price Band Risk", "price_band"),
        ("Freight Ratio Risk", "freight_ratio_band"),
        ("Weekday Risk", "delivery_weekday"),
    ]
    for sheet_name, dimension in sheet_specs:
        if sheet_name not in existing_sheets:
            worksheets.append(_dimension_worksheet(datasource, sheet_name, dimension))
            windows.append(_window(sheet_name))

    existing_dashboards = {node.attrib.get("name", "").strip() for node in dashboards.findall("dashboard")}
    if "Operational Drivers" not in existing_dashboards:
        dashboards.append(_operational_dashboard())
        windows.append(_operational_dashboard_window())


def write_tableau_workbook_copy(
    source_path: Path = DEFAULT_WORKBOOK,
    output_path: Path = OUTPUT_WORKBOOK,
) -> None:
    if not source_path.exists():
        return

    tree = ET.parse(source_path)
    root = tree.getroot()

    _upsert_hyper_extract(root)
    _update_relation_columns(root)
    _upsert_datasource_columns(root)

    for dashboard in root.findall(".//dashboard"):
        if dashboard.attrib.get("name", "").strip() == "Dashboard 1":
            dashboard.set("name", "Executive Overview")
    for window in root.findall(".//window"):
        if window.attrib.get("name", "").strip() == "Dashboard 1":
            window.set("name", "Executive Overview")

    _append_missing_workbook_objects(root)
    _fix_kpi_formatting_and_titles(root)
    _bind_avg_delay_to_physical_metric(root)

    ensure_dir(output_path.parent)
    tree.write(output_path, encoding="utf-8", xml_declaration=True)
    tree.write(TABLEAU_READY_WORKBOOK, encoding="utf-8", xml_declaration=True)

    csv_path = reports_dir() / "exports" / "olist_dashboard_extract.csv"
    if csv_path.exists():
        with zipfile.ZipFile(
            OUTPUT_PACKAGED_WORKBOOK, "w", compression=zipfile.ZIP_DEFLATED
        ) as package:
            package.write(output_path, arcname=output_path.name)
            package.write(csv_path, arcname="Data/olist_dashboard_extract.csv")
            if HYPER_PATH.exists():
                package.write(HYPER_PATH, arcname=PACKAGED_HYPER_PATH)
        with zipfile.ZipFile(
            TABLEAU_READY_PACKAGED_WORKBOOK, "w", compression=zipfile.ZIP_DEFLATED
        ) as package:
            package.write(TABLEAU_READY_WORKBOOK, arcname=TABLEAU_READY_WORKBOOK.name)
            package.write(csv_path, arcname="Data/olist_dashboard_extract.csv")
            if HYPER_PATH.exists():
                package.write(HYPER_PATH, arcname=PACKAGED_HYPER_PATH)
