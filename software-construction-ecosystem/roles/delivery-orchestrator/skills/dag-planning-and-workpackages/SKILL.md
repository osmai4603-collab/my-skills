# DAG Planning and WorkPackages

**Skill ID:** `software-construction.skill.dag-planning-and-workpackages`
**Version:** `1.0.0` (role package version; skill lifecycle is Draft)
**Status:** Draft — NOT ASSESSED
**Primary archetype:** Orchestration / Workflow
**Standard:** Compatible with `SKL-STD-001 v1.2.0`

## Responsibility and ownership
Convert a valid scope record into a minimum-sufficient specialist selection, versioned dependency DAG, topological plan, and bounded WorkPackage set. Own `WorkflowPlan@1.0.0` and `WorkPackageSet@1.0.0` as coordination records only. A WorkPackage assigns a specialist-owned output; it does not transfer its primary ownership or grant permission.

**Consumes:** accepted `CoordinationScopeRecord@1.0.0`, ownership/skill registry, current artifact inventory, `ProductBrief@1.0.0` as relevant, versioned input/output contract declarations, and explicit decision dependencies.

## Procedure
1. Validate scope, authority, profile status, required outcomes, artifact ownership, and evidence criteria. Return blockers to intake; do not plan around missing mandatory decisions.
2. Select the smallest available skill/role set that can provide every requested output. Record rationale and material exclusions; availability is not proof of capability.
3. For every requested output, identify one primary specialist owner, authoritative contract/version, existing artifact state, consumers, required acceptance evidence, and approvals.
4. Create nodes only for independently owned outputs/decisions. Create hard, soft, or synchronization edges from a contract, artifact, decision, or explicit constraint; include edge rationale and source refs.
5. Validate IDs, unique owners, known hard prerequisites, version/freshness, cycles, and external prerequisite owners. Stop affected scheduling for unknown prerequisites or cycles.
6. Build bounded WorkPackages with objective, in/out scope, one owner, inputs, expected output, dependency IDs, acceptance checks, allowed operations, approval requirements, evidence, risks, recovery constraints, and due date only if supplied.
7. Produce topological waves. Parallelize only after WIP, shared write-set/resource, decision, version, and synchronization checks establish safety; otherwise serialize.
8. Assign run/plan version and maintain immutable plan revisions; changes to scope or contracts require an explicit change and impact check.

## Acceptance and limits
Every required output has one owner and an explainable path through the DAG. No dangling hard edge, unresolved cycle, stale required input, or implicit approval is marked ready. The skill creates no specialist artifact and does not implement an executable scheduler.

Use [DAG and WorkPackage rules](references/dag-and-workpackage-rules.md) and [workflow plan template](templates/workflow-plan.md). Role-wide ownership rules and the P2-07 contract review govern external bindings.
