---
name: slide-deck-builder
description: Produce a presentation deck with a deliberate color palette, real visual elements per slide, and a QA pass — not a text-only slide dump.
---

## When to use
- A stakeholder needs findings presented as a `.pptx` deck rather than a written report
- User mentions "deck," "slides," or "presentation" for an analysis readout
- An existing template deck needs analysis content inserted while keeping its styling
- Do not use this for a Word or spreadsheet deliverable — see `word-report-builder` or `spreadsheet-report-builder`

## Process
1. **Pick a palette and commit to it** — choose one dominant color (60-70% visual weight), 1-2 supporting tones, and one accent, matched to the topic; see `references/deck_design_guide.md` for ready-made palettes. Don't default to generic blue.
2. **Plan slide structure before building** — title slide → agenda/context → 3-5 finding slides (one idea each) → recommendations → appendix. Each finding slide gets one headline number or chart, not a wall of bullets.
3. **Build with `scripts/deck_builder.py`** — creates slides with `python-pptx`: a title slide, one stat-callout slide per key finding, and a closing recommendations slide.
4. **Give every slide a visual element** — a chart, a large stat callout, or an icon; a text-only bullet slide is the most common failure mode for an analysis deck. See layout options in `references/deck_design_guide.md`.
5. **Check contrast and spacing** — body text left-aligned (not centered), titles sized clearly larger than body text, minimum 0.5" margins, no low-contrast text-on-background combinations.
6. **QA as a bug hunt, not a confirmation step** — assume the first draft has problems; check for overlapping elements, text overflow, leftover placeholder text, and inconsistent alignment across slides. Convert to images if possible and inspect each slide.
7. **Fix and re-verify** — one fix can create another layout problem; re-check affected slides after each fix rather than assuming the pass is complete.

## Inputs the skill needs
- Required: the findings/narrative to present (typically from `insight-synthesis` or `executive-summary-generator`)
- Required: audience and setting (executive readout vs. working session) to set tone and density
- Optional: an existing template deck whose branding must be preserved

## Output
- The `.pptx` file itself, with a committed palette, one visual element per slide, and no placeholder text
- A completed QA pass noting issues found and fixed
