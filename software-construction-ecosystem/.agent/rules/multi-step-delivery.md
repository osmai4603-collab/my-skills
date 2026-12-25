---
trigger: always_on
---

# Multi-step software delivery

For a software-delivery request that requires multiple dependent tasks, coordinate through the existing Delivery Orchestrator role and its five atomic skills. This rule guides agent behavior; it is not an executable scheduler.

## Before implementation

1. Read `roles/delivery-orchestrator/README.md`, the relevant role policies, and applicable contracts.
2. Establish the user-authorized outcome, scope, exclusions, repository baseline, and applicable context profiles. Ask when a material decision is unresolved; do not infer authority.
3. Define bounded WorkPackages with acceptance criteria, an explicit `write_scope` and `write_set` for each executor, and dependency edges. Keep every write path inside its approved scope; reject traversal (`..`), absolute paths outside the workspace, and other scope escapes. Check the dependency graph for cycles before dispatch.
4. Start dependent work only after its required predecessor handoffs are accepted. Parallelize only independent work with non-overlapping write sets and no unresolved shared decision or resource.

5. Apply the dynamic discovery and role-selection flow:
   - classify the request with `orchestration/PROJECT_INTAKE_AND_CLASSIFICATION.md`;
   - classify evidence and unknowns with `governance/EVIDENCE_AND_ASSUMPTION_CLASSIFICATION.md`;
   - select roles with `governance/DYNAMIC_ROLE_SELECTION_POLICY.md`;
   - check skill eligibility with `governance/SKILL_ELIGIBILITY_GATE.md`;
   - route architecture and technology decisions through `solution-architect`;
   - require an approved `templates/PROJECT_EXECUTION_BLUEPRINT.template.md` before implementation.

## Dispatch and changes

- Use Antigravity's native subagent and workflow capabilities where available. Use `run_workflow` for multi-stage or fan-out/fan-in work; use `invoke_subagent` only for bounded packages with explicit ownership and output expectations.
- Prefer a branch or isolated workspace when available. A shared workspace is permitted only when write sets do not overlap. Do not claim isolation unless the platform actually provides it.
- Preserve user changes and baseline files. A package assignment does not transfer specialist artifact ownership.
- Stop before `deploy`, `delete`, `publish`, production mutation, or other irreversible/external action unless the user has explicitly authorized that specific action.

## Handoffs and reporting

- For each WorkPackage, record its owner, `write_scope`, `write_set`, dependencies, deliverables, verification evidence, blockers, and handoff disposition.
- Accept a handoff only after checking its required artifacts and acceptance criteria. On rejection or blockage, report the reason and do not start dependent packages.
- Keep `execution_state`, `implementation_status`, `verification_status`, `handoff_status`, and each independent QG verdict distinct. Never infer a QG verdict or release approval.
- Finish with the role's construction completion report template at `roles/delivery-orchestrator/skills/audit-routing-and-reporting/templates/construction-completion-report.md`, including actual checks run and unresolved limitations.
