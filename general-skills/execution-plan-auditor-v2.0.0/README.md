# execution-plan-auditor v2.0.0

**Status:** `DRAFT — IMPLEMENTED, NOT BEHAVIORALLY QUALIFIED`  
**Primary archetype:** Audit / Evaluation  
**Secondary archetype:** Diagnostic / Troubleshooting  
**Target planner:** `execution-plan-engineering@3.2.0`

## Purpose

Independent, read-only, evidence-based audit of an execution plan before baseline acceptance or handoff. It reviews requirement integrity, semantic preservation, ambiguity, project-driven technical fit, task readiness, dependency graphs, parallelism, acceptance design, evidence, risk, schedule and handoff consistency.

The skill does not build or repair plans, execute tasks, replace `execution-safety`, or authorize execution.

## Major v2.0.0 changes

- Mandatory criteria are derived from the package policy, not trusted from report-supplied booleans.
- Profile-specific mandatory coverage for all four profiles.
- Substantive applicability rationale for every criterion and strict N/A handling.
- Bidirectional evidence-to-criterion and evidence-to-gate linking.
- Gate-to-criterion mapping for PG0–PG8; PG8 requires explicit decision authority and reference.
- Explicit blocking classification; CRITICAL/HIGH cannot be declared nonblocking.
- Local evidence-root, path traversal, symlink containment and SHA-256 validation.
- Prior-audit hash and affected-scope record for change-impact reviews.
- 56-scenario behavioral registry, result-validation runner and read-only tree snapshot utility.
- Adversarial tests for false-positive readiness and weak evidence links.

## Package structure

- `SKILL.md` — entrypoint, audit procedure, role boundaries and verdict rules.
- `references/` — 75 criteria, gate mapping, ambiguity taxonomy, evidence model and compatibility notes.
- `profiles/` — human registry and authoritative machine-readable profile policy.
- `contracts/` — report JSON Schema 2.0.0.
- `validation/` — schema and semantic report validator.
- `tests/` — unit and package-integrity tests.
- `evaluation/` — 56-scenario matrix, result runner, fixtures and read-only snapshot utility.
- `docs/` — architecture, scope, implementation status, acceptance and release governance.

## Invocation

Provide the plan root (or manifest) and select one profile. The default is `FULL_PLAN_AUDIT`. Outputs must be stored outside the plan source tree.

## Validation

```bash
python -m pip install -r requirements.txt
python validation/validate_audit_report.py PATH_TO_AUDIT_OUTPUT/audit-report.json --evidence-root PATH_TO_EVIDENCE_ROOT
python -m unittest discover -s tests -p "test_*.py" -v
```

## Compatibility

Pinned target: planner `3.2.0`, Plan Manifest Schema `1.1.0`, Inter-Skill Handoff Contract `2.1.0`, Risk Assessment Matrix `1.0.0`. Compatibility must be re-evaluated when any upstream package or contract changes.

## Qualification limitation

Passing package and report-validator tests proves package behavior only. The 56 behavioral scenarios require actual agent runs against controlled plan fixtures and independent review. No autonomous editor-host qualification is claimed by this release.
