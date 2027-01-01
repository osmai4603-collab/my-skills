# Unified Architecture & Remediation Specification v5.0.0

**Status:** Implemented as package design baseline; release qualification remains partial.  
**Normative package authority:** `shared/CONTRACT-REGISTRY-v5.0.0.json`

## 1. Architectural decision

v5.0.0 is one suite with two independently invoked skills, not one monolithic skill. Both share contract identity, version registry, risk matrix, evidence conventions, lifecycle semantics and qualification governance. Execution authority is never inherited from planning or handoff.

## 2. Responsibility boundaries

| Role/component | Owns | Must not do |
|---|---|---|
| Planning Engine (`execution-plan-engineering`) | Source analysis, requirements, gap analysis, WorkPackages, three contracts, dependencies, waves, change impact and baseline approval package | Execute project changes or claim runtime safety from a planning DAG |
| Execution Safety Engine (`execution-safety`) | Preflight, Git/workspace protection, authorization checks, path policy, file ownership, execution, recovery and Execution Record | Rewrite requirements/contracts, accept own output or close the plan |
| Independent Verifier | Tests/reviews and Verification Record based on current evidence | Substitute a planned test for an executed check; self-review high-risk work when independence is required |
| Acceptance Owner | Separate completion decision and authorized closure | Accept from executor assertion or execution status alone |
| Shared Contract/Evidence Kernel | Registry, schemas, identity pins, evidence conventions and cross-contract validation | Become a runtime or grant execution rights |

A single agent may perform multiple low-risk roles only if policy allows and conflicts are explicitly recorded. High/Critical risk and policy-mandated cases require independent verification and distinct acceptance authority.

## 3. Canonical three-contract model

1. **WorkPackage Contract — WHAT:** objective, outcome, requirements, inputs, outputs, scope, exclusions, dependencies, acceptance criteria and expected evidence shape.
2. **Execution Contract — HOW / CONSTRAINTS:** execution strategy, steps, role/capabilities, preconditions, allowed/prohibited action IDs, approval gates, write scope, protected resources, concurrency, retry, failure, rollback and handoff requirements.
3. **Verification Contract — PROOF:** criterion coverage, verification method, assertions, evidence sufficiency, independence requirement, and PASS/FAIL/INCONCLUSIVE decision conditions.

No contract absorbs another contract's responsibilities. Acceptance criteria cannot be loosened inside Execution Contract. Verification does not create missing requirements. An execution plan cannot turn an unapproved assumption into an approved requirement.

## 4. Records and decision separation

- `Execution Record`: factual account of what executor did, commands, changed artifacts, timestamps and failures.
- `Verification Record`: criterion-by-criterion verification results and resolved evidence references.
- `Completion Decision`: decision by the authorized Acceptance Owner, referencing a precise Verification Record digest and plan/WorkPackage revision.
- `Security Assurance Record`: supplemental security evidence binding the base Execution Record by ID and SHA-256 to action execution IDs, change set, outputs, approvals, workspace attestation and filesystem audit.

For compatibility, the v4.8 Verification Record 1.0.0 still carries an embedded `completion_decision` property. New v4.9 workflows should emit the standalone Completion Decision 1.0.0 for explicit decision provenance. The embedded property must not be used to let the verifier approve its own evidence when policy requires a separate acceptance owner. A later schema major/minor migration may remove the embedded field only after downstream consumers are migrated.

## 5. Contract registry and compatibility

`shared/CONTRACT-REGISTRY-v5.0.0.json` lists current schemas and historical adapters. Current contract schema versions remain those inherited from the v4.8 line until their own schema revisions are explicitly qualified. v4.6 native WorkPackage 1.2.0 / Execution 1.1.0 / Execution Record 1.2.0 and TCA Intake 1.2.0 are archived compatibility artifacts; they must not be confused with current v4.8 format Execution Record 1.0.0. There is no automatic coercion between these formats.

## 6. Lifecycle control

The controlled flow is:

`Request → Source Review → Requirements → Plan & Contracts → Plan Review → Baseline Approval → Handoff → Preflight → Execute → Record → Independent Verify → Acceptance Decision → Post-Execution Review → Close`.

Mandatory lifecycle invariants:

- A plan baseline cannot be approved with unresolved mandatory sources, requirements, gates, dependencies or critical decisions.
- A WorkPackage cannot become DONE only because execution status is COMPLETED/SUCCEEDED.
- A PASS Verification Record requires complete criterion coverage and sufficient, current, resolvable evidence.
- Closure requires every required WorkPackage to be DONE or explicitly CANCELLED with approved rationale, a valid acceptance decision for DONE items, and a completed post-execution review.
- Backward transitions require explicit rework authorization, Change ID and rationale. They do not erase prior records.
- `INCONCLUSIVE`, `NOT_RUN`, `BLOCKED`, missing evidence and stale evidence are not PASS.

