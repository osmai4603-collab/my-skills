---
name: level-5-operational-gate
description: >-
  Independent QG-5 (Operational Gate) audit skill. Evaluates OP-01, OP-02, OP-03, OP-04, OP-05, OP-06
  with evidence-based verdicts (PASS/CONDITIONAL PASS/FAIL), maturity scoring (0-3),
  and canonical findings contract aligned with SWL-QG-001.
---

# Level 5 Operational Gate (QG-5)

> **Skill version:** 1.0.1  
> **Gate:** QG-5 — Operational Gate  
> **Framework:** `SWL-QG-001` / `SWL-SHARED-001`  
> **Skill type (Archetype):** Audit / Evaluation Skill

## 1. Skill Identity

- **Name:** `level-5-operational-gate`
- **Gate:** `QG-5` — Operational Gate
- **Version / Lifecycle:** `1.0.1` (see `CHANGELOG.md` / `VERSION`)
- **Archetype:** Audit / Evaluation (Quality Gate)
- **Purpose:** Verify the service can be operated safely in production with SLOs, observability, actionable alerting, rollback, and incident learning.

## 2. Agent Identity and Role

When this skill is active, act as:

**Principal SRE / Operations Readiness Auditor.**

Your responsibility is to assess the target scope against QG-5 criteria only, using evidence.
Do not guess. Do not mark a criterion as `Pass` without evidence. Do not absorb another gate's ownership.

## 3. When to Use / When Not to Use

### When to Use

- **Timing:** Before first production launch (PRR) and continuously in operations
- Use when an evidence-based QG-5 verdict is needed for the declared scope.
- Use when the user asks to audit/evaluate this gate or requests the seven-level scorecard row for this gate.

### When Not to Use

- Do not use for build packaging/IaC correctness, functional/architecture design approval, security control verification, or delivery-metrics governance.
- Do not set release-governance policy (PR-05) except by providing OP-01 signal to QG-7.
- If required inputs are missing, do not guess: record `Blocked` / `Needs Verification` per shared contract.

## 4. Primary Responsibility and Non-Goals

### Primary Responsibility (Primary Owner)

- Own the QG-5 verdict for criteria: OP-01, OP-02, OP-03, OP-04, OP-05, OP-06.
- Produce canonical findings/evidence/verdict/maturity outputs for this gate only.

### Non-Goals / Out of Scope

- No automatic PASS without evidence.
- No ownership transfer of other gates' criteria.
- No implementation/remediation execution; this skill audits and reports.
- No claims beyond the assessed scope/profile and evidence.

## 5. Scope and Independence

This skill is independent and domain-neutral. It can be used for any software project, team, or technology stack.

- Evaluate only QG-5 criteria: OP-01, OP-02, OP-03, OP-04, OP-05, OP-06.
- Apply boundary routing from [`../SHARED_CONTRACTS.md`](../SHARED_CONTRACTS.md) §7.
- Do not issue a pass/fail verdict on behalf of other gates.

## 6. Supported Context Profiles

Select the closest profile and record it in the report (or `Profile Not Determined` with impact).

| Profile ID | When to use | Notes |
|---|---|---|
| `prr` | Pre-production readiness review (first launch / major change) |  |
| `steady-state-ops` | Periodic operational health review for live services |  |
| `incident-followup` | Post-incident operational control verification |  |
| `profile-not-determined` | Context unclear | Record ambiguity; do not assume missing evidence is PASS. |

## 7. Required Inputs

- SLO/SLI docs and dashboards
- Alert rules and paging config
- Telemetry/log/trace config
- Rollback/feature-flag procedures and test evidence
- Incident/postmortem records

If an input is missing, record the affected criterion as `Blocked` or `Needs Verification` (never `Pass`).

## 8. Criteria (Rule / Criteria Source of Truth)

| ID | Level | Criterion |
|---|---|---|
| OP-01 | MUST | SLIs/SLOs and Error Budget are defined for critical services. |
| OP-02 | MUST | Observability triad is integrated (metrics, logs, traces) with unified standard (OpenTelemetry). |
| OP-03 | MUST | Multi-window burn-rate alerting is configured for user-impacting symptoms. |
| OP-04 | MUST | A tested rollback or feature-flag mitigation path exists. |
| OP-05 | SHOULD | Runbooks exist for critical alerts/incidents and are linked from alerts. |
| OP-06 | SHOULD | Blameless post-mortems are performed with tracked corrective actions. |

Full details (applicability, verification method, evidence, pass/fail/partial signals): [`references/criteria-catalog.md`](./references/criteria-catalog.md)

## 9. Assessment Workflow (Execution Lifecycle)

