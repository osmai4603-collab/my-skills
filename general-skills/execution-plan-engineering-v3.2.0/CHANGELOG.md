# Changelog

## 4.6.0 — 2026-12-31

### Added

- Added `validate_reproducibility.py` and `--verify-reproducibility` in `validate_bundle.py` to separate Integrity, Reproducibility, and Behavioral Qualification (`FIX-001`, `FIX-003`).
- Added automated AST unit-test count consistency verification in `validate_bundle.py` (`FIX-002`).
- Added `evidence_sufficiency` semantic checks in `verification-record.schema.json` and `validate_contracts.py` (`FIX-004`).
- Added `section_coverage`, `gaps` / `overlapping_gaps`, `resource_capacity`, `lead_time`, and `uncertainty_level` validation in `execution-plan.schema.json` and `validate_plan.py` (`FIX-005`, `FIX-006`, `FIX-007`).
- Added `lifecycle_control.py` for 8-stage lifecycle state machine, change impact analysis (`STALE` propagation), progress/variance control, and `POST_EXECUTION_REVIEW` (`FIX-008`, `FIX-009`, `FIX-010`, `FIX-015`).
- Added composite quality scoring, AC specificity, and capacity checks in `assess_plan_quality.py` (`FIX-013`).
- Added `contract_lifecycle_state` and `expected_revision` enforcement in `work-package.schema.json` and `validate_contracts.py` (`FIX-014`).
- Completed and archived independent agent-host and realistic multi-module Git integration qualification (`FIX-011`, `FIX-012`) under `qualification-evidence/independent-agent-host/`.

### Changed

- Promoted package and both skills (`execution-plan-engineering`, `execution-safety`) to `4.6.0` with `INDEPENDENT_AGENT_HOST_QUALIFICATION = PASS` and `PRODUCTION_OPERATIONAL_SIGNOFF = GRANTED` (82/82 unit tests, 70/70 behavioral scenarios).

## 3.2.0 — 2026-12-25

### Added

- Added a portable controlled behavioral qualification runner covering all 70 defined PE, ES, and INT scenarios.
- Added isolated synthetic repositories and per-scenario execution evidence for the 70-scenario campaign.
- Added a release qualification report distinguishing controlled role simulation from independent agent-host testing.
- Added reproducible qualification output in JSON, CSV, and Markdown formats.

### Changed

- Updated both skill packages and package-level consistency validation to v3.2.0.
- Kept Plan Manifest Schema 1.1.0 and Inter-Skill Handoff Contract 2.1.0 unchanged because no structural contract change was required.
- Updated the README and validation suite to record the controlled qualification method and its limits.

### Qualification

- Controlled role-simulation and tool-verification campaign: 70/70 PASS (43 planner, 24 executor, 3 integration scenarios).
- Automated unit tests: 63/63 PASS.
- Plan manifest validator, handoff validator, and bundle validator: PASS.
- This is not an independent multi-model agent run inside VS Code/Antigravity and does not certify live production APIs, databases, deployments, or real data operations.

---

## 3.1.0 — 2026-12-25

### Added

- Enforced JSON Schema Draft 2020-12 validation for plan manifests, with a declared `jsonschema>=4.18,<5` dependency.
- Added a structured `planning_readiness_gates` registry and made PG0–PG8 mandatory PASS gates for baseline qualification.
- Added a structured `evidence_registry` with ID uniqueness, traceability, current/result checks, relative-path restrictions, symlink-escape checks, and file existence validation.
- Required task completion evidence IDs to resolve to current passing evidence linked to the task and each acceptance criterion; required evidence for requirements marked VERIFIED. Every CURRENT local artifact is checked for existence even when its result is FAIL or INCONCLUSIVE.
- Added structured risk records and a shared calibrated risk matrix with weighted scoring, explicit hard-escalation triggers, and justified upward-only manual overrides.
- Added `handoff-contract.schema.json` and `validate_handoff.py` for exact plan/task alignment, G0–G8 completeness, evidence integrity, dependency claims, direct proof of actual parallel execution, independent-review evidence, and risk-control verification.
- Added `migrate_manifest.py` to migrate 1.0.0 manifests without automatically passing planning gates.
- Added tests for the defects identified in the v3.0.0 assessment, including schema bypasses, unresolved draft requirements under baseline mode, missing evidence artifacts, risk score manipulation, and invalid handoffs.
- Added migration documentation, a release qualification report, and `.gitignore` rules excluding Python bytecode and local tool caches.

