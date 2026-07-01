"""
Build a polished Word report: real heading styles, native bullet lists, and a
bordered findings table -- not a plain-text dump.

Requires: python-docx (pip install python-docx) - not part of this repo's
default pandas/numpy/stdlib convention, but the minimum needed to produce a
real .docx with structure rather than a text file renamed to .docx.

Usage:
    python report_builder.py --title "Q3 Revenue Review" --output report.docx
    python report_builder.py --output report.docx   # demo content
"""

import argparse
import sys

try:
    from docx import Document
    from docx.shared import Pt
    from docx.enum.table import WD_TABLE_ALIGNMENT
except ImportError:
    sys.exit("Missing dependency: run 'pip install python-docx' before using this script.")


def build_report(title: str, summary: str, findings: list, findings_table_headers: list,
                  findings_table_rows: list) -> Document:
    doc = Document()
    doc.styles["Normal"].font.name = "Arial"
    doc.styles["Normal"].font.size = Pt(11)

    doc.add_heading(title, level=0)

    doc.add_heading("Executive Summary", level=1)
    doc.add_paragraph(summary)

    doc.add_heading("Key Findings", level=1)
    for finding in findings:
        doc.add_paragraph(finding, style="List Bullet")

    doc.add_heading("Findings Detail", level=1)
    table = doc.add_table(rows=1, cols=len(findings_table_headers))
    table.style = "Light Grid Accent 1"
    table.alignment = WD_TABLE_ALIGNMENT.CENTER
    header_cells = table.rows[0].cells
    for i, h in enumerate(findings_table_headers):
        header_cells[i].text = h
    for row_data in findings_table_rows:
        row_cells = table.add_row().cells
        for i, value in enumerate(row_data):
            row_cells[i].text = str(value)

    return doc


def main():
    parser = argparse.ArgumentParser(description="Build a polished Word report.")
    parser.add_argument("--title", default="Analysis Report", help="Report title")
    parser.add_argument("--output", default="report.docx", help="Output .docx path")
    args = parser.parse_args()

    summary, findings, headers, rows = demo_content()
    doc = build_report(args.title, summary, findings, headers, rows)
    doc.save(args.output)
    print(f"Wrote {args.output}: {len(findings)} bullet findings, "
          f"{len(rows)}-row table with real heading styles (not bold text).")


def demo_content():
    summary = "Revenue grew 8% quarter over quarter, driven primarily by EU expansion."
    findings = [
        "EU revenue grew 22% QoQ, the fastest of any region.",
        "US revenue was flat, masking a 5% decline in the enterprise segment.",
        "Customer acquisition cost rose 12%, outpacing revenue growth in APAC.",
    ]
    headers = ["Region", "Revenue ($k)", "QoQ Change"]
    rows = [
        ["US", 1200, "+1%"],
        ["EU", 900, "+22%"],
        ["APAC", 500, "-3%"],
    ]
    return summary, findings, headers, rows


if __name__ == "__main__":
    if len(sys.argv) == 1:
        summary, findings, headers, rows = demo_content()
        doc = build_report("Demo Analysis Report", summary, findings, headers, rows)
        doc.save("/tmp/_word_demo.docx")
        print("Demo report written to /tmp/_word_demo.docx")
        print(f"{len(findings)} bullet findings, {len(rows)}-row bordered table, "
              "Heading 1 styles used per references/document_conventions.md")
    else:
        main()
