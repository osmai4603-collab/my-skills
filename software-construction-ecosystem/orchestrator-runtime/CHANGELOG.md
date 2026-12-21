# Changelog — Orchestrator Runtime

## 0.1.0 — 2026-12-20

- Initial executable runtime technical preview.
- Added authenticated HTTP API and trusted local skill registry.
- Added OrchestrationPlan core validation, DAG cycle detection and WorkPackage/skill-version binding.
- Added worker pool, conservative dependency gating and write-set conflict avoidance.
- Added HTTP skill adapter protocol, bounded retries, stable idempotency keys and cancellation request.
- Added append-only JSONL event journal, fsync, replay, process lock and restart requeue of in-flight steps.
- Denied external publication, production deployment and destructive delete operations.
- Added tests for dispatch ordering, persistence, registry gating, cycle rejection and denied operations.


## 0.1.0 (technical preview) — contract alignment

- Added a payload-redacted `WorkflowRun@2.0.0` HTTP response projection; retained the historical `WorkflowRun@1.0.0` schema unchanged.
- Exposed explicit execution, implementation, verification and handoff states separately.
- Added started/completed timestamps and step transition reasons to the persisted runtime model.
- The runtime switches to not-ready and blocks new task claims when a durable journal append fails.
- Added a v1.1.0 schema and example under the Orchestrator skill contracts.
