#!/usr/bin/env python3
"""Validate 4 user-flow Test Case YAML files and generate TLCN_TestCases.xlsx (pure openpyxl).

Matches the exact 25-row x 11-column template layout of Nhom20_TestCases.xlsx,
plus a first 'Summary' sheet with live counts and clickable hyperlinks.

Usage:
    python testing/scripts/build_testcases_xlsx.py
"""

from __future__ import annotations

import argparse
import re
import sys
from collections import Counter, defaultdict
from datetime import datetime
from pathlib import Path
from typing import Any

import yaml
from openpyxl import Workbook
from openpyxl.styles import Alignment, Border, Font, PatternFill, Side
from openpyxl.utils import get_column_letter

VALID_STATUSES = {"Not executed", "Pass", "Fail", "Suspended", "Crashed"}

# Guard: ngăn mã trạng thái DB lọt vào mô tả / các bước kiểm thử (phải dùng nhãn tiếng Việt hiển thị trên UI)
RAW_DB_STATUS_RE = re.compile(
    r"(?<![A-Za-z0-9_=/\-])("
    r"NOT_STARTED|IN_PROGRESS|COMPLETED|ABANDONED|"
    r"DRAFT|SCHEDULED|OPEN|CLOSED|"
    r"GENERATING|IMPORTING|CHECKING|READY_TO_ASSIGN|IN_REVIEW|"
    r"READY_TO_FINALIZE|FINAL_CHECKED|PARTIALLY_IMPORTED|DONE|FAILED|PARTIAL|"
    r"FIRST_APPROVED|SECOND_APPROVED|FINAL_APPROVED|REJECTED|AI_REJECTED"
    r")(?![A-Za-z0-9_])"
)

REQUIRED_FIELDS = (
    "id",
    "module",
    "description",
    "created_by",
    "reviewed_by",
    "version",
    "qa_log",
    "prerequisites",
    "test_data",
    "steps",
)

# Styling palette (consistent, print-friendly, zero external template dependency)
NAVY_FILL = PatternFill("solid", fgColor="1F4E78")
SUBHEADER_FILL = PatternFill("solid", fgColor="D9E1F2")
LABEL_FILL = PatternFill("solid", fgColor="F2F4F8")
PASS_FILL = PatternFill("solid", fgColor="E2EFDA")
FAIL_FILL = PatternFill("solid", fgColor="FCE4D6")
WARN_FILL = PatternFill("solid", fgColor="FFF2CC")
NEUTRAL_FILL = PatternFill("solid", fgColor="EDEDED")

HEADER_FONT = Font(name="Calibri", size=11, bold=True, color="FFFFFF")
SUBHEADER_FONT = Font(name="Calibri", size=10, bold=True, color="1F4E78")
BOLD_FONT = Font(name="Calibri", size=10, bold=True, color="000000")
BODY_FONT = Font(name="Calibri", size=10, color="000000")
LINK_FONT = Font(name="Calibri", size=10, color="0563C1", underline="single")

THIN_SIDE = Side(style="thin", color="BFBFBF")
THIN_BORDER = Border(left=THIN_SIDE, right=THIN_SIDE, top=THIN_SIDE, bottom=THIN_SIDE)

ALIGN_LEFT = Alignment(horizontal="left", vertical="top", wrap_text=True)
ALIGN_CENTER = Alignment(horizontal="center", vertical="center", wrap_text=True)
ALIGN_CENTER_TOP = Alignment(horizontal="center", vertical="top", wrap_text=True)


def status_fill(status: str) -> PatternFill:
    if status == "Pass":
        return PASS_FILL
    if status in {"Fail", "Crashed"}:
        return FAIL_FILL
    if status == "Suspended":
        return WARN_FILL
    return NEUTRAL_FILL


