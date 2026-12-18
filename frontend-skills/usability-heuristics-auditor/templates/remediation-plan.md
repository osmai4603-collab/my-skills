# Remediation & Retest Plan

## 1. Remediation Backlog

| Finding ID | Priority | Root cause hypothesis | Recommended change | Owner (if known) | Dependencies | Acceptance criteria | Target release |
|---|---|---|---|---|---|---|---|
| UHA-001 | P1 | | | | | | |

## 2. Retest Protocol

For every claimed fix:

1. Identify the exact build/version containing the change.
2. Reuse the original role, platform/variant, preconditions, journey and reproduction steps.
3. Verify the acceptance criteria, not merely the visual presence of a change.
4. Recheck adjacent states and likely regressions (e.g. success, error, cancel, retry, empty).
5. Capture new evidence and link it to the original Finding ID.
6. Record one outcome: `Verified Fixed`, `Partially Fixed`, `Not Fixed`, `Regression Introduced`, `Unable to Verify`.
7. Keep the Finding open or pending when evidence is unavailable or criteria are only partly met.

## 3. Regression Record

| Finding ID | Adjacent journey/state checked | Regression? | Evidence ID | Notes |
|---|---|---|---|---|
| | | | | |

## 4. Closure Rules

- A developer statement or commit message alone is not proof of UX resolution.
- `Verified Fixed` requires evidence against the stated acceptance criteria.
- `Partially Fixed` retains outstanding criteria and risk.
- `Unable to Verify` is not equivalent to Fixed.
- If the fix changes the journey or role behavior, update the Coverage Registry and retest affected units.
