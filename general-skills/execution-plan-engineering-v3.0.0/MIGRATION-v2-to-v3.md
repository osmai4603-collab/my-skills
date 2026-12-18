# Migration Guide: v2.0.0 → v3.0.0

## 1. Skill rename

Replace the primary skill identifier:

- Old: `execute-plan-lifecycle`
- New: `execution-plan-engineering`

Update references in agent configuration, skill registries, orchestration rules, and project instructions.
`execution-safety` remains a separate supporting skill.

## 2. Responsibility change

The primary skill now focuses on requirements analysis and plan engineering, not only plan lifecycle administration. It
must establish source and requirement inventories before task decomposition. Do not interpret the rename as a request to
move implementation execution into the planning skill.

## 3. Plan artifacts

For new formal plans, create both:

- `execution-plan.md` — reviewed human-readable plan.
- `execution-plan.json` — structured manifest for deterministic reference checks.

For existing plans, preserve the current approved path and history. Add the structured manifest without creating a
competing plan file. Map existing sections and IDs where possible; do not rewrite or renumber historical records just
for naming consistency.

## 4. Requirement traceability

Assign stable `REQ-###` identifiers. Link each in-scope requirement to one or more task IDs and acceptance criterion
IDs. Keep source IDs and source locators. Record exclusions, duplicates, and deferrals explicitly with reasons and
approval references.

## 5. Scheduling and parallelism

Do not equate "no dependency edge" with "safe to execute in parallel". Reassess each old parallel group across
file/path, module, contract, data, configuration, shared-resource, and integration conflicts. Mark unresolved cases
`UNASSESSED` or `PARALLEL_CONDITIONAL` until mitigations are explicit. Actual concurrency remains subject to
`execution-safety` preflight.

## 6. Handoff contract

The handoff contract changed from `1.0` to `2.0.0`, uses a canonical JSON template, and includes plan, requirement,
acceptance, wave, and parallelism references. Update both skills together. Do not mix v2 and v3 skill files with
different contract semantics.

## 7. Validation

Run:

```bash
python3 validation/validate_plan.py <path-to-execution-plan.json> --require-baseline
python3 -m unittest discover -s validation -p 'test_*.py' -v
```

The validator is a consistency check, not proof that the requirement set is semantically complete or that parallel
execution is operationally safe.
