# Execution Workflow — Software Construction Orchestrator

## Phase 0 — Request classification

Classify the requested outcome as one or more of: discovery, design, implementation, integration, quality enablement, security enablement, delivery, operations readiness, remediation, or audit evidence preparation. Determine whether the user requests a plan only or authorizes execution. Identify explicit exclusions and decisions that require the user/product owner.

## Phase 1 — Discovery and baseline

1. Resolve project identity and Greenfield/Brownfield mode.
2. Inspect available project instructions, architecture docs, manifests, tests and artifacts.
3. Capture inventory and current artifact versions/statuses.
4. For Brownfield mutation, require baseline from the executor: commit/snapshot/manifest, dirty changes and protected paths.
5. Record inaccessible or uninspected areas as limitations.

## Phase 2 — Profile resolution

Select applicable Profiles from product/workload, technology, architecture, environment, assurance and scale dimensions. Resolve compatibility before task selection. Use most restrictive permissions. Do not treat a draft or untested profile as supported. Escalate conflicting same-priority Profiles.

## Phase 3 — Artifact and ownership map

For each requested output, identify:

- canonical artifact type and owning skill;
- authoritative existing artifact, version and status;
- consumers and compatibility requirements;
- acceptance criteria and evidence required;
- missing decisions and approvals.

Reject any plan that assigns multiple primary owners to the same artifact.

## Phase 4 — Skill selection and decomposition

Choose the minimum skill set. Decompose outputs into independently owned WorkPackages. Do not create a WorkPackage merely for a conversational step; create one when there is a distinct owner, artifact, acceptance criterion or independently trackable dependency.

Each WorkPackage must declare objective, in/out scope, owner, required inputs, expected outputs, dependency IDs, acceptance checks, allowed operations, approval requirements, risks and due date if supplied.

## Phase 5 — Dependency graph

Represent tasks as nodes and prerequisite relationships as directed edges. Each edge must include type (`hard`, `soft`, `synchronization`) and rationale. Validate:

- every node has one owner;
- every hard dependency references a known node/artifact;
- no dependency cycle exists;
- every external prerequisite has an owner or is explicitly user-supplied;
- no task consumes a version that is stale or incompatible.

A cycle or unknown hard prerequisite blocks affected scheduling. Soft dependencies can be managed through explicit synchronization points, not silently ignored.

## Phase 6 — Schedule and dispatch

Compute a topological order. Group independent ready nodes into waves. Before parallel dispatch, check shared write resources, common decisions, contract version pins, and concurrency controls. If safety cannot be demonstrated, use sequential execution. Dispatch through trusted skill identifiers only. Include the full Handoff and WorkPackage context.

## Phase 7 — Handoff lifecycle

- `requested`: source has sent a complete handoff.
- `accepted`: receiver confirms scope, inputs, ownership and readiness.
- `rejected`: receiver declines with reason and correction request.
- `blocked`: receiver cannot proceed because of missing/conflicting input or authority.
- `not_applicable`: receiving skill confirms the handoff does not apply, with rationale.
- `completed`: receiving skill completes its assigned output and supplies artifact/evidence refs.

The sender retains the handoff record. Rejection does not transfer artifact ownership. Re-dispatch requires a new or explicitly revised handoff record with version history.

## Phase 8 — Run monitoring

Record step transitions with actor, timestamp, reason, attempt, artifact refs, validation refs and error classification. Keep workflow state, WorkPackage implementation, WorkPackage verification, Handoff and QG verdict states distinct. A retry must be bounded and must not duplicate side effects.

## Phase 9 — Audit referral

Use `integration/software-levels/QUALITY_GATES_INTEGRATION.md` to identify the gate owner and expected evidence. Submit only the evidence package and context; record the gate's returned verdict/report reference. If no gate report is available, state `Not Assessed`/`Not Available`.

## Phase 10 — Completion and reporting

A required branch is complete only when its owner has supplied the expected artifact and declared required verification evidence. Aggregate workflow completion independently from QG status. Report partial completion, optional pending work, blockers, accepted risks, open decisions and next actions.

## Stop conditions

Stop the affected branch on missing authority, scope drift, unresolved Profile conflict, dependency cycle, stale baseline, contradictory artifact, missing mandatory input, unauthorized action, unsafe parallel write, non-idempotent retry ambiguity, or material regression without an approved recovery path.
