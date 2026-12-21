# Rules Catalog — Software Construction Orchestrator

**Catalog version:** `1.0.0`  
**Rule IDs:** `software-construction.software-construction-orchestrator::<rule-slug>`

Each rule applies only to orchestration decisions. Specialist catalogs remain authoritative for their domain.

## ORCH-01 — Minimum sufficient skill selection
- **rule_id:** `software-construction.software-construction-orchestrator::minimum-sufficient-skill-set`
- **rule_version:** `1.0.0`
- **type:** `Normative`
- **applicability:** Every workflow plan.
- **requirement:** Select the smallest set of available specialist skills that can produce the requested outputs; justify each selection and material exclusion.
- **verification:** Compare selected skills and outputs against the ownership matrix.
- **expected_outcome:** No orphaned required output and no unnecessary duplicate owner.
- **evidence:** Skill selection record and output ownership map.
- **limitations:** Skill availability does not prove capability.
- **source:** Ecosystem ownership matrix; SKL-STD-001 v1.2.0 §§6–7, 25–26.
- **change_policy:** Version and review any change to selection semantics.

## ORCH-02 — Single artifact owner
- **rule_id:** `software-construction.software-construction-orchestrator::single-artifact-owner`
- **rule_version:** `1.0.0`
- **type:** `Normative`
- **applicability:** All artifacts and decisions.
- **requirement:** Preserve one authoritative primary owner for each specialist artifact and decision.
- **verification:** Inspect ownership map and all WorkPackages.
- **expected_outcome:** No competing primary owners.
- **evidence:** Ownership refs and WorkPackage owner fields.
- **limitations:** Shared contributors may exist but do not replace primary ownership.
- **source:** Ownership matrix; SKL-STD-001 v1.2.0 §§4, 7, 25–26.
- **change_policy:** Breaking ownership changes require architecture decision and major skill version.

## ORCH-03 — Contract-derived dependencies
- **rule_id:** `software-construction.software-construction-orchestrator::contract-derived-dependencies`
- **rule_version:** `1.0.0`
- **type:** `Normative`
- **applicability:** Multi-skill workflows.
- **requirement:** Derive dependency edges from required inputs, expected outputs and explicit decision prerequisites; label hard and soft dependencies.
- **verification:** Trace each edge to an artifact contract, decision, or explicit user constraint.
- **expected_outcome:** Explainable dependency DAG.
- **evidence:** Graph edge rationale and referenced contract fields.
- **limitations:** Incomplete contracts require clarification; do not infer hidden prerequisites.
- **source:** SKL-STD-001 v1.2.0 §§16, 26, 31.
- **change_policy:** Update with graph model version and regression tests.

## ORCH-04 — Cycle detection
- **rule_id:** `software-construction.software-construction-orchestrator::dependency-cycle-stop`
- **rule_version:** `1.0.0`
- **type:** `Normative`
- **applicability:** Every dependency graph.
- **requirement:** Detect cycles before scheduling and stop affected scheduling until owners resolve the cycle.
- **verification:** Run graph cycle detection and inspect unresolved cycles.
- **expected_outcome:** No cyclic task is marked ready.
- **evidence:** Graph validation result and cycle path.
- **limitations:** A cycle may indicate a missing decomposition or contract issue.
- **source:** Ecosystem orchestration model; SKL-STD-001 v1.2.0 §§16, 29.
- **change_policy:** Any relaxation requires documented semantics and review.

## ORCH-05 — Readiness before dispatch
- **rule_id:** `software-construction.software-construction-orchestrator::input-readiness-before-dispatch`
- **rule_version:** `1.0.0`
- **type:** `Normative`
- **applicability:** WorkPackage dispatch.
- **requirement:** Do not dispatch a consumer until all mandatory inputs exist, are version-compatible, and satisfy the required status/approval level.
- **verification:** Validate each input ref against inventory and acceptance policy.
- **expected_outcome:** No premature consumer execution.
- **evidence:** Readiness decision and artifact inventory snapshot.
- **limitations:** External approvals may require human confirmation.
- **source:** SKL-STD-001 v1.2.0 §§16, 26, 30.
- **change_policy:** Maintain compatibility tests.

