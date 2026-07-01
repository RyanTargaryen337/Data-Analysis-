---
name: receiving-analysis-feedback
description: Evaluate incoming feedback on analysis work with technical rigor — verify against the data before implementing, ask before assuming, push back with evidence when a suggestion is wrong.
---

## When to use
- A stakeholder, reviewer, or teammate sends feedback on a metric, chart, or conclusion
- Feedback conflicts with what the underlying data shows, or seems to misunderstand the method
- You're tempted to agree and implement immediately without checking whether the suggestion is correct
- Multiple feedback items arrive at once and some are unclear

## Process
1. **Read the full feedback before reacting** — take in every item before responding to any single one; related items can change how you interpret earlier ones.
2. **Restate the requirement** — in your own words, confirm what the feedback is actually asking for. If any item is ambiguous, stop and ask; don't implement the clear items and guess at the unclear ones (partial understanding produces a wrong implementation later).
3. **Verify against the data** — before changing a number, chart, or conclusion, re-run the underlying query or check the source data. Use `references/verification_checklist.md`.
4. **Evaluate technical soundness** — is the suggestion correct for this dataset and this method? Does it contradict a documented assumption (`analysis-assumptions-log`) or a prior stakeholder decision? Does it fix a real problem or add unused complexity (YAGNI)?
5. **Respond factually, not performatively** — acknowledge correct feedback with what changed ("Fixed — recalculated with the corrected date filter"), not with agreement phrases. Push back on incorrect feedback with the specific evidence that shows why (a re-run number, the underlying data, the documented assumption).
6. **Implement one item at a time** — fix each item individually and re-check the output before moving to the next; batching changes hides which fix caused which effect.
7. **Log the resolution** — record each item's disposition (fixed / accepted as-is with rationale / deferred) in `assets/feedback_response_log.md` so the review has a paper trail.

## Inputs the skill needs
- Required: the feedback itself, in full
- Required: access to the underlying data/query to verify claims
- Optional: prior documented assumptions (`references/analysis_assumptions_log`-style docs) that feedback might conflict with

## Output
- `assets/feedback_response_log.md` (filled) — each feedback item with disposition and evidence
- Corrected analysis output where feedback was valid
- A documented, evidence-based pushback where feedback was incorrect
