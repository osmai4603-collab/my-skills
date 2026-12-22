# WIP and Baseline Ledger

## Limit and queue
- **Ledger ID / revision:** `<stable ID / revision>`
- **WIP policy owner / source:** `<authority and reference>`
- **Scope / counted unit / limit:** `<role/team/flow, definition, threshold>`
- **Active items / current count:** `<WorkPackage IDs and states>`
- **Queued / waiting / blocked items:** `<IDs, cause, owner, next action>`
- **Exception / approval:** `<decision ref or none>`
- **Next review/checkpoint:** `<trigger or timestamp>`

## Concurrency check
- **Candidate parallel wave:** `<WorkPackage IDs>`
- **Dependencies/inputs ready:** `<evidence>`
- **Shared write sets/resources:** `<analysis>`
- **Shared decisions/version conflicts:** `<analysis>`
- **Isolation/locking/synchronization evidence:** `<source refs>`
- **Decision:** `parallel-safe` / `serialize` / `blocked`
- **Rationale and scheduler/owner:** `<why and actor>`

## Brownfield baseline (executor-supplied)
- **Repository/project and baseline revision/snapshot/time:** `<refs>`
- **Executor/primary owner:** `<role>`
- **Dirty/protected paths and scope:** `<refs>`
- **Relevant contracts, behaviors, tests, and versions:** `<refs>`
- **ChangeSet and recovery owner/reference:** `<refs>`
- **Freshness check/time/result:** `<current / stale / unknown>`
- **Drift or missing evidence:** `<classification, impact, escalation>`

## Provenance
- **Recorded by / timestamp:** `<actor/time>`
- **Sources and validation performed:** `<references; do not overstate>`