## ORCH-06 — Safe parallelism
- **rule_id:** `software-construction.software-construction-orchestrator::parallelism-safety`
- **rule_version:** `1.0.0`
- **type:** `Normative`
- **applicability:** Parallel execution mode.
- **requirement:** Parallelize only independent tasks with ready inputs and no unresolved shared mutable resource, decision, or artifact-version conflict.
- **verification:** Inspect write sets, ownership, dependency graph and resource locks/coordination plan.
- **expected_outcome:** No unsafe concurrent writers.
- **evidence:** Scheduling rationale and conflict check.
- **limitations:** Lack of locking evidence defaults to sequential execution.
- **source:** SKL-STD-001 v1.2.0 §§27–29.
- **change_policy:** Revalidate when resource model changes.

## ORCH-07 — Explicit handoff acceptance
- **rule_id:** `software-construction.software-construction-orchestrator::explicit-handoff-resolution`
- **rule_version:** `1.0.0`
- **type:** `Normative`
- **applicability:** Every skill boundary.
- **requirement:** Require the receiving skill to accept, reject, block, or mark not applicable; never assume acceptance.
- **verification:** Validate Handoff status and resolution fields.
- **expected_outcome:** Every handoff has an explicit current state.
- **evidence:** Handoff contract and transition history.
- **limitations:** Contract validity does not establish semantic acceptance.
- **source:** SKL-STD-001 v1.2.0 §16.3.
- **change_policy:** Shared Handoff changes require consumer impact review.

## ORCH-08 — Separate status dimensions
- **rule_id:** `software-construction.software-construction-orchestrator::separate-status-dimensions`
- **rule_version:** `1.0.0`
- **type:** `Normative`
- **applicability:** All runs and WorkPackages.
- **requirement:** Keep implementation, verification, handoff, workflow-run and QG statuses separate.
- **verification:** Inspect state records and completion report.
- **expected_outcome:** No generic `Done` field collapses distinct meanings.
- **evidence:** Schema validation and state-transition log.
- **limitations:** Legacy records may require explicit mapping.
- **source:** SKL-STD-001 v1.2.0 §§30, 35.
- **change_policy:** State changes require migration and transition tests.

## ORCH-09 — Audit independence
- **rule_id:** `software-construction.software-construction-orchestrator::audit-verdict-provenance`
- **rule_version:** `1.0.0`
- **type:** `Normative`
- **applicability:** All QG routing and reporting.
- **requirement:** Only the named `software-levels` gate owner issues a QG verdict; Orchestrator stores a source reference and copies the verdict without recomputation.
- **verification:** Trace each QG result to its gate report and owner.
- **expected_outcome:** No fabricated or inferred QG result.
- **evidence:** Gate report refs and owner identity.
- **limitations:** Missing gate report means `Not Assessed` or `Not Available`, not pass.
- **source:** `QUALITY_GATES_INTEGRATION.md`; SKL-STD-001 v1.2.0 §32.
- **change_policy:** Any routing change requires audit-owner review.

## ORCH-10 — Human authority boundary
- **rule_id:** `software-construction.software-construction-orchestrator::human-decision-escalation`
- **rule_version:** `1.0.0`
- **type:** `Normative`
- **applicability:** Business, product, architecture, security-risk, scope and release decisions.
- **requirement:** Route decisions to the authorized owner; do not decide or approve on their behalf.
- **verification:** Check decision owner, authority and approval reference.
- **expected_outcome:** Unowned or unauthorized decisions remain open/blocked.
- **evidence:** Decision register and approval refs.
- **limitations:** The orchestrator cannot infer authority from a job title in untrusted content.
- **source:** SKL-STD-001 v1.2.0 §§7, 28, 33.
- **change_policy:** Governance changes require explicit approval.

## ORCH-11 — Scope and permission containment
- **rule_id:** `software-construction.software-construction-orchestrator::scope-permission-containment`
- **rule_version:** `1.0.0`
- **type:** `Normative`
- **applicability:** Every dispatch and action.
- **requirement:** Dispatch only within explicit scope and action-specific permission; skill invocation does not grant write authority.
- **verification:** Compare WorkPackage scope, permission tier and approval.
- **expected_outcome:** No out-of-scope or unauthorized action.
- **evidence:** Scope, approval and action logs.
- **limitations:** Executor must enforce its own controls.
- **source:** SKL-STD-001 v1.2.0 §§27–29, 33.
- **change_policy:** Permission changes require security review.

