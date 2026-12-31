# Repair Matrix Implementation — execution-plan-engineering v4.1.0

**Release state:** `DRAFT / NOT QUALIFIED`  
**Source baseline:** uploaded `execution-plan-engineering-v4.0.0.zip`  
**Change policy:** v4.0.0 source archive preserved; all modifications are in a separate v4.1.0 working copy.

## 1. Repair status

| ID | Priority | Required repair | Status | Implementation / evidence |
|---|---|---|---|---|
| EPE-001 | P0 | Typed Risk Schema, weighted score recalculation, escalation floors and minimum HIGH/CRITICAL controls | DONE | `plan-manifest.schema.json`; `validate_contract_bundle.py::score_risk`; H-006–H-009 tests |
| EPE-002 | P0 | Require evidence for PG0–PG8 PASS | DONE | Gate reviewer/time/evidence/current-PASS/reverse-link checks; H-001–H-005 |
| EPE-003 | P0 | Bidirectional requirement and acceptance coverage | DONE | IN_SCOPE → WorkPackage → Criterion checks; DELIVERY/ENABLER purpose; H-010–H-012 |
| EPE-004 | P0 | Enforce DAG order against schedule waves and parallel groups | DONE | Prerequisite sequence must precede dependent sequence; no dependency in same wave; H-013–H-014 |
| EPE-005 | P0 | Fix independent-review lookup ordering | DONE | Operational records indexed before Verification Record independence evaluation; H-018 |
| EPE-006 | P0 | Exact reference pinning for all operational records and Completion Decisions | DONE | Full contract type + ID + revision + schema checks; H-015–H-017 |
| EPE-007 | P1 | Support multiple Execution and Verification Contracts per WorkPackage | DONE | One-or-more baseline rule; aggregate criterion coverage across VCs; H-019 |
| EPE-008 | P1 | Complete Execution Safety integration | PARTIAL | Adapter mapping and ADP-001–ADP-010 requirements documented. Native `execution-safety` TCA upgrade and adapter execution/independent review remain pending. |
| EPE-009 | P1 | Complete TCA-TST-001 through TCA-TST-020 | PARTIAL | New H-001–H-020 adversarial validator suite automated; full original TCA operational-conformance campaign still requires the scenarios that depend on change control, security scanning, idempotency and execution-host behavior. |
| EPE-010 | P1 | Test record lifecycle and acceptance decision integrity | PARTIAL | Tests cover successful lifecycle, missing verification, failed execution, evidence traceability, N/A rationale, retry record preservation and duplicate attempt rejection. Additional interruption, output-change and recovery cases remain. |
| EPE-011 | P1 | Independent behavioral qualification of the planning agent | PENDING | Requires a controlled agent campaign; validator tests are not a substitute. |
| EPE-012 | P1 | Qualification within VS Code and Antigravity | PENDING | Requires execution by independent agents in the target editor hosts; not claimed in this package. |
| EPE-013 | P2 | Unify version, README, changelog and qualification statements | DONE | Updated README, SKILL front matter, Changelog and Release Qualification Report. |

## 2. Version transitions

| Artifact | v4.0.0 | v4.1.0 | Reason
|---|---|---|
| Skill | 4.0.0 | 4.1.0 | Validator and planning-control hardening |
| Plan Manifest Schema | 2.0.0 | 2.1.0 | Typed risk records and risk-register assessment |
| WorkPackage Contract | 1.0.0 | 1.1.0 | Explicit DELIVERY / ENABLER purpose and enabler rationale |
| Execution Contract | 1.0.0 | 1.0.0 | No schema change |
| Verification Contract | 1.0.0 | 1.0.0 | No schema change |
| Operational records | 1.0.0 | 1.0.0 | Semantic validation strengthened without changing record shape |

## 3. Evidence interpretation

`DONE` means the implementation and the listed local automated checks are present. It does not mean an external agent, editor host, integration system, or human review campaign has qualified the behavior. `PARTIAL` and `PENDING` are explicit release blockers for any claim of full qualification.

## 4. Release gate

The P0 defects listed in the v4.0.0 assessment have been addressed in code and have adversarial tests. The v4.1.0 package remains `DRAFT / NOT QUALIFIED` until EPE-008, EPE-009, EPE-010, EPE-011 and EPE-012 are completed and approved by the authorized release authority.
