# Criteria Catalog — Level 2 Architectural Gate (QG-2)

Gate: **QG-2 — Architectural Gate**
Version: 1.0.0

All criteria are evaluated using the canonical contract in [`../../SHARED_CONTRACTS.md`](../../SHARED_CONTRACTS.md).

## AR-01 — MUST

**Criterion:** Architecture is documented through clear multi-view diagrams (Context, Containers, Components).

- **Normative level:** `MUST`
- **Primary source(s):** ISO/IEC/IEEE 42010:2022; C4 Model
- **Required evidence:** C4 L1-L3 diagrams (or equivalent views), system context, component responsibilities
- **Pass signal:** L1-L3 views exist, are current, and match scope.
- **Fail signal:** Missing/outdated views prevent understanding system structure and responsibilities.
- **Verification status options:** `Pass` / `Fail` / `Partial` / `Not Assessed` / `Blocked` / `Needs Verification` / `Waived` (SHOULD only, per shared contract).
- **Boundary note:** If evidence indicates ownership by another gate, record a referral per SHARED_CONTRACTS §7; do not double-count.

## AR-02 — MUST

**Criterion:** Key architectural decisions and trade-offs are recorded in ADRs.

- **Normative level:** `MUST`
- **Primary source(s):** SEI/CMU architecture practices; arc42
- **Required evidence:** ADR log with context, options, decision, consequences, status
- **Pass signal:** Material decisions have ADRs with trade-offs and consequences.
- **Fail signal:** Critical decisions undocumented or rationale unknown.
- **Verification status options:** `Pass` / `Fail` / `Partial` / `Not Assessed` / `Blocked` / `Needs Verification` / `Waived` (SHOULD only, per shared contract).
- **Boundary note:** If evidence indicates ownership by another gate, record a referral per SHARED_CONTRACTS §7; do not double-count.

## AR-03 — MUST

**Criterion:** Non-functional quality attribute scenarios are quantified (performance, reliability, flexibility, safety etc.).

- **Normative level:** `MUST`
- **Primary source(s):** SEI/CMU (ATAM/quality attributes); ISO/IEC 25010:2023
- **Required evidence:** Quality attribute scenario table with stimulus/response/measure
- **Pass signal:** Key quality attributes have measurable scenarios/thresholds.
- **Fail signal:** Quality goals are vague/non-measurable for critical attributes.
- **Verification status options:** `Pass` / `Fail` / `Partial` / `Not Assessed` / `Blocked` / `Needs Verification` / `Waived` (SHOULD only, per shared contract).
- **Boundary note:** If evidence indicates ownership by another gate, record a referral per SHARED_CONTRACTS §7; do not double-count.

## AR-04 — MUST

**Criterion:** Data boundaries and responsibilities are defined; distributed monolith coupling is prevented.

- **Normative level:** `MUST`
- **Primary source(s):** SEI/CMU; SWEBOK v4
- **Required evidence:** Ownership map, data store ownership, integration contracts, dependency rules
- **Pass signal:** Each service/component owns its data/contracts; sync chatty coupling avoided.
- **Fail signal:** Shared DB/write ownership or tight cross-service coupling creates distributed monolith risk.
- **Verification status options:** `Pass` / `Fail` / `Partial` / `Not Assessed` / `Blocked` / `Needs Verification` / `Waived` (SHOULD only, per shared contract).
- **Boundary note:** If evidence indicates ownership by another gate, record a referral per SHARED_CONTRACTS §7; do not double-count.

## AR-05 — SHOULD

**Criterion:** Cross-cutting concepts are documented (auth, logging, error handling, caching, config etc.).

- **Normative level:** `SHOULD`
- **Primary source(s):** arc42
- **Required evidence:** arc42 cross-cutting concepts section or equivalent
- **Pass signal:** Cross-cutting concerns have consistent project-wide approach.
- **Fail signal:** Critical cross-cutting behavior inconsistent/implicit (SHOULD gap).
- **Verification status options:** `Pass` / `Fail` / `Partial` / `Not Assessed` / `Blocked` / `Needs Verification` / `Waived` (SHOULD only, per shared contract).
- **Boundary note:** If evidence indicates ownership by another gate, record a referral per SHARED_CONTRACTS §7; do not double-count.

## AR-06 — SHOULD

**Criterion:** Architecture trade-off review performed for critical systems (ATAM-lite/review record).

- **Normative level:** `SHOULD`
- **Primary source(s):** SEI ATAM
- **Required evidence:** Review minutes, risk/risk-theme matrix, mitigation actions
- **Pass signal:** Architecture risks/trade-offs reviewed and tracked.
- **Fail signal:** No review record for critical architecture (SHOULD gap).
- **Verification status options:** `Pass` / `Fail` / `Partial` / `Not Assessed` / `Blocked` / `Needs Verification` / `Waived` (SHOULD only, per shared contract).
- **Boundary note:** If evidence indicates ownership by another gate, record a referral per SHARED_CONTRACTS §7; do not double-count.