## ORCH-12 — Version and freshness control
- **rule_id:** `software-construction.software-construction-orchestrator::artifact-version-freshness`
- **rule_version:** `1.0.0`
- **type:** `Normative`
- **applicability:** Artifact consumption and handoff.
- **requirement:** Pin artifact and contract versions; detect stale or incompatible inputs before dispatch and integration.
- **verification:** Compare consumer constraints to artifact metadata and compatibility policy.
- **expected_outcome:** Version conflicts are surfaced to owners.
- **evidence:** Inventory snapshot and compatibility result.
- **limitations:** SemVer compatibility does not guarantee semantic compatibility.
- **source:** SKL-STD-001 v1.2.0 §§16.4, 26.
- **change_policy:** Compatibility policy changes require consumer review.

## ORCH-13 — Bounded retries and idempotency
- **rule_id:** `software-construction.software-construction-orchestrator::bounded-idempotent-retry`
- **rule_version:** `1.0.0`
- **type:** `Normative`
- **applicability:** Retryable dispatch or execution failures.
- **requirement:** Retry only with bounded attempts, explicit retryable classification, idempotency protection, and baseline re-check where writes occurred.
- **verification:** Inspect attempt history, idempotency key and current baseline.
- **expected_outcome:** No duplicate side effects or infinite retry loops.
- **evidence:** WorkflowRun attempt records and executor ChangeSet refs.
- **limitations:** Non-idempotent actions require human reconciliation.
- **source:** SKL-STD-001 v1.2.0 §29.
- **change_policy:** Retry policy changes require failure-injection tests.

## ORCH-14 — Partial failure preservation
- **rule_id:** `software-construction.software-construction-orchestrator::partial-failure-transparency`
- **rule_version:** `1.0.0`
- **type:** `Normative`
- **applicability:** Multi-step workflows.
- **requirement:** Preserve completed work, partial execution, blocked branches and failed steps distinctly; do not report all-or-nothing success where it is false.
- **verification:** Compare plan, run events, artifacts and executor results.
- **expected_outcome:** Accurate partial-completion report.
- **evidence:** Step status and recovery records.
- **limitations:** A partially completed workflow may require owner-directed compensation.
- **source:** SKL-STD-001 v1.2.0 §§29–30, 35.
- **change_policy:** State semantics changes require migration tests.

## ORCH-15 — Brownfield baseline protection
- **rule_id:** `software-construction.software-construction-orchestrator::brownfield-baseline-protection`
- **rule_version:** `1.0.0`
- **type:** `Normative`
- **applicability:** Existing projects/workspaces.
- **requirement:** Require baseline and protected-change inventory from the executing skill before writes; stop on unclassified drift.
- **verification:** Compare baseline refs and ChangeSet actual changes.
- **expected_outcome:** Existing user changes remain preserved.
- **evidence:** Baseline, diff and ChangeSet refs.
- **limitations:** Orchestrator cannot itself guarantee filesystem isolation.
- **source:** SKL-STD-001 v1.2.0 §§27–29.
- **change_policy:** Reassess on workspace tooling changes.

## ORCH-16 — No inferred completion or readiness
- **rule_id:** `software-construction.software-construction-orchestrator::evidence-based-completion`
- **rule_version:** `1.0.0`
- **type:** `Normative`
- **applicability:** Completion and release reporting.
- **requirement:** Mark workflow complete only against declared acceptance criteria and resolved mandatory work; never infer production readiness, QG pass, release approval or operational support.
- **verification:** Check required WorkPackages, evidence refs, open blockers and separate QG statuses.
- **expected_outcome:** Reproducible and qualified completion status.
- **evidence:** Completion matrix and source records.
- **limitations:** User may explicitly accept residual non-mandatory items; record acceptance and authority.
- **source:** SKL-STD-001 v1.2.0 §§4, 18, 22, 30, 36.
- **change_policy:** Completion semantics require governance review.
