---
name: word-report-builder
description: Produce a polished Word document (report, memo, or executive brief) with proper headings, tables, and page setup, rather than a plain-text dump.
---

## When to use
- A stakeholder needs the deliverable as a `.docx` file rather than markdown
- User asks for a "report," "memo," or "brief" as a Word document
- An existing `.docx` template needs data or findings inserted while preserving its formatting
- Do not use this for a spreadsheet or slide deliverable — see `spreadsheet-report-builder` or `slide-deck-builder`

## Process
1. **Choose the path** — a brand-new document is built directly with `python-docx` (`scripts/report_builder.py`); editing an existing template means opening it with `python-docx` and modifying paragraphs/tables in place rather than rebuilding from scratch, so the original styling survives.
2. **Set page and font first** — default to US Letter and a consistent professional font (Arial or Times New Roman) unless the user/template specifies otherwise; set this before adding content so headings inherit it.
3. **Structure with real headings** — use the document's built-in heading styles (`Heading 1`, `Heading 2`) instead of bold text pretending to be a heading, so a table of contents and navigation pane both work.
4. **Use tables for tabular data, never manual alignment** — findings tables (metric name / value / interpretation) go in a real Word table with borders, not tab-aligned text.
5. **Follow `references/document_conventions.md`** for lists (use native numbering/bullets, never typed `-` or `•` characters), page breaks, and header/footer placement.
6. **Fill the template** — populate `assets/report_template.md` conceptually (section order: title, executive summary, findings, methodology, appendix) before or while writing the `.docx`, so nothing is missed.
7. **QA before delivery** — reopen the generated file (or convert to PDF/text) and check headings render as headings, tables aren't garbled, and no placeholder text (`[REQUIRED]`, `Lorem ipsum`) remains.

## Inputs the skill needs
- Required: the content to include (findings, narrative, tables) — typically the output of an `insight-synthesis` or `executive-summary-generator` pass
- Required: target audience and desired length/tone (memo vs. full report)
- Optional: an existing template `.docx` whose branding/formatting must be preserved

## Output
- The `.docx` file itself, with real heading styles, native lists, and bordered tables
- Confirmation that no placeholder text remains and headings/tables render correctly
