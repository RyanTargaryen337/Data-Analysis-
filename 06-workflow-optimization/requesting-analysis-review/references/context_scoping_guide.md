# Context Scoping Guide

Adapted from the "requesting-code-review" pattern in obra/superpowers, retargeted
from code diffs to analysis work products (metrics, cuts, models, reports).

## What to include in a review request

- **The question**: what decision or hypothesis this analysis addresses
- **The requirement**: what "done" looks like (a spec, a prior agreement, a ticket)
- **The version boundary**: what changed since the last reviewed state — a commit
  range, a before/after pair of report versions, or "first draft vs. revised"
- **Key numbers**: the headline metrics the reviewer should be able to reproduce
  or sanity-check independently
- **Known risk areas**: anything you're personally unsure about — flag it rather
  than hoping the reviewer catches it by luck

## What to leave out

- Your own narrative of how you got there (keeps the reviewer evaluating the
  work product, not defending your process)
- Unrelated in-progress work not part of this checkpoint
- Raw data dumps the reviewer doesn't need to re-derive the headline numbers

## Triage criteria

| Severity | Definition | Example |
|---|---|---|
| Blocking | Wrong conclusion, invalid method, broken pipeline | Cohort join drops 40% of users silently |
| Important | Should fix before shipping, doesn't invalidate the conclusion | Missing confidence interval on a stated lift |
| Minor | Note for later, doesn't affect this delivery | Inconsistent rounding in a table |

## When to request review

**Mandatory:**
- Before delivering a report/dashboard that drives a decision
- Before merging an analysis branch to main
- Before finalizing an A/B test or experiment conclusion

**Optional but valuable:**
- When stuck and suspecting your own reasoning has looped
- Before a large refactor of an existing analysis
- After fixing a complex data pipeline bug
