# Reference Loading Policy

Load the minimum needed per stage. Do not issue a verdict before required references for that verdict are loaded.

| Reference | Required? | Load when | Stage | Purpose |
|---|---|---|---|---|
| `references/criteria-catalog.md` | Always | Before selecting criteria/verdicts | Criteria selection + reporting | Source of truth for criteria IDs, thresholds, applicability |
| `references/wcag-contrast-reference.md` | Always for NR contrast math | Before calculating/interpreting ratios | Measurement | Formula, thresholds, alpha compositing, common pitfalls |
| `references/reference-loading-policy.md` | Always | Start of audit | Setup | Ensures correct staged loading |
| `scripts/check_contrast.py` | Tool-required | Before reporting computed ratio | Measurement | Deterministic ratio computation (alpha-aware) |
| `templates/finding-record.md` | Output-required | Before writing findings | Reporting | Unified finding fields |
| `templates/audit-report.md` | Output-required | Before final report | Reporting | Consistent report structure/coverage/readiness |
| `tests/acceptance-tests.md` | Optional (QA) | When validating skill/package behavior | QA | Expected pass/fail/FP-FN behavior |

## Missing reference rule

If a required reference or required tool output is missing, mark affected criterion as `Blocked` or `Needs Verification` (state which) and do not guess.
