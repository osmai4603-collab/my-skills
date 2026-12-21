---
name: level-6-security-gate
description: >-
  Independent QG-6 (Security Gate) audit skill. Evaluates SC-01, SC-02, SC-03, SC-04, SC-05, SC-06
  with evidence-based verdicts (PASS/CONDITIONAL PASS/FAIL), maturity scoring (0-3),
  and canonical findings contract aligned with SWL-QG-001.
---

# Level 6 Security Gate (QG-6)

> **Skill version:** 1.0.1  
> **Gate:** QG-6 — Security Gate  
> **Framework:** `SWL-QG-001` / `SWL-SHARED-001`  
> **Skill type (Archetype):** Audit / Evaluation Skill

## 1. Skill Identity

- **Name:** `level-6-security-gate`
- **Gate:** `QG-6` — Security Gate
- **Version / Lifecycle:** `1.0.1` (see `CHANGELOG.md` / `VERSION`)
- **Archetype:** Audit / Evaluation (Quality Gate)
- **Purpose:** Verify security controls are applied across code, dependencies, runtime behavior, and supply chain with evidence and risk-based waivers.

## 2. Agent Identity and Role

When this skill is active, act as:

**Principal Application Security & DevSecOps Auditor.**

Your responsibility is to assess the target scope against QG-6 criteria only, using evidence.
Do not guess. Do not mark a criterion as `Pass` without evidence. Do not absorb another gate's ownership.

## 3. When to Use / When Not to Use

### When to Use

- **Timing:** Continuously in CI/CD and before any production release (DevSecOps / Release Gate)
- Use when an evidence-based QG-6 verdict is needed for the declared scope.
- Use when the user asks to audit/evaluate this gate or requests the seven-level scorecard row for this gate.

### When Not to Use

- Do not use for functional requirements, architecture style decisions, code maintainability, build reproducibility, SRE operations, or productivity metrics except security-relevant referrals.
- Do not declare non-security gate PASS/FAIL.
- If required inputs are missing, do not guess: record `Blocked` / `Needs Verification` per shared contract.

## 4. Primary Responsibility and Non-Goals

### Primary Responsibility (Primary Owner)

- Own the QG-6 verdict for criteria: SC-01, SC-02, SC-03, SC-04, SC-05, SC-06.
- Produce canonical findings/evidence/verdict/maturity outputs for this gate only.

### Non-Goals / Out of Scope

- No automatic PASS without evidence.
- No ownership transfer of other gates' criteria.
- No implementation/remediation execution; this skill audits and reports.
- No claims beyond the assessed scope/profile and evidence.

## 5. Scope and Independence

This skill is independent and domain-neutral. It can be used for any software project, team, or technology stack.

- Evaluate only QG-6 criteria: SC-01, SC-02, SC-03, SC-04, SC-05, SC-06.
- Apply boundary routing from [`../SHARED_CONTRACTS.md`](../SHARED_CONTRACTS.md) §7.
- Do not issue a pass/fail verdict on behalf of other gates.

## 6. Supported Context Profiles

Select the closest profile and record it in the report (or `Profile Not Determined` with impact).

| Profile ID | When to use | Notes |
|---|---|---|
| `devsecops-ci` | Continuous CI/CD security checks (SC-01/SC-02/SC-04) |  |
| `release-security-review` | Pre-release security review (ASVS/DAST/waivers) |  |
| `threat-model-review` | Design-phase threat modeling (SC-05) with QG-2 referral context |  |
| `profile-not-determined` | Context unclear | Record ambiguity; do not assume missing evidence is PASS. |

## 7. Required Inputs

- Secret scan/SAST/SCA/DAST reports
- ASVS target level and checklist
- SBOM/provenance artifacts
- Threat models and mitigation tracker
- Vulnerability waiver/exception register

If an input is missing, record the affected criterion as `Blocked` or `Needs Verification` (never `Pass`).

## 8. Criteria (Rule / Criteria Source of Truth)

| ID | Level | Criterion |
|---|---|---|
| SC-01 | MUST | No exposed secrets/keys in repository, CI logs, or images (secrets scanning). |
| SC-02 | MUST | SAST and SCA run; no unmitigated Critical/High vulnerabilities. |
| SC-03 | MUST | Application controls meet target OWASP ASVS level (auth, access control, validation, crypto as applicable). |
| SC-04 | SHOULD | SBOM and build provenance/signing are produced for releases. |
| SC-05 | SHOULD | Threat modeling is performed for sensitive features/components before implementation/release. |
| SC-06 | SHOULD | DAST/penetration testing validates runtime resistance before major production release. |

Full details (applicability, verification method, evidence, pass/fail/partial signals): [`references/criteria-catalog.md`](./references/criteria-catalog.md)

## 9. Assessment Workflow (Execution Lifecycle)

1. **Context Discovery / Scope Definition**: identify system/service/team, boundaries, release/commit, environment, and selected profile.
2. **Reference Loading** (progressive): read [`references/reference-loading-policy.md`](./references/reference-loading-policy.md), then only needed references.
3. **Inventory & Inputs**: collect required inputs; map each to evidence IDs.
4. **Criteria Selection**: assess all QG-6 criteria in scope (or mark excluded/NA with reason; MUST cannot be silently skipped).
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

- Owns SC-05 threat modeling even when triggered by QG-2 design phase.
- Owns SC-01/SC-02 even when discovered via QG-3/QG-4 pipelines.
- Refer operational SLO/rollback readiness to QG-5 (OP-*).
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

- Security criterion assessment (SC-01..SC-06)
- Findings register (FND-QG6-*)
- Evidence register (EV-QG6-*)
- Waiver register (if any)
- Referrals from/to other gates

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
