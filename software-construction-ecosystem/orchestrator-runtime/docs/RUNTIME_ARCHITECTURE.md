# Runtime Architecture — v0.1.0

## Components

1. **HTTP API** — authenticated run creation, inspection, event history and cancellation.
2. **Plan Validator** — core OrchestrationPlan field validation, selected-skill/version binding, operation-scope enforcement and DAG cycle detection.
3. **Trusted Skill Registry** — local, operator-managed registry; dispatch requires approved status, evaluated capability, enabled flag and adapter endpoint.
4. **Role Registry** — binds role-owned skill IDs to the validated role manifest, enabled/status state and declared write scopes.
5. **Scheduler** — derives ready WorkPackages from prerequisite state and retry timestamps.
6. **Write-Set Coordinator** — enforces role write-scope containment and prevents concurrent dispatch when role scopes overlap. Legacy flat skills retain declared write-set locking; missing legacy write sets fall back to an exclusive project-context lock.
7. **Worker Pool** — bounded goroutines that claim and dispatch ready WorkPackages.
8. **HTTP Adapter Client** — version-pinned dispatch, request timeout, trace metadata and idempotency header.
9. **Event Journal** — append-only JSONL state/event records, fsynced before projection updates; replayed on startup.

## Runtime flow

```mermaid
flowchart TD
    A[Authenticated CreateRun Request] --> B[Plan and WorkPackage Validation]
    B --> C{Execution Mode}
    C -->|plan_only| D[Persist Planned Run]
    C -->|execute + approved| E[Persist Run and Initial State]
    E --> F[Dependency Readiness]
    F --> G[Write-Set Conflict Check]
    G --> H[Worker Claim + Durable Dispatch Event]
    H --> I[HTTP Skill Adapter]
    I --> J[Persist Result and Event]
    J --> F
    J --> K[Retry / Block / Complete Aggregation]
    K --> L[Run Snapshot + Event History]
```

## Ordering and dependencies

Dependency edge direction matches the skill package validator: `from` is the prerequisite WorkPackage and `to` is its consumer. Cycles and unknown nodes are rejected. All edge types are conservatively treated as dispatch gates in v0.1. `soft` edges do not yet support early preparatory execution; this is stricter than the full skill specification and is intentional until phased WorkPackage execution is available.

## State persistence

Every transition is journaled as a monotonically sequenced event with a run snapshot. The state projection is rebuilt by replaying complete journal records. An incomplete final record is truncated during startup; a malformed complete record stops startup rather than silently skipping potentially lost state.

## Delivery and retries

The runtime delivers WorkPackages at least once. A timeout or process crash can occur after an adapter has performed work but before the result is persisted. The stable idempotency key allows the adapter to deduplicate/reconcile that replay. Retries are bounded by WorkPackage configuration and use exponential backoff (1, 2, 4, ... up to 64 seconds). External, publication, deployment and delete operations are denied in this version.

## Concurrency

The worker pool runs within one process. Role-owned WorkPackages in execute mode must map to an enabled, approved role and declare a non-empty `write_set`. Each path must be a safe relative path and fall within that role's `write_scope`; recursive scopes use a terminal `/**`. Product-manager's work-package-granted scope accepts only explicitly declared, safe relative paths in the WorkPackage `write_set`. While a role-owned step is running, another role-owned step with an overlapping declared role scope is serialized, even when the individual write-set paths differ. Malformed scopes conflict conservatively. Legacy flat skills retain write-set overlap locking, and a missing legacy write set falls back to an exclusive project-context lock. No lock protects against external processes or users modifying the same workspace.

## Separation of statuses

- Workflow step execution state is distinct from implementation status.
- Implementation status is distinct from verification status.
- Handoff status is distinct from both.
- QG verdicts are not generated, derived or aggregated by this runtime.
- `completed` means the declared required WorkPackages reached runtime completion conditions; it is not a claim of QG pass, production readiness or release approval.

## Deliberate non-goals in v0.1

Distributed queue/leases, PostgreSQL persistence, multi-instance leader election, workflow resume across machines, approval-service integration, human review inbox, QG dispatch, OpenTelemetry, metrics endpoint, log retention/compaction, automated backups, tenant isolation and production deployment.
