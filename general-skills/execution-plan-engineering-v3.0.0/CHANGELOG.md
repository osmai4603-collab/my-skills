# Changelog

## 3.0.0 — 2026-12-18

### Changed

- Renamed the primary skill from `execute-plan-lifecycle` to `execution-plan-engineering` to reflect its actual
  responsibility: requirements analysis and execution-plan engineering.
- Reframed the primary workflow around source inventory, atomic requirement capture, current-state analysis, gap
  analysis, task decomposition, dependency DAGs, scheduling waves, and end-to-end traceability.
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

- Existing project plan files are not required to be moved. The new skill instructs agents to preserve an existing
  approved plan path and avoid creating parallel sources of truth.
- Existing task IDs and historical ARD records should be preserved during migration.
