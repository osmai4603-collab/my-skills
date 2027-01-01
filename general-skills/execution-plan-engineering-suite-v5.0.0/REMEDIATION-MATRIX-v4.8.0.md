# Independent Remediation Matrix — v4.8.0

**Baseline:** `execution-plan-engineering-v4.7.0` as supplied by the user.  
**Release type:** Remediation build; not independently agent-host qualified and not production approved.

## Status semantics

- `IMPLEMENTED & UNIT-TESTED`: code and targeted tests exist; this is not a claim of target-host qualification.
- `IMPLEMENTED — INTEGRATION EVIDENCE REQUIRED`: package-level behavior is implemented, but a live multi-agent/editor-host run is still required.
- `OPEN`: not completed in this build.

| ID | v4.7.0 finding | Priority | v4.8.0 change | Verification / remaining gate | Status |
|---|---|---:|---|---|---|
| EPE-470-001 | Cross-contract plan identity/version not enforced | P0 | Execution and Verification contracts carry `plan_id` and `plan_version`; integrated set validator requires both to match WorkPackage | Positive and mismatch tests; add external contract consumer test | IMPLEMENTED & UNIT-TESTED |
| EPE-470-002 | Duplicate AC and coverage IDs accepted | P0 | Duplicate acceptance, coverage and allowed-action IDs rejected | Positive/negative unit tests | IMPLEMENTED & UNIT-TESTED |
| EPE-470-003 | AC could reference requirement outside WorkPackage | P1 | Cross-reference containment check added | Negative unit test | IMPLEMENTED & UNIT-TESTED |
| EPE-470-004 | Lifecycle allowed uncontrolled backward transitions | P0 | Backward transition requires explicit rework authorization, change ID and reason | Unit tests; real plan workflow still required | IMPLEMENTED & UNIT-TESTED |
| EPE-470-005 | Closure/review could precede accepted verification | P0 | Closure requires PASS + ACCEPTED Verification Record for each DONE WorkPackage; post-review blocks unfinished work | Unit tests; integration workflow required | IMPLEMENTED & UNIT-TESTED |
| EPE-470-006 | Execution Record contract absent | P0 | Added Execution Record JSON Schema, example, validator and plan identity/revision linkage | Unit/schema tests; end-to-end handoff still required | IMPLEMENTED & UNIT-TESTED |
| EPE-470-007 | PASS could omit evidence sufficiency | P0 | Verification Record semantic validation requires sufficiency for PASS; validator rejects gaps, failed/skipped assertions and duplicate results; added execution/contract linkage and evidence-root resolution | Schema and semantic regression tests | IMPLEMENTED & UNIT-TESTED |
| EPE-470-008 | Negative actual measurements silently treated as zero | P1 | Negative/non-numeric values rejected; explicit zero distinguished from missing measurement | Boundary tests for negative, zero and missing values | IMPLEMENTED & UNIT-TESTED |
| EPE-470-009 | Change-impact CLI did not persist stale evidence | P1 | Added explicit `--apply-stale` with atomic manifest replacement; analysis remains read-only by default | Function-level stale propagation test; CLI persistence integration test remains recommended | IMPLEMENTED — INTEGRATION EVIDENCE REQUIRED |
| EPE-470-010 | Handoff contract version drift in skill instructions | P1 | Operational references aligned to 2.2.0 | Bundle/reference inventory required | IMPLEMENTED & UNIT-TESTED |
| EPE-470-011 | Execution Safety did not define required execution record return | P0 | Added mandatory Execution Record handback instructions | Agent-host workflow evidence required | IMPLEMENTED — INTEGRATION EVIDENCE REQUIRED |
| EPE-470-012 | Lifecycle and inter-skill end-to-end operation unproven | P0 | Added explicit lifecycle and record linkage rules | Independent Planner/Executor/Verifier run in supported host required | OPEN |
| EPE-470-013 | Independent agent-host qualification absent | P0 | Qualification status remains explicitly NOT_ASSESSED | Actual VS Code/Antigravity agent-host evidence required | OPEN |
| EPE-470-014 | Multi-environment qualification absent | P1 | No unsupported compatibility claim added | Python/OS/editor-host matrix required | OPEN |
| EPE-470-015 | Artifact-level reproducibility incomplete | P1 | No claim of closure; historical scenario evidence remains historical | Re-run generation and compare normalized plan/contracts/evidence artifacts | OPEN |
| EPE-470-016 | Skill files large; modularization not performed | P2 | Deferred to behavior-preserving refactor | Separate refactor and regression qualification | OPEN |

## Mandatory release gates

1. All P0 package-level defects are closed by tests.
2. The full local suite passes from a clean environment and exact counts are recorded.
3. Contract schemas, examples, validators and both skills remain synchronized.
4. Independent agent-host qualification is executed and archived; unit tests and role simulation cannot substitute.
5. Lifecycle integration proves plan → handoff → execution record → verification record → acceptance → post-execution review.
6. Production sign-off remains `NOT_GRANTED` until separately authorized operational qualification is completed.