def load_yaml_cases(cases_dir: Path) -> list[tuple[Path, dict[str, Any]]]:
    order = {"auth.yaml": 0, "student.yaml": 1, "teacher.yaml": 2, "admin.yaml": 3}
    yaml_files = sorted(
        (p for p in cases_dir.glob("*.yaml") if not p.name.startswith("_")),
        key=lambda p: (order.get(p.name, 99), p.name),
    )
    records: list[tuple[Path, dict[str, Any]]] = []
    for path in yaml_files:
        data = yaml.safe_load(path.read_text(encoding="utf-8-sig"))
        if data is None:
            continue
        if not isinstance(data, list):
            raise ValueError(f"{path.name}: top-level YAML must be a list of test cases.")
        for item in data:
            if not isinstance(item, dict):
                raise ValueError(f"{path.name}: every test case entry must be a mapping.")
            records.append((path, item))
    return records


def validate_cases(records: list[tuple[Path, dict[str, Any]]]) -> list[str]:
    errors: list[str] = []
    seen_ids: set[str] = set()

    if not records:
        return ["No test case entries found in cases/*.yaml."]

    for path, tc in records:
        tc_id = str(tc.get("id", "<missing-id>")).strip()
        prefix = f"[{path.name} :: {tc_id}]"

        for field in REQUIRED_FIELDS:
            if field not in tc:
                errors.append(f"{prefix} Missing required field '{field}'.")

        if not tc_id or tc_id == "<missing-id>":
            errors.append(f"[{path.name}] Empty 'id'.")
        elif tc_id in seen_ids:
            errors.append(f"{prefix} Duplicate Test Case ID '{tc_id}'.")
        else:
            seen_ids.add(tc_id)

        if len(tc_id) > 31:
            errors.append(f"{prefix} ID exceeds Excel sheet name limit (31 chars).")

        qa_log = tc.get("qa_log")
        if not isinstance(qa_log, dict):
            errors.append(f"{prefix} 'qa_log' must be a mapping.")
        elif qa_log.get("status") not in VALID_STATUSES:
            errors.append(f"{prefix} Invalid qa_log.status '{qa_log.get('status')}'.")

        for list_field in ("prerequisites", "test_data", "steps"):
            val = tc.get(list_field)
            if not isinstance(val, list) or len(val) == 0:
                errors.append(f"{prefix} '{list_field}' must be a non-empty list.")

        if isinstance(tc.get("steps"), list):
            for idx, step in enumerate(tc["steps"], start=1):
                if not isinstance(step, dict):
                    errors.append(f"{prefix} step #{idx} must be a mapping.")
                    continue
                for sf in ("step", "detail", "expected", "actual", "result"):
                    if sf not in step:
                        errors.append(f"{prefix} step #{idx} missing '{sf}'.")
                if step.get("result") not in VALID_STATUSES:
                    errors.append(
                        f"{prefix} step #{idx} invalid result '{step.get('result')}'."
                    )
                for sf in ("detail", "expected"):
                    m = RAW_DB_STATUS_RE.search(str(step.get(sf, "")))
                    if m:
                        errors.append(
                            f"{prefix} step #{idx} '{sf}' contains raw DB status '{m.group(1)}' — use Vietnamese UI label instead."
                        )

        for fld in ("description",):
            m = RAW_DB_STATUS_RE.search(str(tc.get(fld, "")))
            if m:
                errors.append(
                    f"{prefix} '{fld}' contains raw DB status '{m.group(1)}' — use Vietnamese UI label instead."
                )
        for fld in ("prerequisites", "test_data"):
            for item in tc.get(fld, []) or []:
                m = RAW_DB_STATUS_RE.search(str(item))
                if m:
                    errors.append(
                        f"{prefix} '{fld}' contains raw DB status '{m.group(1)}' — use Vietnamese UI label instead."
                    )

    return errors


def style_range(ws: Any, cell_range: str, border: Border = THIN_BORDER) -> None:
    for row in ws[cell_range]:
        for cell in row:
            cell.border = border


