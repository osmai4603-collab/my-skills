# Typography Test Matrix

Record one row per execution. Link screenshots, videos, source locations, or logs with stable evidence IDs.

| Test ID | Criterion / purpose | Screen/component | Preconditions | Steps / override | Expected result | Observed result | Result | Environment | Evidence |
|---|---|---|---|---|---|---|---|---|---|
| TST-001 | SC 1.4.4 — 200% text resize | | | | No loss of content/functionality | | NOT TESTED | | |
| TST-002 | SC 1.4.10 — 320 CSS px width | | | | No unnecessary 2D scrolling or loss | | NOT TESTED | | |
| TST-003 | SC 1.4.10 — 256 CSS px height | | | | Horizontal-scroll content remains usable | | NOT TESTED | | |
| TST-004 | SC 1.4.12 — spacing overrides | | | Apply all applicable overrides together | No loss of content/functionality | | NOT TESTED | | |
| TST-005 | Arabic shaping / mixed direction | | | | Joins, marks, punctuation, and order are correct | | NOT TESTED | | |
| TST-006 | Platform text scaling | | | | Text adapts without clipping or loss | | NOT TESTED | | |

## Execution notes

- Keep Resize Text, Reflow, and Text Spacing as separate tests.
- Record the exact font/text scale and viewport; do not write “zoomed” without a value and mechanism.
- For each failed test, capture the smallest reproducible example and exact steps.
- For `N/A`, write the reason in Observed result or Evidence.
- Do not count `NOT TESTED` as `PASS`.
