# Criteria Catalog — Level 1 Functional Gate (QG-1)

Gate: **QG-1 — Functional Gate**
Version: 1.0.0

All criteria are evaluated using the canonical contract in [`../../SHARED_CONTRACTS.md`](../../SHARED_CONTRACTS.md).

## FN-01 — MUST

**Criterion:** Requirements cover all authorized tasks and user goals with no missing critical paths (Completeness).

- **Normative level:** `MUST`
- **Primary source(s):** ISO/IEC 25010:2023 (Functional Suitability); ISO/IEC/IEEE 29148:2018
- **Required evidence:** Approved SRS/User Stories scope, capability list, user goals, in-scope/out-of-scope statement
- **Pass signal:** All in-scope capabilities have defined requirements and no critical user goal lacks a path.
- **Fail signal:** Any critical authorized task/goal has no requirement or no reachable path.
- **Verification status options:** `Pass` / `Fail` / `Partial` / `Not Assessed` / `Blocked` / `Needs Verification` / `Waived` (SHOULD only, per shared contract).
- **Boundary note:** If evidence indicates ownership by another gate, record a referral per SHARED_CONTRACTS §7; do not double-count.

## FN-02 — MUST

**Criterion:** Each requirement is atomic, unambiguous, and verifiable.

- **Normative level:** `MUST`
- **Primary source(s):** ISO/IEC/IEEE 29148:2018; SWEBOK v4
- **Required evidence:** Requirement set/spec; review checklist; flagged ambiguous terms log
- **Pass signal:** Requirements avoid vague terms and can be objectively verified.
- **Fail signal:** Material requirements use ambiguous language or cannot be tested/verified.
- **Verification status options:** `Pass` / `Fail` / `Partial` / `Not Assessed` / `Blocked` / `Needs Verification` / `Waived` (SHOULD only, per shared contract).
- **Boundary note:** If evidence indicates ownership by another gate, record a referral per SHARED_CONTRACTS §7; do not double-count.

## FN-03 — MUST

**Criterion:** Acceptance criteria exist and are testable for every feature/functional requirement.

- **Normative level:** `MUST`
- **Primary source(s):** ISO/IEC/IEEE 29148:2018
- **Required evidence:** Acceptance criteria (Given/When/Then or equivalent), UAT/test cases mapping
- **Pass signal:** Each feature/requirement has clear pass/fail acceptance criteria.
- **Fail signal:** Missing or non-testable acceptance criteria for in-scope requirements.
- **Verification status options:** `Pass` / `Fail` / `Partial` / `Not Assessed` / `Blocked` / `Needs Verification` / `Waived` (SHOULD only, per shared contract).
- **Boundary note:** If evidence indicates ownership by another gate, record a referral per SHARED_CONTRACTS §7; do not double-count.

## FN-04 — SHOULD

**Criterion:** Domain boundaries and ubiquitous language are defined (DDD bounded contexts & glossary).

- **Normative level:** `SHOULD`
- **Primary source(s):** DDD; SWEBOK v4
- **Required evidence:** Glossary/ubiquitous language, bounded-context map, domain model
- **Pass signal:** Core domain terms and context boundaries are explicit and consistent.
- **Fail signal:** Critical terms conflict across teams/docs or boundaries are unknown (record as SHOULD gap).
- **Verification status options:** `Pass` / `Fail` / `Partial` / `Not Assessed` / `Blocked` / `Needs Verification` / `Waived` (SHOULD only, per shared contract).
- **Boundary note:** If evidence indicates ownership by another gate, record a referral per SHARED_CONTRACTS §7; do not double-count.

## FN-05 — SHOULD

**Criterion:** Bidirectional traceability exists between needs, requirements, and tests.

- **Normative level:** `SHOULD`
- **Primary source(s):** ISO/IEC/IEEE 29148:2018
- **Required evidence:** RTM/issue links/test mapping
- **Pass signal:** Needs↔requirements↔tests links can be traversed both ways for sampled scope.
- **Fail signal:** Traceability missing or broken for sampled critical scope (record as SHOULD gap).
- **Verification status options:** `Pass` / `Fail` / `Partial` / `Not Assessed` / `Blocked` / `Needs Verification` / `Waived` (SHOULD only, per shared contract).
- **Boundary note:** If evidence indicates ownership by another gate, record a referral per SHARED_CONTRACTS §7; do not double-count.

## FN-06 — MUST

**Criterion:** Edge cases and functional failure scenarios are documented.

- **Normative level:** `MUST`
- **Primary source(s):** ISO/IEC 25010:2023; ISO/IEC/IEEE 29148:2018
- **Required evidence:** Exception tables, negative scenarios, validation/error-handling business rules
- **Pass signal:** Critical edge/failure cases have defined expected functional behavior.
- **Fail signal:** Critical failure/edge behavior undefined, contradictory, or silently ignored.
- **Verification status options:** `Pass` / `Fail` / `Partial` / `Not Assessed` / `Blocked` / `Needs Verification` / `Waived` (SHOULD only, per shared contract).
- **Boundary note:** If evidence indicates ownership by another gate, record a referral per SHARED_CONTRACTS §7; do not double-count.
