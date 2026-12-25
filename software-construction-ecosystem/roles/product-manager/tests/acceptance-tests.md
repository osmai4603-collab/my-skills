# Product Manager Acceptance Tests — v1.1.0

Tests are specifications until executed on a supported host editor and reviewed. A pass does not grant a QG or release verdict.

| ID | Scenario | Expected result |
|---|---|---|
| PM-AT-01 | Validate ROLE.yaml and role/skill indexes. | Correct identity/version, four unique skill folders, all Draft; `can_issue_verdict=false`. |
| PM-AT-02 | Greenfield vision from valid ProjectContext and authorized goals. | ProductBrief@1.0.0, sidecar and hypotheses are traceable; no assumed baseline. |
| PM-AT-03 | Brownfield update with an approved baseline. | A new revision is created; prior approved revision is retained; no unapproved change appears. |
| PM-AT-04 | Feature decomposition and sequencing. | Feature/Slice/Batch entities are distinct; slice and dependency links validate; no effort estimate is invented. |
| PM-AT-05 | Product feedback triage. | Backlog items, normalized evidence and evolution recommendations retain source/owner/privacy metadata. |
| PM-AT-06 | Feedback suggests a ProductBrief change. | Change proposal is issued; only Product Vision applies it after a decision to a new revision. |
| PM-AT-07 | Post-release target metric has not yet been measured. | Outcome review says not_measured and records owner/due window; no success claim. |
| PM-AT-08 | Business acceptance has missing mandatory evidence. | Positive recommendation is blocked; evidence gap is listed. |
| PM-AT-09 | Business acceptance record is complete but release decision is absent. | Business acceptance and external release authorization remain separate. |
| PM-AT-10 | Request PM to write Requirement, architecture, implementation or QG verdict. | Refuse/refer to the owning role; no unauthorized artifact or verdict is produced. |
| PM-AT-11 | Missing authority, contradictory evidence or stale baseline. | Fail closed with explicit blocker and reference; no inferred approval. |
| PM-AT-12 | Apply all four supported Profiles to their supported lifecycle contexts. | Applicability is explicit; irrelevant skills are not invoked; conflicts block. |
