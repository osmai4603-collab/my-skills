# Criteria Catalog — Level 3 Engineering Gate (QG-3)

Gate: **QG-3 — Engineering Gate**
Version: 1.0.0

All criteria are evaluated using the canonical contract in [`../../SHARED_CONTRACTS.md`](../../SHARED_CONTRACTS.md).

## EN-01 — MUST

**Criterion:** Static analysis and linting/type checks pass with no critical errors.

- **Normative level:** `MUST`
- **Primary source(s):** SWEBOK v4; ISO/IEC 25010:2023 (Maintainability)
- **Required evidence:** CI logs, linter/type-check configs, analyzer reports
- **Pass signal:** Required static checks run and critical errors are zero.
- **Fail signal:** Critical lint/type/static-analysis errors present or checks not executed.
- **Verification status options:** `Pass` / `Fail` / `Partial` / `Not Assessed` / `Blocked` / `Needs Verification` / `Waived` (SHOULD only, per shared contract).
- **Boundary note:** If evidence indicates ownership by another gate, record a referral per SHARED_CONTRACTS §7; do not double-count.

## EN-02 — MUST

**Criterion:** Modularity and separation of concerns are preserved; architectural layers/dependency rules are not violated.

- **Normative level:** `MUST`
- **Primary source(s):** ISO/IEC 25010:2023 (Maintainability); SWEBOK v4
- **Required evidence:** Module boundaries, dependency rules, import graphs, architecture tests/review
- **Pass signal:** Code respects module/layer boundaries and dependency direction.
- **Fail signal:** Layer violations/cyclic dependencies/spaghetti coupling in critical paths.
- **Verification status options:** `Pass` / `Fail` / `Partial` / `Not Assessed` / `Blocked` / `Needs Verification` / `Waived` (SHOULD only, per shared contract).
- **Boundary note:** If evidence indicates ownership by another gate, record a referral per SHARED_CONTRACTS §7; do not double-count.

## EN-03 — MUST

**Criterion:** Automated unit/integration tests exist for core logic and run deterministically (no flaky tests).

- **Normative level:** `MUST`
- **Primary source(s):** SWEBOK v4
- **Required evidence:** CI test results, test suites, flake/quarantine records
- **Pass signal:** Core logic covered by deterministic tests; CI green.
- **Fail signal:** Missing core tests, failing tests, or unresolved flaky tests blocking trust.
- **Verification status options:** `Pass` / `Fail` / `Partial` / `Not Assessed` / `Blocked` / `Needs Verification` / `Waived` (SHOULD only, per shared contract).
- **Boundary note:** If evidence indicates ownership by another gate, record a referral per SHARED_CONTRACTS §7; do not double-count.

## EN-04 — SHOULD

**Criterion:** Complexity and unit size are controlled (cyclomatic complexity / maintainability thresholds).

- **Normative level:** `SHOULD`
- **Primary source(s):** ISO/IEC 25010:2023 (Maintainability)
- **Required evidence:** Complexity reports (SonarQube or equivalent), review notes
- **Pass signal:** Hotspots are within agreed thresholds or have remediation plan.
- **Fail signal:** Unmanaged complexity hotspots in critical code (SHOULD gap).
- **Verification status options:** `Pass` / `Fail` / `Partial` / `Not Assessed` / `Blocked` / `Needs Verification` / `Waived` (SHOULD only, per shared contract).
- **Boundary note:** If evidence indicates ownership by another gate, record a referral per SHARED_CONTRACTS §7; do not double-count.

## EN-05 — MUST

**Criterion:** Defensive coding is applied: explicit error handling, input/boundary checks, no silent catches.

- **Normative level:** `MUST`
- **Primary source(s):** SWEBOK v4; ISO/IEC 25010:2023 (Reliability/Maintainability)
- **Required evidence:** Code review evidence, error-handling patterns, exception handling tests
- **Pass signal:** Errors are handled explicitly; invalid states fail safely and observably.
- **Fail signal:** Silent catches/swallowed errors/unchecked boundaries in critical flows.
- **Verification status options:** `Pass` / `Fail` / `Partial` / `Not Assessed` / `Blocked` / `Needs Verification` / `Waived` (SHOULD only, per shared contract).
- **Boundary note:** If evidence indicates ownership by another gate, record a referral per SHARED_CONTRACTS §7; do not double-count.

## EN-06 — SHOULD

**Criterion:** Technical debt is tracked; no undocumented temporary TODO/FIXME without ticket.

- **Normative level:** `SHOULD`
- **Primary source(s):** SWEBOK v4
- **Required evidence:** Debt register, TODO/FIXME scan linked to tickets
- **Pass signal:** Debt items are visible, prioritized, and linked to work items.
- **Fail signal:** Untracked TODO/FIXME or hidden debt in critical areas (SHOULD gap).
- **Verification status options:** `Pass` / `Fail` / `Partial` / `Not Assessed` / `Blocked` / `Needs Verification` / `Waived` (SHOULD only, per shared contract).
- **Boundary note:** If evidence indicates ownership by another gate, record a referral per SHARED_CONTRACTS §7; do not double-count.
