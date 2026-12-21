# Software Construction Orchestrator

**Version:** `0.1.0` · **Status:** `Draft — Not Approved` · **Evaluation:** `NOT ASSESSED`

Coordinates multi-skill software construction workflows. It selects specialist skills, resolves artifact dependencies and Profiles, creates WorkPackages, manages Handoffs, tracks run state, routes independent quality gates, and produces traceable completion reports.

It does not implement specialist work or issue QG verdicts. This is a skill specification, not an executable workflow runtime.

## Package map

- `SKILL.md` — entry point and operating contract.
- `references/` — rules, workflow, graph/state model, ownership, profiles, references and recovery.
- `security/` — trust, permissions and approvals.
- `contracts/` — local machine-readable orchestration contracts and examples.
- `templates/` — plan and completion report templates.
- `tests/` — acceptance scenarios.
- `evaluations/` — independent evaluation plan.
- `tools/validate_orchestration_plan.py` — deterministic schema/DAG validator; no dispatch or execution.

Load `SKILL.md` first. Do not claim operational support until the evaluation plan has been executed and reviewed.

## Validate a plan

Requires Python and `jsonschema`:

```bash
python tools/validate_orchestration_plan.py contracts/examples/orchestration-plan.example.json
```

The helper validates the plan schema, checks dependency references and detects cycles. It does not schedule or dispatch skills.
