"""
Build a formula-driven, color-coded Excel workbook from tabular data.

Requires: openpyxl (pip install openpyxl) - not part of this repo's default
pandas/numpy/stdlib convention, but the minimum needed to write real Excel
formulas and formatting rather than a static value dump.

Usage:
    python workbook_builder.py --input metrics.csv --output report.xlsx
    python workbook_builder.py --output report.xlsx   # demo data
"""

import argparse
import csv
import sys

try:
    from openpyxl import Workbook
    from openpyxl.styles import Font, PatternFill
except ImportError:
    sys.exit("Missing dependency: run 'pip install openpyxl' before using this script.")

BLUE_INPUT = Font(color="0000FF")
BLACK_FORMULA = Font(color="000000")
YELLOW_FLAG = PatternFill("solid", start_color="FFFF00")

CURRENCY_FMT = "$#,##0;($#,##0);-"
PERCENT_FMT = "0.0%"


def build_workbook(rows: list, headers: list) -> Workbook:
    """rows: list of dicts keyed by header name. Numeric columns become formula-summed."""
    wb = Workbook()
    sheet = wb.active
    sheet.title = "Report"

    sheet.append(headers)
    for cell in sheet[1]:
        cell.font = Font(bold=True)

    numeric_cols = set()
    for row in rows:
        values = []
        for h in headers:
            v = row.get(h, "")
            values.append(v)
        sheet.append(values)

    first_data_row = 2
    last_data_row = first_data_row + len(rows) - 1

    for col_idx, h in enumerate(headers, start=1):
        col_values = [row.get(h) for row in rows]
        is_numeric = all(_is_number(v) for v in col_values if v not in (None, ""))
        if is_numeric and col_values:
            numeric_cols.add(col_idx)
            for r in range(first_data_row, last_data_row + 1):
                sheet.cell(row=r, column=col_idx).font = BLUE_INPUT
                sheet.cell(row=r, column=col_idx).number_format = CURRENCY_FMT

    # Totals row: formulas, not hardcoded sums
    total_row = last_data_row + 1
    sheet.cell(row=total_row, column=1, value="Total").font = Font(bold=True)
    for col_idx in numeric_cols:
        col_letter = sheet.cell(row=first_data_row, column=col_idx).column_letter
        formula = f"=SUM({col_letter}{first_data_row}:{col_letter}{last_data_row})"
        cell = sheet.cell(row=total_row, column=col_idx, value=formula)
        cell.font = BLACK_FORMULA
        cell.number_format = CURRENCY_FMT

    for col_idx in range(1, len(headers) + 1):
        sheet.column_dimensions[sheet.cell(row=1, column=col_idx).column_letter].width = 18

    return wb


def _is_number(v) -> bool:
    try:
        float(v)
        return True
    except (TypeError, ValueError):
        return False


def load_csv(path: str):
    with open(path, newline="") as f:
        reader = csv.DictReader(f)
        rows = list(reader)
        headers = reader.fieldnames or []
    return rows, headers


def main():
    parser = argparse.ArgumentParser(description="Build a formula-driven Excel workbook from CSV data.")
    parser.add_argument("--input", help="Path to a CSV of data to load (omit for demo data)")
    parser.add_argument("--output", default="report.xlsx", help="Output .xlsx path")
    args = parser.parse_args()

    if args.input:
        rows, headers = load_csv(args.input)
    else:
        rows, headers = demo_data()

    wb = build_workbook(rows, headers)
    wb.save(args.output)
    print(f"Wrote {args.output}: {len(rows)} data rows, {len(headers)} columns, "
          f"totals row uses SUM formulas (not hardcoded).")


def demo_data():
    headers = ["region", "revenue", "cost"]
    rows = [
        {"region": "US", "revenue": 12000, "cost": 8000},
        {"region": "EU", "revenue": 9000, "cost": 6500},
        {"region": "APAC", "revenue": 5000, "cost": 4200},
    ]
    return rows, headers


if __name__ == "__main__":
    if len(sys.argv) == 1:
        rows, headers = demo_data()
        wb = build_workbook(rows, headers)
        wb.save("/tmp/_spreadsheet_demo.xlsx")
        print("Demo workbook written to /tmp/_spreadsheet_demo.xlsx")
        print(f"{len(rows)} data rows, totals row uses =SUM(...) formulas, "
              "inputs formatted blue per references/formatting_conventions.md")
    else:
        main()
