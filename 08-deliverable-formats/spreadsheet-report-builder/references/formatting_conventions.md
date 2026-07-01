# Spreadsheet Formatting Conventions

Condensed from the "xlsx" skill in anthropics/skills, focused on the rules that
matter for a hand-off deliverable rather than the full openpyxl API surface.

## Color coding (financial-model convention)

| Color | RGB | Meaning |
|---|---|---|
| Blue text | `0000FF` | Hardcoded inputs / assumptions the user may change |
| Black text | `000000` | Formulas and calculations |
| Green text | `008000` | Links pulling from another worksheet in the same workbook |
| Red text | `FF0000` | External links to other files |
| Yellow fill | `FFFF00` | Key assumptions that need attention / updating |

Apply these unless the user specifies otherwise or an existing template already
has its own convention — an existing template's convention always wins.

## Number formats

| Data | Format | Example |
|---|---|---|
| Years | Text string | `"2024"`, not `2,024` |
| Currency | `$#,##0` with units in the header | Header: "Revenue ($mm)" |
| Zero values | Dash | `"$#,##0;($#,##0);-"` |
| Percentages | One decimal | `0.0%` |
| Multiples | One decimal + x | `0.0x` (e.g. EV/EBITDA) |
| Negative numbers | Parentheses, not minus | `(123)`, not `-123` |

## Formula construction rules

- Put every assumption in its own cell; reference it (`=B5*(1+$B$6)`), never
  hardcode the multiplier inline (`=B5*1.05`).
- Use absolute references (`$B$6`) for assumption cells reused across many rows.
- Keep formulas consistent across all periods/rows — a formula that changes
  shape between column D and column E is a common source of silent errors.
- Comment hardcoded values with their source: `"Source: [system/document], [date], [reference]"`.

## Zero formula errors

Every delivered workbook must have zero `#REF!`, `#DIV/0!`, `#VALUE!`, `#N/A`,
`#NAME?` errors. Common causes and fixes:

| Error | Common cause |
|---|---|
| `#REF!` | Row/column deleted that a formula pointed to |
| `#DIV/0!` | Denominator not guarded — wrap with `=IF(denom=0,"-",num/denom)` |
| `#VALUE!` | Formula applied to a text cell where a number was expected |
| `#N/A` | Lookup value not found — check exact match / range bounds |
| `#NAME?` | Misspelled function name or missing `=` |