## 7. Change impact and evidence freshness

Any approved change to requirements, scope, acceptance criteria, contract revision, source, implementation artifacts or environment must trigger impact analysis. Build and retain an impact graph across requirements → WorkPackages → contracts → action records → verification criteria → evidence → decisions. Only evidence with a proven dependency on an affected node is marked STALE; unrelated evidence remains CURRENT. Analysis is read-only by default. Applying stale status is an explicit, atomic action after change authorization. Historical records remain immutable; superseding records point to prior records.

## 8. Execution safety policy

- Inspect repository state and uncommitted/untracked changes before modification; preserve user work.
- No destructive Git or data operations by default.
- Use stable Action IDs; never authorize actions by matching free-form descriptions.
- Apply segment-aware path matching; `*` does not cross path separators, `**` must be a full segment; reject path traversal, absolute paths, ambiguous globs and symlink components.
- Enforce ALLOW_LIST / DENY_LIST / EXPLICIT_APPROVAL and permitted operation types. Protected Resources cannot be overridden by a signed expansion grant.
- Bind each performed action to a unique `action_execution_id`; each change to an action; each produced output to a declared output and exact change.
- For MOVE/RENAME inspect source and destination.
- Do not infer actual parallel safety from DAG analysis or planning wave classification. Confirm resource ownership and runtime conflict conditions before parallel execution.
- Retry side-effecting operations only after actual state inspection and proof of idempotency or duplicate-effect prevention.
- High assurance approvals and workspace attestations require trusted Ed25519 keys and external trust administration; the executor cannot self-issue its own approval or sandbox attestation.

## 9. Security assurance levels

- **BASIC:** base execution record, exact plan/WorkPackage linkage, action allow-list and change/output records. This is a record completeness level, not proof of containment.
- **CONTROLLED:** additionally validates path policy, protected resources, action/change/output correspondence, artifact hashes, and signed approvals when actions require approvals.
- **HIGH:** additionally requires independent signed workspace attestation, trusted external key store, OS-sourced filesystem write audit, exact APPLIED-event parity with the declared change set, baseline-clean claim, exact repository commit and independent attestor identity.

Never claim HIGH if the host cannot supply the attestation and OS audit artifacts. A report file or executor assertion is not an attestation. The package validator verifies supplied artifacts; it does not create the sandbox or OS telemetry.

## 10. Evidence model

Each evidence artifact must be uniquely identified, traceable to the supported criterion(s), content-hashed, source-attributed and associated with an exact plan/contract/code revision. Resolve file references within a declared evidence root and reject path traversal and symlink escape. A present file with an invalid/empty/unreadable payload is not sufficient evidence. Every PASS assertion must show the observed result, covered conditions, failed/skipped assertion counts and any uncovered gaps. Missing measurement differs from measured zero.

## 11. Parallel execution and resource ownership

Classify planned parallelism separately from actual runtime permission. Validate at least file/path, module, contract/API, data/migration, runtime resource and external side-effect collisions. Shared resources require one explicit owner or a tested coordination mechanism. Do not report a lock unless a lock mechanism actually exists. Unknown collisions block parallel execution.

## 12. Recovery and idempotency

On resume, inspect Git, workspace, persisted data and external side effects before running any step again. Compare actual state with Execution Record/checkpoint, classify each step (complete, partial, not started, unknown), and do not repeat uncertain side effects until reconciled. Recovery records must identify checkpoint, owner, action, evidence and resulting state. A log alone does not establish the real state.

## 13. Qualification and release policy

Qualification is layered: structure/schema, functional positive/negative behavior, contract-set integration, lifecycle workflow, independent agent-host, real-project, and release review. Local tests and controlled role simulation do not substitute for VS Code/Antigravity agent-host runs. Record exact commands, interpreter, OS, host, agent identities, commits, source package digest, tool traces and raw evidence. The release state remains NOT QUALIFIED until required host and reviewer gates have evidence and authorized approval.

## 14. Explicitly deferred

No dedicated Runtime, scheduler, multi-agent orchestrator, editor-specific execution adapter or production deployment automation is added in v4.9. Those are separate products/versions. v4.9 remains editor/agent neutral and focuses on contracts, planning, safety, verification and lifecycle controls.


## v5.0.0 integration delta

The v5.0.0 normative model adds separate acceptance authority, orchestration artifacts, persistent event integrity, host capability gating, explicit resource lease evidence, and recovery snapshots. It intentionally does not add a dedicated runtime. Agents and editor hosts exchange versioned artifacts through the protocol in `AGENT-HOST-INTEGRATION-PROTOCOL-v5.0.0.md`. Current Verification Record 2.0.0 contains verification facts only; Completion Decision 1.0.0 is a separate required closure artifact. See `shared/CONTRACT-REGISTRY-v5.0.0.json`.
