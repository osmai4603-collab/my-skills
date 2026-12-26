# Changelog

## 2.0.0 — 2026-12-27

- Closed the false-PASS vulnerability by deriving mandatory criteria from authoritative profile policy and catalog metadata.
- Added profile-specific mandatory sets for all four audit profiles.
- Added substantive N/A rationale and strict applicability/state consistency.
- Added explicit `blocking` and `blocking_rationale`; CRITICAL/HIGH findings cannot be nonblocking.
- Strengthened evidence graph validation: criterion links, gate links, current/pass state, local path containment and SHA-256 verification.
- Added PG0–PG8 criterion mapping and PG8 decision authority/reference requirements.
- Made baseline readiness fail-closed across coverage, evidence, gate state, compatibility, unassessed scope, independent audit identity and blocking findings. Read-only preservation now requires linked local SOURCE_TREE_SNAPSHOT and READ_ONLY_VERIFICATION artifacts; the report validator rechecks the live source tree.
- Added change-impact prior-audit identity/hash and affected-scope contract.
- Added 56 machine-readable scenario briefs, a scenario result runner and read-only tree snapshot utility.
- Added adversarial tests for the v1.0 false-pass behavior, evidence/gate mismatches, path traversal, hash mismatch and readiness overclaims.
- Report contract major version advanced to 2.0.0; v1.0.0 reports are not automatically accepted as v2.0.0 reports.
- Behavioral agent qualification remains pending; no autonomous editor-host qualification is claimed.

## 1.0.0 — 2026-12-26

- Initial independent audit skill for plans produced by `execution-plan-engineering@3.2.0`.
- Defined read-only scope, ownership boundaries, evidence model, verdicts and four audit profiles.
- Added 75 criterion identifiers, audit report JSON Schema, sample report and structural validator.
- Added a 56-scenario behavioral acceptance plan (planned, not executed).