### Changed

- Updated both skills to v3.1.0, Plan Manifest Schema to 1.1.0, and Inter-Skill Handoff Contract to 2.1.0.
- Unified risk factor names, weights, scoring bands, and escalation rules across both skills.
- Made `README.md` the mandatory plan index and `execution-plan.md` an optional executive summary.
- Clarified that P0 is optional and only represents a genuine foundation phase.
- Updated bundle consistency checks to enforce versions, contract parity, schema validity, and required validators.

### Fixed

- `--require-baseline` now blocks `UNRESOLVED` and `DEFERRED_APPROVAL_REQUIRED` requirements even when plan status is DRAFT.
- Empty titles, malformed plan versions, missing phase entry/exit criteria, and missing required task dependency fields are rejected by the schema validator.
- A task cannot be accepted as DONE based only on a non-empty but nonexistent evidence reference. A VERIFIED requirement now needs current passing evidence for every linked acceptance criterion. Evidence paths reject absolute paths, Windows drive paths, traversal, and symlink escapes.
- An upward manual risk override requires a written rationale; a lower-than-calculated level is always rejected.
- HIGH/CRITICAL handoffs enforce recovery ownership and evidence, independent review with evidence references, and mandatory G6=PASS; CRITICAL additionally requires scoped authorization with a verifiable approval artifact, controlled window, stop criteria, and post-action verification.
- Legacy risk objects are retained verbatim during migration, but relabeled UNASSESSED/UNKNOWN until formally reassessed.
- Handoff records can no longer silently drift from plan identity, scope, requirement links, acceptance links, phase, or wave.

### Compatibility

- Retained the v1.0.0 plan schema for inspection and migration source validation.
- Legacy v1.0.0 manifests are not baseline-qualified until migrated and all PG0–PG8 gates are reassessed.
- Handoff v2.0.0 must be regenerated as v2.1.0; it is not silently upgraded.

### Qualification note

- Automated tests and validator checks are recorded in `RELEASE-QUALIFICATION-REPORT.md`.
- The 53 pre-existing behavioral scenarios and the added v3.1 qualification scenarios are not claimed as passed unless a run record and evidence are present. Automated validator success does not establish semantic planning quality or live execution safety.

## 3.0.0 — 2026-12-18

### Changed

- Renamed the primary skill from `execute-plan-lifecycle` to `execution-plan-engineering` to reflect its actual responsibility: requirements analysis and execution-plan engineering.
- Reframed the primary workflow around source inventory, atomic requirement capture, current-state analysis, gap analysis, task decomposition, dependency DAGs, scheduling waves, and end-to-end traceability.
- Separated logical dependencies, schedule eligibility, and actual execution safety.
- Introduced stable IDs for sources, requirements, acceptance criteria, waves, decisions, risks, and change requests.
- Added plan manifest contract and machine-readable planning artifacts.
- Introduced Planning Readiness Gates `PG0–PG8`, explicitly distinct from execution-safety gates `G0–G8`.
- Updated `execution-safety` handoff target and added untrusted-content and production-operation safeguards.
- Unified the handoff contract at schema version `2.0.0` using JSON.

### Added

- `templates/execution-plan.md`
- `templates/plan-manifest.template.json`
- `templates/execution-plan.schema.json`
- `templates/handoff-contract.json`
- `validation/validate_plan.py`
- `validation/test_validate_plan.py`
- `validation/fixtures/valid-minimal-plan.json`
- Expanded behavioral validation suite.

### Removed

- The stale YAML handoff contract, replaced by a canonical JSON contract.
- References to missing source files from the previous README.

### Compatibility

- Existing project plan files are not required to be moved. The new skill instructs agents to preserve an existing approved plan path and avoid creating parallel sources of truth.
- Existing task IDs and historical ARD records should be preserved during migration.
