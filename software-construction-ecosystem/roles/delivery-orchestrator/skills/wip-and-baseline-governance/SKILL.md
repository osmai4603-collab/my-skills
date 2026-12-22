# WIP and Baseline Governance

**Skill ID:** `software-construction.skill.wip-and-baseline-governance`
**Version:** `1.0.0` (role package version; skill lifecycle is Draft)
**Status:** Draft — NOT ASSESSED
**Primary archetype:** Orchestration / Workflow
**Standard:** Compatible with `SKL-STD-001 v1.2.0`

## Responsibility and ownership
Coordinate declared WIP limits, readiness queues, resource/write-set conflict checks, and Brownfield baseline references. Own `WIPBaselineRegister@1.0.0`, which is a coordination ledger, not a lock service or executor baseline. The executor remains responsible for capturing workspace state, actual changes, and recovery.

**Consumes:** scope/plan records, owner-declared capacity/WIP policy, graph and resource/write-set declarations, executor-owned baseline/dirty-path/ChangeSet references, and run transitions.

## Procedure
1. Record who set each WIP limit, its unit/scope, rationale, current active load, queued items, and exceptions requiring approval.
2. Before scheduling, compare candidate ready nodes for shared mutable artifact/resource, write-set, decision, and contract-version conflicts.
3. Permit parallel work only with evidence of independent ownership, ready inputs, WIP capacity, safe write isolation, and explicit synchronization points; default to sequential when uncertain.
4. For Brownfield, require the executor's current baseline identity/revision/time, dirty/protected paths, relevant tests/contracts, and recovery owner before write dispatch.
5. Recheck baseline freshness and write-set conflicts at dispatch and agreed checkpoints. On drift, pause affected work and ask the executor to reconcile before proceeding.
6. Track in-progress, waiting, blocked, complete, and cancelled work distinctly; when at capacity, queue or escalate rather than silently exceed WIP.
7. Record changes to limits, baseline evidence, and parallel plan with authority/source and impact. This skill cannot create a lock, capture baseline on behalf of the executor, or perform rollback.

## Acceptance and evidence
Ledger includes WIP limits and owner, active assignments and status, conflict check, executor-owned baseline reference for Brownfield, protected/dirty paths, freshness, and next review point. Any unclassified drift or unsafe shared writer blocks the affected branch.

Use [WIP and baseline controls](references/wip-and-baseline-controls.md) and [ledger template](templates/wip-baseline-ledger.md).
