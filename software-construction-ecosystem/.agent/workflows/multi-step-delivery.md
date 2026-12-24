# Multi-step software delivery

Use this workflow for an authorized request that spans multiple dependent work packages. It coordinates Antigravity agents; it does not implement a scheduler or guarantee isolation.

1. **Frame:** Read `.agent/rules/multi-step-delivery.md` and `roles/delivery-orchestrator/README.md`. Confirm outcome, authority, scope, exclusions, baseline, and applicable contracts/profiles.
   Apply `orchestration/PROJECT_INTAKE_AND_CLASSIFICATION.md` and `governance/EVIDENCE_AND_ASSUMPTION_CLASSIFICATION.md`.
2. **Plan:** Create bounded WorkPackages, acceptance criteria, an explicit `write_scope` and `write_set` per package, and a dependency DAG. Confirm each write set is contained by its scope, reject path traversal/scope escapes, check for cycles, and identify shared decisions/resources before any dispatch.
   Apply dynamic role selection and the skill eligibility gate. Produce `PROJECT_EXECUTION_BLUEPRINT.md` and request human approval where required.
3. **Sequence:** Dispatch only dependency-ready packages. Use native `run_workflow` for staged/fan-out work and `invoke_subagent` for bounded packages where available. Parallel work requires non-overlapping write sets; select branch/workspace isolation when the platform supports it.
4. **Review handoffs:** Check each package's outputs and verification evidence against its acceptance criteria. Accept, reject, or block each handoff explicitly; do not start dependents until acceptance.
5. **Verify:** Run the smallest relevant project checks, then broader checks when needed. Record commands and results; distinguish implementation from verification and independent QG decisions.
6. **Report:** Complete `roles/delivery-orchestrator/skills/audit-routing-and-reporting/templates/construction-completion-report.md` with status, evidence, blockers, and any remaining authorization-required actions. Do not deploy, delete, or publish without explicit action-specific authorization.
