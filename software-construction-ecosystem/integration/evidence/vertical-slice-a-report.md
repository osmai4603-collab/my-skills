# Vertical Slice A — Greenfield B2B Web Product

**Status:** PARTIAL LOCAL EXECUTION / NOT INDEPENDENTLY ASSESSED
**Execution date:** 2026-12-22
**Scenario:** The `software-construction-ecosystem` package used as a synthetic Greenfield fixture.

## Executed proof matrix

| Scenario | Actual local evidence | Result |
|---|---|---|
| Post-baseline requirement change | `governance/EXCEPTIONS-REGISTER.md`, remediation plan and `task-execution-status.json` show a baseline/process record; no live ChangeSet execution was created | PARTIAL |
| API/Backend Profile conflict | Gold Dataset matrix records `GOLD-SAE-001` source-conflict and `GOLD-ORCH-001` unsupported-profile classes; no real project conflict fixture was executed | STRUCTURAL ONLY |
| Breaking API change | Gold Dataset matrix records `GOLD-API-001`/`GOLD-DAE-001` breaking-change classes; no consumer migration run was executed | STRUCTURAL ONLY |
| Retry without duplicate side effect | `TestRetryUsesStableIdempotencyKey` passed under `go test -race ./...`; it proves stable keys across two adapter calls and one completed run, but not an external adapter dedup side effect | PARTIAL |
| Unauthorized write | `TestAPIRequiresBearerTokenForVersionedRoutes` passed and received HTTP 401; `TestDeniesProductionOperations` also passed | PASS |
| Runtime/adapter crash | `TestRecoveryRequeuesInFlightStep` passed under `go test -race ./...`; journal recovery is unit-tested and requeues the in-flight step | PASS |
| End-to-end trace | Runtime model constructs `TraceID`, adapter requests carry `X-Trace-ID`, and the event journal persists run/step events; no live Requirement-to-Handoff project trace was executed | PARTIAL |

## Command evidence

- `validate_ecosystem.py`: `TOTAL_ERRORS=0`, `BROKEN_LINKS=0`, `SCHEMA_VALIDATION=PASS`.
- `python -m pytest -q validation/test_contracts.py validation/test_remediation_completion.py`: 7 tests passed before the P4 structural addition; focused P4 test: 6 passed.
- `go test -race ./...`: all Runtime packages passed.
- `sha256sum -c MANIFEST.sha256`: all listed files passed.
- P4 structural test verifies 14 Gold Dataset skill entries, nine required classes, pre-registered thresholds, and both independent evaluation reports remain `NOT ASSESSED`.

## Trace anchors

- Trace model: `orchestrator-runtime/internal/model/model.go`
- Trace dispatch: `orchestrator-runtime/internal/engine/engine.go`
- Retry test: `orchestrator-runtime/internal/engine/engine_test.go` → `TestRetryUsesStableIdempotencyKey`
- Recovery test: `orchestrator-runtime/internal/engine/engine_test.go` → `TestRecoveryRequeuesInFlightStep`
- Unauthorized test: `orchestrator-runtime/internal/api/server_test.go` → `TestAPIRequiresBearerTokenForVersionedRoutes`

## Gate decision

`PARTIAL_LOCAL_EVIDENCE` only. `BLOCKED` for independent integration approval, real post-baseline project ChangeSets, profile conflict resolution, breaking-change consumer migration, and adapter-side duplicate prevention.
