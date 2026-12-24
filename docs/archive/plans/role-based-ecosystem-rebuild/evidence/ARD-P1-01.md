# Acceptance Record — P1-01

- **Criterion:** AC-001
- **Result:** PASS
- **Verified:** 2026-12-22
- **Scope:** `role-manifest.schema.json` and its positive example.

The Draft 2020-12 schema check passed, the positive example validated, and the schema rejected a negative in-memory case with `audit_routing.can_issue_verdict=true` at the `const` constraint. The schema constrains archetypes to SKL-STD-001 v1.2.0 values and uses lifecycle states consistent with the role package standard.

**Verification:** `Draft202012Validator.check_schema`, positive-instance validation, and negative-instance validation against the two P1-01 deliverables; all passed. Formal schema approval is recorded under `DEC-004` in `docs/plans/role-based-ecosystem-rebuild/decisions.md` (`APPROVED`, 2026-12-22).

**Environment:** Python 3.12.3, repository HEAD `c2a081c` with the uncommitted P1 changes present. The negative case was generated in memory; no third fixture file was added outside the task's owned paths.