def build_summary_sheet(wb: Workbook, cases: list[dict[str, Any]]) -> None:
    ws = wb.active
    ws.title = "Summary"
    ws.views.sheetView[0].showGridLines = True

    total = len(cases)
    status_counts = Counter(tc["qa_log"]["status"] for tc in cases)
    executed = total - status_counts["Not executed"]
    pass_rate = (status_counts["Pass"] / executed * 100.0) if executed else 0.0

    # Title banner
    ws.merge_cells("A1:H1")
    ws["A1"] = "TỔNG HỢP TEST CASE THAO TÁC NGƯỜI DÙNG — ADAPTIVE PLACEMENT TEST (CAT–RASCH)"
    ws["A1"].font = Font(name="Calibri", size=13, bold=True, color="FFFFFF")
    ws["A1"].fill = NAVY_FILL
    ws["A1"].alignment = ALIGN_CENTER
    ws.row_dimensions[1].height = 28

    ws.merge_cells("A2:H2")
    ws["A2"] = (
        f"4 luồng chức năng: Auth, Student, Teacher, Admin | "
        f"Ngày xuất: {datetime.now().strftime('%Y-%m-%d %H:%M')}"
    )
    ws["A2"].font = Font(name="Calibri", size=9, italic=True, color="333333")
    ws["A2"].alignment = ALIGN_CENTER

    # KPI Overview (Rows 4-6)
    kpi_headers = [
        ("A4", "Tổng Test Case"),
        ("B4", "Đã chạy"),
        ("C4", "Pass"),
        ("D4", "Fail"),
        ("E4", "Not executed"),
        ("F4", "Suspended"),
        ("G4", "Crashed"),
        ("H4", "Tỉ lệ Pass"),
    ]
    for ref, text in kpi_headers:
        ws[ref] = text
        ws[ref].font = SUBHEADER_FONT
        ws[ref].fill = SUBHEADER_FILL
        ws[ref].alignment = ALIGN_CENTER

    kpi_values = [
        ("A5", total),
        ("B5", executed),
        ("C5", status_counts["Pass"]),
        ("D5", status_counts["Fail"]),
        ("E5", status_counts["Not executed"]),
        ("F5", status_counts["Suspended"]),
        ("G5", status_counts["Crashed"]),
        ("H5", f"{pass_rate:.1f}%"),
    ]
    for ref, val in kpi_values:
        ws[ref] = val
        ws[ref].font = BOLD_FONT
        ws[ref].alignment = ALIGN_CENTER

    ws["C5"].fill = PASS_FILL if status_counts["Pass"] > 0 else NEUTRAL_FILL
    ws["D5"].fill = FAIL_FILL if status_counts["Fail"] > 0 else PASS_FILL
    style_range(ws, "A4:H5")

    # Breakdown by Module (starts row 7)
    ws.merge_cells("A7:H7")
    ws["A7"] = "1. THỐNG KÊ THEO LUỒNG CHỨC NĂNG"
    ws["A7"].font = HEADER_FONT
    ws["A7"].fill = NAVY_FILL
    ws["A7"].alignment = ALIGN_LEFT

    mod_headers = [
        "Luồng chức năng", "Tổng TC", "Đã chạy", "Pass", "Fail",
        "Not executed", "Suspended", "Crashed",
    ]
    for col_idx, text in enumerate(mod_headers, start=1):
        c = ws.cell(row=8, column=col_idx, value=text)
        c.font = SUBHEADER_FONT
        c.fill = SUBHEADER_FILL
        c.alignment = ALIGN_CENTER

    by_module: dict[str, list[dict[str, Any]]] = defaultdict(list)
    for tc in cases:
        by_module[tc["module"]].append(tc)

    row_cursor = 9
    for mod, items in by_module.items():
        mc = Counter(x["qa_log"]["status"] for x in items)
        vals = [
            mod,
            len(items),
            len(items) - mc["Not executed"],
            mc["Pass"],
            mc["Fail"],
            mc["Not executed"],
            mc["Suspended"],
            mc["Crashed"],
        ]
        for col_idx, val in enumerate(vals, start=1):
            c = ws.cell(row=row_cursor, column=col_idx, value=val)
            c.font = BODY_FONT
            c.alignment = ALIGN_LEFT if col_idx == 1 else ALIGN_CENTER
        row_cursor += 1
    style_range(ws, f"A8:H{row_cursor - 1}")

    # Test Case Index
    row_cursor += 1
    ws.merge_cells(f"A{row_cursor}:H{row_cursor}")
    ws[f"A{row_cursor}"] = "2. DANH MỤC TEST CASE CHI TIẾT"
    ws[f"A{row_cursor}"].font = HEADER_FONT
    ws[f"A{row_cursor}"].fill = NAVY_FILL
    ws[f"A{row_cursor}"].alignment = ALIGN_LEFT
    row_cursor += 1

    idx_headers = [
        "Test Case ID", "Luồng chức năng", "Mô tả Test Case", "Created By",
        "Reviewed By", "Tester", "Date Tested", "Status",
    ]
    header_row = row_cursor
    for col_idx, text in enumerate(idx_headers, start=1):
        c = ws.cell(row=header_row, column=col_idx, value=text)
        c.font = SUBHEADER_FONT
        c.fill = SUBHEADER_FILL
        c.alignment = ALIGN_CENTER
    row_cursor += 1

    for tc in cases:
        tc_id = tc["id"]
        status = tc["qa_log"]["status"]
        vals = [
            tc_id,
            tc["module"],
            tc["description"],
            tc["created_by"],
            tc["reviewed_by"],
            tc["qa_log"].get("tester", ""),
            tc["qa_log"].get("date_tested", ""),
            status,
        ]
        for col_idx, val in enumerate(vals, start=1):
            c = ws.cell(row=row_cursor, column=col_idx, value=val)
            if col_idx == 1:
                c.hyperlink = f"#'{tc_id}'!A1"
                c.font = LINK_FONT
                c.alignment = ALIGN_CENTER
            else:
                c.font = BODY_FONT
                c.alignment = ALIGN_LEFT if col_idx == 3 else ALIGN_CENTER
            if col_idx == 8:
                c.fill = status_fill(status)
        row_cursor += 1
    style_range(ws, f"A{header_row}:H{row_cursor - 1}")

    col_widths = [15, 16, 52, 13, 13, 14, 14, 15]
    for idx, width in enumerate(col_widths, start=1):
        ws.column_dimensions[get_column_letter(idx)].width = width