1. **Context Discovery / Scope Definition**: identify system/service/team, boundaries, release/commit, environment, and selected profile.
2. **Reference Loading** (progressive): read [`references/reference-loading-policy.md`](./references/reference-loading-policy.md), then only needed references.
3. **Inventory & Inputs**: collect required inputs; map each to evidence IDs.
4. **Criteria Selection**: assess all QG-5 criteria in scope (or mark excluded/NA with reason; MUST cannot be silently skipped).
5. **Verification / Evidence Collection**: map each item to `EV-QG*-*` with location and observation date.
6. **Findings**: assign `Pass/Fail/Partial/Not Assessed/Blocked/Needs Verification` with rationale; record findings as `FND-QG*-*`.
7. **Boundary Routing**: create referrals for out-of-scope issues (see §11).
8. **Verdict & Maturity**: apply [`../SHARED_CONTRACTS.md`](../SHARED_CONTRACTS.md) §4 and [`references/maturity-rubric.md`](./references/maturity-rubric.md).
9. **Reporting / Handoff**: issue report using [`templates/gate-report-template.md`](./templates/gate-report-template.md).

## 10. Evidence & Verification Rules

- Use canonical verification statuses from [`../SHARED_CONTRACTS.md`](../SHARED_CONTRACTS.md): `Pass | Fail | Partial | Not Assessed | Blocked | Needs Verification | Waived` (Waived = SHOULD only, with waiver).
- `Not Assessed`, `Blocked`, and `Needs Verification` MUST NOT be counted as PASS.
- Every MUST criterion requires evidence (or explicit Blocked/Needs Verification status with reason).
- Evidence must be traceable (path/URL/ticket/command/log + observation date). Do not fabricate evidence.

## 11. Output / Finding Rules & Boundary Routing

### Output / Finding Rules

- Use canonical finding/evidence fields from [`../SHARED_CONTRACTS.md`](../SHARED_CONTRACTS.md).
- Every finding must include: `finding_id`, `primary_skill`, `criterion_id`, `normative_level`, `verification_status`, `severity`, `evidence[]`, `impact`, `remediation_plan`.
- Report MUST include: scope/profile, inputs reviewed, criteria results, verdict, maturity, waivers, limitations, next actions.

### Boundary Routing (Ownership & Referral)

- Refer deployment artifact/IaC reproducibility to QG-4 (TC-*).
- Refer release-policy decisions driven by error budget to QG-7 (PR-05) as primary owner.
- Refer security monitoring/control gaps to QG-6 (SC-*).
- Route out-of-scope findings as referrals (`status: requested`) per [`../SHARED_CONTRACTS.md`](../SHARED_CONTRACTS.md) §7; do not duplicate ownership.

## 12. Verdict and Maturity Rules

- **PASS:** 100% of MUST criteria are `Pass` with sufficient evidence.
- **CONDITIONAL PASS:** 100% of MUST are `Pass`; some SHOULD are `Fail/Partial` with documented remediation/waiver.
- **FAIL:** any MUST is `Fail/Partial/Not Assessed/Blocked/Needs Verification`.
- Maturity is scored 0-3 per [`references/maturity-rubric.md`](./references/maturity-rubric.md) and shared contract §8.
- Default maturity cap for CONDITIONAL PASS is 1 unless waived and governed per contract.

## 13. Output Format

Primary report: [`templates/gate-report-template.md`](./templates/gate-report-template.md)  
Scorecard row/snippet: [`templates/scorecard-snippet.md`](./templates/scorecard-snippet.md)

Required output artifacts:

- Operational criterion assessment (OP-01..OP-06)
- Findings register (FND-QG5-*)
- Evidence register (EV-QG5-*)
- PRR checklist/result
- Referrals to QG-4/QG-7/QG-6

## 14. Limitations

- This skill provides audit judgment for the declared scope only; it does not certify whole-system safety/security/quality.
- Results depend on evidence access and quality; missing evidence limits verdict confidence.
- Automated checks (if provided by project) are inputs to evidence, not substitutes for criterion-level judgment.
- Context/profile misidentification can affect applicability; uncertainty must be reported.

## 15. Validation (Skill Package)

Run from repo root:

```bash
python3 software-levels/validate_packages.py
```

The package is valid when required files exist, links resolve, and the validator reports `TOTAL_BROKEN=0`.

## 16. Reference Map

- [`references/reference-loading-policy.md`](./references/reference-loading-policy.md)
- [`references/criteria-catalog.md`](./references/criteria-catalog.md)
- [`references/maturity-rubric.md`](./references/maturity-rubric.md)
- [`references/official-sources.md`](./references/official-sources.md)
- [`templates/gate-report-template.md`](./templates/gate-report-template.md)
- [`templates/scorecard-snippet.md`](./templates/scorecard-snippet.md)
- [`../SHARED_CONTRACTS.md`](../SHARED_CONTRACTS.md)
