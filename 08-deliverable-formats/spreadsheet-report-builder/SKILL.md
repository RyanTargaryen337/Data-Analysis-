---
name: spreadsheet-report-builder
description: Produce a polished, formula-driven Excel workbook (not a static value dump) from analysis results, following industry-standard formatting and color-coding conventions.
---

## When to use
- A stakeholder needs the deliverable as an .xlsx file rather than a markdown report
- You're handing off a model or metric table that the recipient will re-parameterize (change an assumption and expect totals to update)
- User references a spreadsheet by name/path and wants it created, cleaned, or reformatted
- Do not use this for a Word or slide deliverable — see `08-deliverable-formats/word-report-builder` or `slide-deck-builder`

## Process
1. **Load or create the workbook** — `scripts/workbook_builder.py` loads an existing `.xlsx` with `openpyxl.load_workbook()` or starts a new `Workbook()`; pandas alone is fine for a pure data dump but not for formulas or formatting.
2. **Separate assumptions from calculations** — put hardcoded inputs (growth rate, thresholds) in their own labeled cells; every calculated cell should reference those cells, never a re-hardcoded literal. See `references/formatting_conventions.md`.
3. **Write formulas, not precomputed values** — totals, ratios, and rates should be Excel formulas (`=SUM(...)`, `=B5*(1+$B$6)`) so the sheet stays live when inputs change. `scripts/workbook_builder.py` demonstrates this pattern.
4. **Apply color coding and number formats** — follow `references/formatting_conventions.md` for the standard convention (blue = input, black = formula, green = intra-workbook link, red = external link) and the number-format rules (parentheses for negatives, `-` for zero, explicit units in headers).
5. **Recalculate and check for errors** — formulas written via openpyxl are stored as strings, not evaluated values; if LibreOffice is available, recalculate headlessly and scan for `#REF!`, `#DIV/0!`, `#VALUE!`, `#N/A`, `#NAME?`. If LibreOffice isn't available, open the file in Excel/Sheets once to force a recalculation before delivering it.
6. **Verify against source data** — spot-check 2-3 formula cells by hand against the source numbers before delivery; a wrong column offset or off-by-one range is the most common failure mode.
7. **Deliver** — save the workbook; note in `assets/workbook_handoff_note.md` which cells are inputs (safe to edit) vs. formulas (should not be overwritten).

## Inputs the skill needs
- Required: the data or metrics to populate (DataFrame, query result, or existing workbook to edit)
- Required: which values are assumptions (should be editable inputs) vs. derived (should be formulas)
- Optional: an existing template/workbook whose formatting conventions should be preserved rather than overridden

## Output
- The `.xlsx` workbook itself, formula-driven and color-coded per `references/formatting_conventions.md`
- `assets/workbook_handoff_note.md` (filled) — which cells are inputs vs. formulas, and any known limitations
- Zero formula errors confirmed before handoff