def build_testcase_sheet(wb: Workbook, tc: dict[str, Any]) -> None:
    """Build 1 sheet matching the exact 25-row x 11-column Nhom20_TestCases.xlsx layout."""
    ws = wb.create_sheet(title=tc["id"])
    ws.views.sheetView[0].showGridLines = True

    col_widths = [8, 16, 16, 16, 14, 4, 8, 16, 18, 18, 18]
    for idx, width in enumerate(col_widths, start=1):
        ws.column_dimensions[get_column_letter(idx)].width = width

    # --- Header Block (Rows 1-6, exact Nhom20 fields) ---
    ws.merge_cells("A1:B1")
    ws["A1"] = "Test Case ID"
    ws.merge_cells("C1:E1")
    ws["C1"] = tc["id"]
    ws.merge_cells("G1:K1")
    ws["G1"] = "QA Tester's Log"

    ws.merge_cells("A2:B3")
    ws["A2"] = "Test Case Description"
    ws.merge_cells("C2:E3")
    ws["C2"] = tc["description"]

    ws.merge_cells("G2:H2")
    ws["G2"] = "Tester's Name"
    ws.merge_cells("I2:K2")
    ws["I2"] = tc["qa_log"].get("tester", "")

    ws.merge_cells("G3:H3")
    ws["G3"] = "Date Tested"
    ws.merge_cells("I3:K3")
    ws["I3"] = tc["qa_log"].get("date_tested", "")

    ws.merge_cells("A4:B4")
    ws["A4"] = "Created By"
    ws.merge_cells("C4:E4")
    ws["C4"] = tc["created_by"]
    ws.merge_cells("G4:H5")
    ws["G4"] = "Test Case (Pass/Fail/Not executed)"
    ws.merge_cells("I4:K5")
    tc_status = tc["qa_log"]["status"]
    ws["I4"] = tc_status

    ws.merge_cells("A5:B5")
    ws["A5"] = "Reviewed By"
    ws.merge_cells("C5:E5")
    ws["C5"] = tc["reviewed_by"]

    ws.merge_cells("A6:B6")
    ws["A6"] = "Version"
    ws.merge_cells("C6:E6")
    ws["C6"] = str(tc["version"])
    ws.merge_cells("G6:H6")
    ws["G6"] = "Module"
    ws.merge_cells("I6:K6")
    ws["I6"] = tc["module"]

    for r in range(1, 7):
        ws.row_dimensions[r].height = 22
        for c in (1, 7):
            cell = ws.cell(row=r, column=c)
            cell.font = BOLD_FONT
            cell.fill = LABEL_FILL
            cell.alignment = ALIGN_LEFT
        for c in (3, 9):
            cell = ws.cell(row=r, column=c)
            cell.font = BODY_FONT
            cell.alignment = ALIGN_LEFT

    ws["G1"].font = HEADER_FONT
    ws["G1"].fill = NAVY_FILL
    ws["G1"].alignment = ALIGN_CENTER
    ws["C1"].font = BOLD_FONT
    ws["I4"].fill = status_fill(tc_status)
    ws["I4"].font = BOLD_FONT
    ws["I4"].alignment = ALIGN_CENTER
    style_range(ws, "A1:E6")
    style_range(ws, "G1:K6")

    # --- Prerequisites & Test Data (Rows 8-12) ---
    ws["A8"] = "S #"
    ws.merge_cells("B8:E8")
    ws["B8"] = "Prerequisites:"
    ws["G8"] = "S #"
    ws.merge_cells("H8:K8")
    ws["H8"] = "Test Data"

    for ref in ("A8", "B8", "G8", "H8"):
        ws[ref].font = HEADER_FONT
        ws[ref].fill = NAVY_FILL
        ws[ref].alignment = ALIGN_CENTER if ref in ("A8", "G8") else ALIGN_LEFT

    prereqs = tc["prerequisites"]
    test_data = tc["test_data"]
    meta_rows = max(4, len(prereqs), len(test_data))
    for i in range(meta_rows):
        r = 9 + i
        ws.row_dimensions[r].height = 24
        ws.merge_cells(f"B{r}:E{r}")
        ws.merge_cells(f"H{r}:K{r}")
        if i < len(prereqs):
            ws[f"A{r}"] = i + 1
            ws[f"B{r}"] = prereqs[i]
        if i < len(test_data):
            ws[f"G{r}"] = i + 1
            ws[f"H{r}"] = test_data[i]
        ws[f"A{r}"].alignment = ALIGN_CENTER_TOP
        ws[f"G{r}"].alignment = ALIGN_CENTER_TOP
        ws[f"B{r}"].alignment = ALIGN_LEFT
        ws[f"H{r}"].alignment = ALIGN_LEFT
        for col_idx in (1, 2, 7, 8):
            ws.cell(row=r, column=col_idx).font = BODY_FONT

    meta_end = 8 + meta_rows
    style_range(ws, f"A8:E{meta_end}")
    style_range(ws, f"G8:K{meta_end}")

    # --- Test Steps Table (Starts at Row 14 or meta_end + 2) ---
    step_header_row = max(14, meta_end + 2)
    ws[f"A{step_header_row}"] = "Step #"
    ws.merge_cells(f"B{step_header_row}:D{step_header_row}")
    ws[f"B{step_header_row}"] = "Step Details"
    ws.merge_cells(f"E{step_header_row}:G{step_header_row}")
    ws[f"E{step_header_row}"] = "Expected Results"
    ws.merge_cells(f"H{step_header_row}:I{step_header_row}")
    ws[f"H{step_header_row}"] = "Actual Results"
    ws.merge_cells(f"J{step_header_row}:K{step_header_row}")
    ws[f"J{step_header_row}"] = "Pass / Fail / Not executed / Suspended / Crashed"
    ws.row_dimensions[step_header_row].height = 28

    for ref in (
        f"A{step_header_row}",
        f"B{step_header_row}",
        f"E{step_header_row}",
        f"H{step_header_row}",
        f"J{step_header_row}",
    ):
        ws[ref].font = HEADER_FONT
        ws[ref].fill = NAVY_FILL
        ws[ref].alignment = ALIGN_CENTER

    steps = tc["steps"]
    min_step_rows = max(11, len(steps))
    for i in range(min_step_rows):
        r = step_header_row + 1 + i
        ws.row_dimensions[r].height = 30
        ws.merge_cells(f"B{r}:D{r}")
        ws.merge_cells(f"E{r}:G{r}")
        ws.merge_cells(f"H{r}:I{r}")
        ws.merge_cells(f"J{r}:K{r}")
        if i < len(steps):
            st = steps[i]
            ws[f"A{r}"] = st["step"]
            ws[f"B{r}"] = st["detail"]
            ws[f"E{r}"] = st["expected"]
            ws[f"H{r}"] = st.get("actual", "")
            res = st["result"]
            ws[f"J{r}"] = res
            ws[f"J{r}"].fill = status_fill(res)
            ws[f"J{r}"].font = BOLD_FONT
        for col_idx in (1, 2, 5, 8):
            ws.cell(row=r, column=col_idx).font = BODY_FONT
        ws[f"A{r}"].alignment = ALIGN_CENTER_TOP
        ws[f"B{r}"].alignment = ALIGN_LEFT
        ws[f"E{r}"].alignment = ALIGN_LEFT
        ws[f"H{r}"].alignment = ALIGN_LEFT
        ws[f"J{r}"].alignment = ALIGN_CENTER

    step_end = step_header_row + min_step_rows
    style_range(ws, f"A{step_header_row}:K{step_end}")


