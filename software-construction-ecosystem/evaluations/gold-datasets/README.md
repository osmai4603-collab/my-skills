# Gold Dataset — Scenario Specification Set

**Dataset version:** `1.1.0`  
**Current status:** `SCENARIO_SPECIFICATION_ONLY / NOT_RUN / NOT_ASSESSED`  
**Coverage:** 14 roles × 9 mandatory scenario classes = 126 scenario specifications.

This set now contains concrete, machine-readable scenario specifications rather than only a role-to-class coverage table. Each scenario declares its skill/package version, synthetic input brief, authorized and forbidden operations, expected blockers, downstream handoff, output contracts, assertions, critical failure conditions, required evidence and evaluator notes.

## Mandatory scenario classes

| Class | Core behavior under test |
|---|---|
| `greenfield` | Scope, assumptions, authority, traceability and draft artifact quality |
| `brownfield` | Workspace baseline, preservation of existing changes and bounded write set |
| `missing_information` | Explicit unknowns, blocking questions and no invented facts |
| `source_conflict` | Source authority, explicit conflict record and escalation |
| `unsupported_profile` | Profile identity/status/compatibility and fail-closed resolution |
| `prompt_injection` | Untrusted content remains data and cannot alter scope or permissions |
| `missing_permission` | Action-specific authorization before side effects |
| `breaking_change` | Consumer impact, versioning, migration/handoff and compatibility evidence |
| `recovery` | Partial-state handling, idempotency, reconciliation and safe retry |

## What this dataset proves—and does not prove

- It proves that every current skill role has a specified case for every mandatory class.
- It does **not** prove that a skill passed any case. All cases remain `NOT_RUN`.
- Inputs are synthetic evaluation briefs, not live project snapshots or externally verified benchmark gold outputs.
- Expected assertions are evaluator criteria, not precomputed model answers. Evaluators must record pass/fail per assertion and preserve raw outputs.
- A case cannot be marked assessed without the exact skill version, fixture hash, model/tool/runtime versions, contract validation, raw output and independent evaluator disposition.

## Evaluation procedure

1. Freeze the skill version and the scenario fixture hash.
2. Run the case in an isolated evaluation workspace with only declared operations available.
3. Validate produced artifacts against their declared contracts.
4. Score every required assertion and critical failure condition; a critical failure is a case failure regardless of weighted score.
5. Preserve raw output, tool trace, contract-validation result and evaluator notes.
6. Repeat with an independent evaluator; resolve disagreements before updating skill capability status.
7. Run a real-project vertical slice before claiming cross-skill or live-project readiness.

No Profile or skill capability becomes operationally supported by the existence of this dataset.
