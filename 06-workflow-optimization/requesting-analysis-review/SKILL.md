---
name: requesting-analysis-review
description: Request a fresh-eyes review of analysis work at natural checkpoints, with precisely scoped context, so issues surface before they cascade into a delivered report.
---

## When to use
- You've finished a major step of an analysis (a metric definition, a cohort cut, a model, a dashboard spec) and want a check before building on top of it
- You're about to deliver a report or dashboard that will drive a decision
- You're stuck or suspect your own reasoning has gone in circles and want an outside perspective
- A pipeline or analysis is about to be merged/published and needs a pre-publish check

## Process
1. **Decide review is warranted** — mandatory before: delivering a report/dashboard to stakeholders, merging an analysis branch, finalizing an A/B test conclusion; optional but valuable when stuck, before a large refactor of an analysis, or after a complex bug fix in a pipeline.
2. **Capture the boundary** — note the starting point (last reviewed state, prior commit/version) and the ending point (current state) so the reviewer sees exactly what changed, not your whole working history.
3. **Package reviewer context** — fill `assets/review_request.md` with: what you built, what it should do (the original question/requirement), the diff/version boundary, and any assumptions the reviewer needs to know. Use `references/context_scoping_guide.md` to decide what to include vs. leave out.
4. **Dispatch the review** — hand the packaged context to the reviewer (a colleague, or a fresh agent session) without your own session history, so they evaluate the work product, not your narrative about it.
5. **Triage the feedback** — sort findings into blocking (wrong numbers, invalid method, broken pipeline), important (should fix before shipping), and minor (note for later). See `references/context_scoping_guide.md` for triage criteria.
6. **Act and close the loop** — fix blocking and important issues immediately; if you disagree with a finding, push back with evidence (re-run the number, show the underlying data) rather than either ignoring it or complying without checking.

## Inputs the skill needs
- Required: description of what was built and the original question/requirement it answers
- Required: a version boundary (before/after) the reviewer can inspect — commit range, notebook version, or before/after report
- Optional: known risk areas to flag for extra scrutiny (e.g. "double-check the cohort join logic")

## Output
- `assets/review_request.md` (filled) — the packaged context handed to the reviewer
- Categorized feedback (blocking / important / minor) with a disposition per item
- A record of any pushback and its resolution
