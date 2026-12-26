# Audit Procedure — v2.1.0

1. **Pin the audit baseline.** Capture plan ID/version, manifest schema, planner build/hash, manifest hash, scope, profile and audit context. Preserve the source tree with before/after snapshots when feasible.
2. **Resolve policy.** Load profile policy, canonical criteria catalog, gate map, evidence model, compatibility profile, ambiguity taxonomy, permission model and report schema. Stop on any package-integrity or catalog-policy drift.
3. **Inventory source material.** Enumerate sources, plan artifacts, decisions, assumptions, open questions, evidence, dependencies and inaccessible items. Record what was inspected, not merely what the plan says exists.
4. **Validate structures and versions.** Use only trusted planner v3.2.0 validators after validating package identity and permission. Distinguish syntax, schema, structural semantics and plan-quality review.
5. **Trace requirements.** Compare source wording and intent to atomic requirements, tasks and acceptance criteria. Check omissions, semantic weakening, scope loss, unapproved deferrals, inferred requirements and provenance.
6. **Test executability.** Review task boundaries, objectives, owners, deliverables, prerequisites, inputs, completion conditions and whether a competent executor must invent decisions.
7. **Review technical fit.** Infer suitable technologies from project evidence and constraints; never impose preferred technology. Check cross-cutting concerns and specialist-review ownership.
8. **Reconstruct DAG and waves.** Rebuild dependencies; detect invalid/cyclic edges and sequence violations. Inspect shared mutable artifacts, contracts, resources and integration ownership before judging parallel candidacy.
9. **Audit acceptance and evidence.** Verify every in-scope requirement maps to testable acceptance criteria and suitable proof. Inspect evidence bytes/content where possible, revision, hash, path, producer, environment, result and links.
10. **Assess planning gates.** Review PG0–PG8 separately. A PASS label is only a claim; independent evidence must support the gate and mapped criteria. PG8 additionally requires an explicit authority and decision reference.
11. **Review risks and feasibility.** Check risk causes, scoring, escalation triggers, mitigations, residual risk, effort ranges/confidence, resource capacity and schedule logic.
12. **Review change/handoff.** For change impact, diff against the pinned prior audit and account for affected criteria. For handoff, check all contract IDs/versions and remaining safety preconditions.
13. **Record findings.** Each finding includes affected criterion IDs, location, evidence, verification state, severity, blocking classification/rationale, impact, confidence, priority, recommendation, owner and closure evidence.
14. **Assign verdict.** Apply the profile-derived policy and hard blockers. Do not infer PASS from missing files or use averages to hide blockers.
15. **Validate outputs.** Generate MD/JSON/CSV/evidence index in an external output directory. Run the report validator and read-only comparison. A validator failure or source mutation blocks baseline readiness.
