# DAG and WorkPackage Rules

## Graph semantics
- Node: independently owned WorkPackage or externally satisfied prerequisite.
- Edge: prerequisite relation labeled `hard`, `soft`, or `synchronization`, with rationale and artifact/decision/user-constraint reference.
- `hard`: downstream work cannot start until the prerequisite is accepted at its required status.
- `soft`: bounded preparatory work may proceed; a synchronization point prevents reliance before readiness.
- `synchronization`: parallel branches must reconcile the named interface/decision before proceeding.
- Unknown hard dependencies, unresolved contract versions, and cycles block affected nodes. Never silently drop or reverse an edge.

## Owner and readiness invariants
Every artifact/decision node has one primary owner. A WorkPackage needs an objective, bounded scope, required inputs, expected output, owner, dependency IDs, acceptance checks, evidence, permissions/approvals, and recovery constraints. Readiness checks mandatory inputs for presence, compatibility, freshness, owner, and required lifecycle/verification/approval status. Draft inputs do not satisfy an approved/verified prerequisite unless explicitly permitted.

## Scheduling
Use topological order. Ready nodes are grouped only when no shared mutable resource, write-set, decision, or incompatible version conflicts. WIP limits constrain active/started assignments; when a limit is reached queue or block work rather than inflating capacity. Missing locking/isolation evidence means sequential execution.

## Sources
Current Orchestrator `references/orchestration-model.md`, `references/execution-workflow.md`, and rules ORCH-01–07/11–13; role 1 analysis; `ROLE-PACKAGE-STANDARD-v1.0.0.md`; P2-07 review for provisional shared contract/consumer mappings.
