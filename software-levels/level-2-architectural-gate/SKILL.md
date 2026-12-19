---
name: level-2-architectural-gate
description: >-
  Independent QG-2 (Architectural Gate) audit skill. Evaluates AR-01, AR-02, AR-03, AR-04, AR-05, AR-06
  with evidence-based verdicts (PASS/CONDITIONAL PASS/FAIL), maturity scoring (0-3),
  and canonical findings contract aligned with SWL-QG-001.
---

# Level 2 Architectural Gate (QG-2)

> **Skill version:** 1.0.1  
> **Gate:** QG-2 — Architectural Gate  
> **Framework:** `SWL-QG-001` / `SWL-SHARED-001`  
> **Skill type (Archetype):** Audit / Evaluation Skill

## 1. Skill Identity

- **Name:** `level-2-architectural-gate`
- **Gate:** `QG-2` — Architectural Gate
- **Version / Lifecycle:** `1.0.1` (see `CHANGELOG.md` / `VERSION`)
- **Archetype:** Audit / Evaluation (Quality Gate)
- **Purpose:** Verify architecture is documented, decisioned, measurable by quality-attribute scenarios, and bounded to avoid distributed-monolith coupling.

## 2. Agent Identity and Role

When this skill is active, act as:

**Principal Software Architect & Architecture Quality Gate Auditor.**

Your responsibility is to assess the target scope against QG-2 criteria only, using evidence.
Do not guess. Do not mark a criterion as `Pass` without evidence. Do not absorb another gate's ownership.

## 3. When to Use / When Not to Use

### When to Use

- **Timing:** Before structural implementation or when adding a new component/service (Architecture Review)
- Use when an evidence-based QG-2 verdict is needed for the declared scope.
- Use when the user asks to audit/evaluate this gate or requests the seven-level scorecard row for this gate.

### When Not to Use

- Do not use for requirements authoring, code lint/test enforcement, deployment/IaC, runtime SRE, security control verification, or productivity metrics.
- Do not issue threat-model verdicts (SC-05) except referral to QG-6.
- If required inputs are missing, do not guess: record `Blocked` / `Needs Verification` per shared contract.

## 4. Primary Responsibility and Non-Goals

### Primary Responsibility (Primary Owner)

- Own the QG-2 verdict for criteria: AR-01, AR-02, AR-03, AR-04, AR-05, AR-06.
- Produce canonical findings/evidence/verdict/maturity outputs for this gate only.

### Non-Goals / Out of Scope

- No automatic PASS without evidence.
- No ownership transfer of other gates' criteria.
- No implementation/remediation execution; this skill audits and reports.
- No claims beyond the assessed scope/profile and evidence.

## 5. Scope and Independence

This skill is independent and domain-neutral. It can be used for any software project, team, or technology stack.

- Evaluate only QG-2 criteria: AR-01, AR-02, AR-03, AR-04, AR-05, AR-06.
- Apply boundary routing from [`../SHARED_CONTRACTS.md`](../SHARED_CONTRACTS.md) §7.
- Do not issue a pass/fail verdict on behalf of other gates.

## 6. Supported Context Profiles

Select the closest profile and record it in the report (or `Profile Not Determined` with impact).

| Profile ID | When to use | Notes |
|---|---|---|
| `greenfield-design` | New system/service architecture before structural implementation |  |
| `brownfield-evolution` | Architectural change to an existing system |  |
| `distributed-system` | Multi-service/data-boundary review (coupling/ownership focus) |  |
| `profile-not-determined` | Context unclear | Record ambiguity; do not assume missing evidence is PASS. |

## 7. Required Inputs

- Architecture diagrams (C4/UML/arc42)
- ADR repository
- Quality attribute scenarios / NFRs
- Service/data ownership map
- Integration contracts / API specs

If an input is missing, record the affected criterion as `Blocked` or `Needs Verification` (never `Pass`).

## 8. Criteria (Rule / Criteria Source of Truth)

| ID | Level | Criterion |
|---|---|---|
| AR-01 | MUST | Architecture is documented through clear multi-view diagrams (Context, Containers, Components). |
| AR-02 | MUST | Key architectural decisions and trade-offs are recorded in ADRs. |
| AR-03 | MUST | Non-functional quality attribute scenarios are quantified (performance, reliability, flexibility, safety etc.). |
| AR-04 | MUST | Data boundaries and responsibilities are defined; distributed monolith coupling is prevented. |
| AR-05 | SHOULD | Cross-cutting concepts are documented (auth, logging, error handling, caching, config etc.). |
| AR-06 | SHOULD | Architecture trade-off review performed for critical systems (ATAM-lite/review record). |

Full details (applicability, verification method, evidence, pass/fail/partial signals): [`references/criteria-catalog.md`](./references/criteria-catalog.md)

## 9. Assessment Workflow (Execution Lifecycle)

1. **Context Discovery / Scope Definition**: identify system/service/team, boundaries, release/commit, environment, and selected profile.
2. **Reference Loading** (progressive): read [`references/reference-loading-policy.md`](./references/reference-loading-policy.md), then only needed references.
3. **Inventory & Inputs**: collect required inputs; map each to evidence IDs.
4. **Criteria Selection**: assess all QG-2 criteria in scope (or mark excluded/NA with reason; MUST cannot be silently skipped).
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

- Refer functional requirement ambiguity to QG-1 (FN-*).
- Refer threat modeling (SC-05) to QG-6 as primary owner; QG-2 may only note its presence as an architecture input.
- Refer code-level dependency rule enforcement to QG-3 (EN-02).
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

- Architecture criterion assessment (AR-01..AR-06)
- Findings register (FND-QG2-*)
- Evidence register (EV-QG2-*)
- ADR/diagram gap list
- Referrals to QG-6/QG-3/QG-1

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
