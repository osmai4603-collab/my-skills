# Criteria Catalog — Level 5 Operational Gate (QG-5)

Gate: **QG-5 — Operational Gate**
Version: 1.0.0

All criteria are evaluated using the canonical contract in [`../../SHARED_CONTRACTS.md`](../../SHARED_CONTRACTS.md).

## OP-01 — MUST

**Criterion:** SLIs/SLOs and Error Budget are defined for critical services.

- **Normative level:** `MUST`
- **Primary source(s):** Google SRE (SLOs, Error Budget)
- **Required evidence:** SLO document, SLI queries/definitions, error budget policy
- **Pass signal:** Critical user journeys/services have measurable SLOs and error budget policy.
- **Fail signal:** No SLOs/error budget for critical production service.
- **Verification status options:** `Pass` / `Fail` / `Partial` / `Not Assessed` / `Blocked` / `Needs Verification` / `Waived` (SHOULD only, per shared contract).
- **Boundary note:** If evidence indicates ownership by another gate, record a referral per SHARED_CONTRACTS §7; do not double-count.

## OP-02 — MUST

**Criterion:** Observability triad is integrated (metrics, logs, traces) with unified standard (OpenTelemetry).

- **Normative level:** `MUST`
- **Primary source(s):** OpenTelemetry; Google SRE observability practices
- **Required evidence:** Telemetry config, dashboards, structured logs, trace sampling/correlation
- **Pass signal:** Metrics/logs/traces exist and can be correlated for critical flows.
- **Fail signal:** Blind spots prevent diagnosing production incidents.
- **Verification status options:** `Pass` / `Fail` / `Partial` / `Not Assessed` / `Blocked` / `Needs Verification` / `Waived` (SHOULD only, per shared contract).
- **Boundary note:** If evidence indicates ownership by another gate, record a referral per SHARED_CONTRACTS §7; do not double-count.

## OP-03 — MUST

**Criterion:** Multi-window burn-rate alerting is configured for user-impacting symptoms.

- **Normative level:** `MUST`
- **Primary source(s):** Google SRE Workbook (Alerting on SLOs)
- **Required evidence:** Alert rules, paging policy, burn-rate thresholds, alert tests
- **Pass signal:** Alerts are symptom/SLO-based and actionable.
- **Fail signal:** Only infrastructure-cause alerts or no actionable burn-rate alerts.
- **Verification status options:** `Pass` / `Fail` / `Partial` / `Not Assessed` / `Blocked` / `Needs Verification` / `Waived` (SHOULD only, per shared contract).
- **Boundary note:** If evidence indicates ownership by another gate, record a referral per SHARED_CONTRACTS §7; do not double-count.

## OP-04 — MUST

**Criterion:** A tested rollback or feature-flag mitigation path exists.

- **Normative level:** `MUST`
- **Primary source(s):** AWS Well-Architected (Operational Excellence); Google SRE release engineering
- **Required evidence:** Rollback runbook/procedure, previous release artifacts, feature flag controls, staging rollback test
- **Pass signal:** Rollback/mitigation is tested and executable within acceptable time.
- **Fail signal:** No tested rollback/kill-switch for risky changes.
- **Verification status options:** `Pass` / `Fail` / `Partial` / `Not Assessed` / `Blocked` / `Needs Verification` / `Waived` (SHOULD only, per shared contract).
- **Boundary note:** If evidence indicates ownership by another gate, record a referral per SHARED_CONTRACTS §7; do not double-count.

## OP-05 — SHOULD

**Criterion:** Runbooks exist for critical alerts/incidents and are linked from alerts.

- **Normative level:** `SHOULD`
- **Primary source(s):** Google SRE; AWS Well-Architected
- **Required evidence:** Runbook links in alert definitions, on-call docs
- **Pass signal:** Critical alerts have current runbooks with owner/steps.
- **Fail signal:** Critical alerts lack runbooks (SHOULD gap).
- **Verification status options:** `Pass` / `Fail` / `Partial` / `Not Assessed` / `Blocked` / `Needs Verification` / `Waived` (SHOULD only, per shared contract).
- **Boundary note:** If evidence indicates ownership by another gate, record a referral per SHARED_CONTRACTS §7; do not double-count.

## OP-06 — SHOULD

**Criterion:** Blameless post-mortems are performed with tracked corrective actions.

- **Normative level:** `SHOULD`
- **Primary source(s):** Google SRE (Postmortem Culture)
- **Required evidence:** Postmortem records, action items, follow-up status
- **Pass signal:** Incidents produce learning and tracked remediations.
- **Fail signal:** Repeated incidents without postmortem/action closure (SHOULD gap).
- **Verification status options:** `Pass` / `Fail` / `Partial` / `Not Assessed` / `Blocked` / `Needs Verification` / `Waived` (SHOULD only, per shared contract).
- **Boundary note:** If evidence indicates ownership by another gate, record a referral per SHARED_CONTRACTS §7; do not double-count.
