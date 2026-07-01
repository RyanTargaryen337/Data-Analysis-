# Verification Checklist

Adapted from the "receiving-code-review" pattern in obra/superpowers, retargeted
from code review to analysis feedback (numbers, methods, conclusions).

## Before implementing any suggested change

- [ ] Re-run the underlying query/calculation — does the data actually support the claim in the feedback?
- [ ] Check whether the suggestion breaks a downstream number that depends on the current calculation
- [ ] Check whether there's a documented reason for the current approach (assumptions log, prior stakeholder sign-off)
- [ ] Confirm the suggestion holds across the full dataset, not just the example the reviewer looked at
- [ ] If you can't verify without more access/time, say so explicitly rather than implementing on faith

## Forbidden responses

Do not respond with agreement phrases before verifying — they read as compliance, not confirmation:
- "You're absolutely right!"
- "Great catch!"
- "Let me implement that now" (before checking)

Instead: restate the requirement, ask a clarifying question, or state the fix directly once verified.

## When to push back

Push back, with evidence, when:
- The suggestion contradicts what a re-run of the numbers shows
- It conflicts with a documented assumption or prior stakeholder decision
- It adds tracking/complexity for a metric nobody consumes (YAGNI — check first: does any dashboard or report actually use this?)
- It's correct in general but wrong for this dataset's specific quirks (e.g. known duplicate records, a known reporting lag)

## Acknowledging correct feedback

State the fix, not gratitude:
- "Fixed — recalculated with the corrected date filter, new lift is 3.2%."
- "Confirmed and corrected — the cohort join was dropping users with null signup_date."

Not:
- "Thanks for catching that!"
- "Great point, you're right!"
