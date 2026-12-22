# Acceptance Record — P4-02

- **Criterion:** AC-016
- **Result:** PASS
- **Verified:** 2026-12-22

The Brownfield/Evolution fixture provides executable negative and positive checks:

- Rejects a planned modification without a workspace baseline and confirms the target and workspace snapshot remain unchanged.
- Captures a SHA-256-referenced workspace baseline and verifies rollback restores the entire workspace snapshot, bytes, and file modes exactly.
- Checks a measurable backward-compatibility contract: the existing `lookup(record_id)` invocation and result remain unchanged after an additive, opt-in feature change.
- Validates the fixture's ChangeSet v1.1 and ValidationResult examples against Draft 2020-12 schemas and rejects an empty baseline reference.

**Verification:** `software-construction-ecosystem/.venv/bin/python -B -m unittest discover -s software-construction-ecosystem/tests/vertical-slices/brownfield-fixtures -p 'test_*.py' -v` — 4 tests passed.

This is an isolated local simulation, not a production or external-project migration. The harness intentionally excludes create/delete/move actions, concurrent writers, and crash-recovery claims.