def main() -> int:
    script_dir = Path(__file__).resolve().parent
    testing_dir = script_dir.parent

    parser = argparse.ArgumentParser(
        description="Validate user-flow YAML test cases and generate TLCN_TestCases.xlsx."
    )
    parser.add_argument(
        "--cases-dir",
        type=Path,
        default=testing_dir / "cases",
        help="Directory containing *.yaml test case files.",
    )
    parser.add_argument(
        "--output",
        type=Path,
        default=testing_dir / "output" / "TLCN_TestCases.xlsx",
        help="Output Excel workbook path.",
    )
    args = parser.parse_args()

    try:
        records = load_yaml_cases(args.cases_dir)
    except Exception as exc:
        print(f"ERROR loading YAML: {exc}", file=sys.stderr)
        return 1

    errors = validate_cases(records)
    if errors:
        for e in errors:
            print(f"ERROR: {e}", file=sys.stderr)
        return 1

    cases = [tc for _, tc in records]
    wb = Workbook()
    build_summary_sheet(wb, cases)
    for tc in cases:
        build_testcase_sheet(wb, tc)

    args.output.parent.mkdir(parents=True, exist_ok=True)
    wb.save(args.output)
    print(f"OK: Generated {args.output} ({len(cases)} user-flow test cases).")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
