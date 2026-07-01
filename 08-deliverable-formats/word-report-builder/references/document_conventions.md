# Word Document Conventions

Condensed from the "docx" skill in anthropics/skills, focused on the rules that
most often go wrong in a generated analysis report.

## Page setup

- Default to US Letter (8.5" x 11") unless the user/region implies A4.
- 1" margins on all sides unless the template specifies otherwise.
- Set the default font (Arial or Times New Roman) at the document level so
  headings and body text inherit it consistently.

## Headings

- Always use the document's built-in heading styles (`Heading 1`, `Heading 2`,
  ...), never bold body text imitating a heading — a table of contents and the
  navigation pane both depend on real heading styles.
- Keep heading levels sequential (don't skip from `Heading 1` to `Heading 3`).

## Lists

- Use the document's native numbered/bulleted list formatting.
- Never type literal `-`, `*`, or `•` characters as a substitute for real list
  formatting — they don't indent, renumber, or align consistently.

## Tables

- Any tabular data (metric/value pairs, comparison rows) belongs in a real
  Word table with borders and a header row, not tab- or space-aligned text.
- Keep column widths consistent; don't let a table auto-fit into unreadably
  narrow columns for long labels — set explicit widths when needed.

## Page breaks and structure

- Use an explicit page break between major sections (e.g. before "Appendix"),
  not a run of blank paragraphs.
- Recommended section order for an analysis report: Title → Executive Summary
  → Key Findings → Methodology → Recommendations → Appendix.

## QA before delivery

- Reopen the generated file and confirm: headings render as headings (not
  just bold text), tables aren't garbled, no placeholder text (`[REQUIRED]`,
  `Lorem ipsum`, template boilerplate) remains anywhere in the document.
