# Deck Design Guide

Condensed from the "pptx" skill in anthropics/skills' design-ideas section,
focused on the rules that most often separate a forgettable deck from a
readable one.

## Color palettes

Pick one that fits the topic — don't default to generic blue.

| Theme | Primary | Secondary | Accent |
|---|---|---|---|
| Midnight Executive | `1E2761` navy | `CADCFC` ice blue | `FFFFFF` white |
| Forest & Moss | `2C5F2D` forest | `97BC62` moss | `F5F5F5` cream |
| Coral Energy | `F96167` coral | `F9E795` gold | `2F3C7E` navy |
| Ocean Gradient | `065A82` deep blue | `1C7293` teal | `21295C` midnight |
| Charcoal Minimal | `36454F` charcoal | `F2F2F2` off-white | `212121` black |

One color should dominate (60-70% of visual weight); the rest support it.

## Per-slide checklist

- Every slide has a visual element: chart, large stat callout, icon, or image
  — never bullets alone on a white background.
- Titles are clearly larger than body text (36-44pt title vs. 14-16pt body).
- Body text is left-aligned; only titles are centered.
- Minimum 0.5" margins; 0.3-0.5" gaps between content blocks.

## Layout options

- Two-column: narrative text on one side, chart/image on the other
- Stat callout: one large number (60-72pt) with a small label beneath it
- Comparison columns: before/after, or side-by-side option comparison
- Icon + text rows: small icon in a colored circle, bold header, description

## Common mistakes to avoid

- Repeating the same layout on every slide
- Centering body paragraphs
- Text-only slides with no chart, icon, or image
- Low-contrast text (light gray on cream, dark text on dark background)
- Leftover placeholder text (`Lorem ipsum`, `[REQUIRED]`, template boilerplate)

## QA pass

Assume the first draft has problems — this is a bug hunt, not a confirmation:

1. Check every slide for overlapping elements, text cut off at edges, and
   footers colliding with content above.
2. Check alignment consistency across slides (do columns line up slide to
   slide?).
3. Search extracted text for template leftovers: `xxxx`, `lorem`, `ipsum`.
4. Fix issues, then re-check the *same* slides again — one fix often creates
   another spacing problem nearby.
5. Only declare the deck done after a full pass finds nothing new.
