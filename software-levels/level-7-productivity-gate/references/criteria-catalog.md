# Criteria Catalog — Level 7 Productivity & Delivery Gate (QG-7)

Gate: **QG-7 — Productivity & Delivery Gate**
Version: 1.0.0

All criteria are evaluated using the canonical contract in [`../../SHARED_CONTRACTS.md`](../../SHARED_CONTRACTS.md).

## PR-01 — MUST

**Criterion:** DORA five metrics are tracked automatically (Deployment Frequency, Lead Time for Changes, Failed Deployment Recovery Time, Change Failure Rate, Deployment Rework Rate).

- **Normative level:** `MUST`
- **Primary source(s):** DORA (Google Cloud) 2024/2025 model
- **Required evidence:** DORA dashboard, data sources (Git/CI/CD/incidents), metric definitions
- **Pass signal:** All five metrics are defined, measured, and visible at team/system level.
- **Fail signal:** Missing core DORA metrics or manual unverifiable reporting for critical delivery system.
- **Verification status options:** `Pass` / `Fail` / `Partial` / `Not Assessed` / `Blocked` / `Needs Verification` / `Waived` (SHOULD only, per shared contract).
- **Boundary note:** If evidence indicates ownership by another gate, record a referral per SHARED_CONTRACTS §7; do not double-count.

## PR-02 — SHOULD

**Criterion:** Deployment Rework Rate is used to detect repeated fix-forward/fix-of-fix release churn.

- **Normative level:** `SHOULD`
- **Primary source(s):** DORA 2024/2025 guidance
- **Required evidence:** Rework-rate definition and trend chart
- **Pass signal:** Rework rate is visible and reviewed with CFR/FDRT.
- **Fail signal:** Rework/churn not measured (SHOULD gap).
- **Verification status options:** `Pass` / `Fail` / `Partial` / `Not Assessed` / `Blocked` / `Needs Verification` / `Waived` (SHOULD only, per shared contract).
- **Boundary note:** If evidence indicates ownership by another gate, record a referral per SHARED_CONTRACTS §7; do not double-count.

## PR-03 — MUST

**Criterion:** Raw activity metrics (commit count/LOC/PR count) are not used for individual performance evaluation (Anti-Goodhart policy).

- **Normative level:** `MUST`
- **Primary source(s):** SPACE Framework
- **Required evidence:** Measurement policy, performance review guidelines, dashboard access policy
- **Pass signal:** Policy explicitly forbids individual ranking by raw activity metrics; team/system metrics used instead.
- **Fail signal:** Individuals evaluated/ranked by raw activity metrics.
- **Verification status options:** `Pass` / `Fail` / `Partial` / `Not Assessed` / `Blocked` / `Needs Verification` / `Waived` (SHOULD only, per shared contract).
- **Boundary note:** If evidence indicates ownership by another gate, record a referral per SHARED_CONTRACTS §7; do not double-count.

## PR-04 — SHOULD

**Criterion:** Developer Experience (DevEx) is measured (CI feedback time, cognitive load, flow friction).

- **Normative level:** `SHOULD`
- **Primary source(s):** SPACE; DevEx framework (DX/ACM queueing research context)
- **Required evidence:** CI duration/queue stats, developer survey, friction log
- **Pass signal:** DevEx signals are collected and reviewed periodically.
- **Fail signal:** No DevEx measurement; delivery pain invisible (SHOULD gap).
- **Verification status options:** `Pass` / `Fail` / `Partial` / `Not Assessed` / `Blocked` / `Needs Verification` / `Waived` (SHOULD only, per shared contract).
- **Boundary note:** If evidence indicates ownership by another gate, record a referral per SHARED_CONTRACTS §7; do not double-count.

## PR-05 — SHOULD

**Criterion:** Error-budget exhaustion is linked to release-throttle/stabilization decisions.

- **Normative level:** `SHOULD`
- **Primary source(s):** DORA; Google SRE (Error Budget Policy)
- **Required evidence:** Error budget policy, release decision records, incident/release linkage
- **Pass signal:** When budget burns/exhausts, policy triggers stabilization actions.
- **Fail signal:** No governance link between reliability signal and release pace (SHOULD gap).
- **Verification status options:** `Pass` / `Fail` / `Partial` / `Not Assessed` / `Blocked` / `Needs Verification` / `Waived` (SHOULD only, per shared contract).
- **Boundary note:** If evidence indicates ownership by another gate, record a referral per SHARED_CONTRACTS §7; do not double-count.
