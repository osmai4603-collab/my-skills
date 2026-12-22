# Software Construction Orchestrator Runtime

**Runtime version:** `0.1.2`  
**Status:** `Technical Preview — Not Approved for Production`  
**Language:** Go (`go 1.23`, standard library only)

This is the first executable runtime for the separate `software-construction-orchestrator` skill. It provides durable workflow state, DAG-based readiness, bounded parallel dispatch, a trusted skill registry, HTTP skill adapters, retry scheduling, cancellation, an append-only event journal and process-restart recovery.

It does **not** turn Markdown skill packages into executable agents. A skill adapter/gateway must exist for each approved skill version and implement the protocol in `docs/HTTP_SKILL_ADAPTER_PROTOCOL.md`.

## 1. Current implementation boundary

| Capability | Runtime v0.1 state |
|---|---|
| HTTP API and bearer-token authentication | Implemented |
| OrchestrationPlan core validation | Implemented; not a full JSON Schema engine |
| WorkflowRun v2.0.0 output contract | Implemented; schema and example validated; WorkPackage payloads redacted from run API |
| WorkPackage-to-skill/version binding | Implemented |
| DAG cycle detection | Implemented |
| Hard-dependency readiness | Implemented |
| Soft/synchronization edges | Conservatively gated like hard edges; early-preparation semantics not implemented |
| Parallel workers | Implemented within one process |
| Write-set conflict avoidance | Implemented; empty write set locks the project context exclusively |
| Persistent state and append-only audit events | Implemented using JSONL journal + fsync; fail-closed readiness after journal-write failure |
| Restart recovery | Implemented; in-flight steps are requeued with stable idempotency keys |
| Bounded retry/backoff | Implemented for adapter-declared retryable failures |
| Cancellation | Implemented as a request; running adapter calls finish or time out before terminal cancellation |
| HTTP skill adapter dispatch | Implemented |
| Registry gating | Implemented; skill must be `approved`, `evaluated_for_profiles`, enabled and endpoint-configured |
| Distributed workers / shared database | Not implemented; single process and one data directory only |
| Built-in LLM/agent execution for SKILL.md | Not implemented; requires an adapter gateway |
| Human approval service and identity-bound approval verification | Not implemented; trusted caller supplies plan status and approval references |
| QG audit execution or verdict calculation | Explicitly not implemented |
| Metrics/OpenTelemetry, dashboards, alerting | Not implemented |
| Journal compaction, backup automation and retention engine | Not implemented |
| Multi-tenant isolation and role-based permissions | Not implemented |

## 2. Build

```bash
go test ./...
go test -race ./...
go vet ./...
go build -o ./bin/orchestratord ./cmd/orchestratord
```

On Windows PowerShell:

```powershell
go test ./...
go test -race ./...
go vet ./...
go build -o .\bin\orchestratord.exe .\cmd\orchestratord
```

## 3. Configure

The default registry is `config/skill-registry.json`. It lists the 13 specialist skills at version `0.1.0`, but deliberately marks every one as `draft`, `not_assessed`, disabled and without an endpoint. This makes the default installation safe for plan-only operation and prevents dispatching unassessed skill packages.

Set environment variables:

```text
ORCH_LISTEN_ADDR=127.0.0.1:8090
ORCH_DATA_DIR=./var
ORCH_REGISTRY_PATH=./config/skill-registry.json
ORCH_API_TOKEN=<long-random-secret>
ORCH_WORKERS=4
ORCH_POLL_MILLIS=300
ORCH_ALLOW_INSECURE_LOCAL_HTTP=false
ORCH_ALLOW_NON_LOOPBACK_BIND=false
```

`ORCH_LISTEN_ADDR` defaults to `127.0.0.1:8090` and must be a valid `host:port`. `ORCH_POLL_MILLIS` must be an integer from 1 through 60000; `ORCH_WORKERS` must be an integer from 1 through 64. Invalid numeric values fail configuration rather than silently falling back. Binding to a non-loopback address requires the explicit opt-in `ORCH_ALLOW_NON_LOOPBACK_BIND=true`; this is not a substitute for TLS, firewall rules or a trusted reverse proxy.

The service accepts `ORCH_API_TOKEN` only from the environment. Adapter credentials are also referenced by environment-variable name in the trusted registry; secret values are never stored in the registry file.

To enable a skill for dispatch, an authorized maintainer must first complete its skill evaluation and approval, then update only that registry entry with:

- `status: "approved"`
- `capability_status: "evaluated_for_profiles"`
- `enabled: true`
- `endpoint: "https://..."`
- optional `auth_token_env: "SKILL_ADAPTER_TOKEN_NAME"`

Do not enable an entry solely because its folder exists. Its supported Profiles, version, endpoint and evaluation evidence must match the WorkPackage.

## 4. Run

```bash
./bin/orchestratord
```

Health endpoints:

- `GET /healthz`
- `GET /readyz`

Authenticated API:

- `POST /v1/runs` — validate and create a plan-only or executable run.
- `GET /v1/runs` — list run snapshots.
- `GET /v1/runs/{id}` — current workflow state.
- `GET /v1/runs/{id}/events` — append-only event history (snapshots omitted).
- `POST /v1/runs/{id}/cancel` — request cancellation.

Plan-only example:

```bash
curl -X POST http://localhost:8090/v1/runs \
  -H "Authorization: Bearer $ORCH_API_TOKEN" \
  -H "Content-Type: application/json" \
  --data-binary @examples/plan-only.request.json
```

The example is intentionally `plan_only`; it creates a persistent planned record and does not dispatch a skill.

## 5. WorkflowRun response contract

The HTTP API emits `software-construction.WorkflowRun@2.0.0` as a payload-redacted projection. This is a MAJOR contract version because its required fields and lifecycle representation are not backward-compatible with `WorkflowRun@1.0.0`; the historical v1.0.0 schema remains unchanged. Consumers must explicitly support v2.0.0. Runtime execution state, implementation state and verification state are represented separately. Full WorkPackage snapshots remain in the protected local journal and are not returned by the run API.

## 6. Execution protocol

The runtime calls one adapter endpoint per registered skill version using HTTP POST. It sends the WorkPackage payload, project context reference, allowed operations, write set and a stable idempotency key. The adapter returns implementation, verification and handoff states separately. The runtime never upgrades `not_assessed` to `verified` and never calculates QG verdicts.

See `docs/HTTP_SKILL_ADAPTER_PROTOCOL.md`. API run responses use the `WorkflowRun@2.0.0` contract. The internal persisted run snapshot is not exposed by the run endpoints.

## 7. Persistence and recovery semantics

The data directory contains:

- `orchestrator-events.jsonl` — append-only sequence of state transition events and recovery snapshots.
- `orchestrator-runtime.lock` — process lock. Unix-like systems use an OS advisory lock; Windows uses exclusive file creation and may require stale-lock cleanup after an unclean process exit.

Each transition is appended and fsynced before becoming visible in the in-memory projection. A journal write failure marks the engine unhealthy, makes `/readyz` return 503 and prevents new WorkPackage claims. Startup replays the journal. An in-flight WorkPackage found after restart is requeued. This is **at-least-once** dispatch, not exactly-once execution. The same idempotency key (`workflow_run_id:work_package_id`) is reused across retries/recovery; adapters must persist and honor it.

The journal stores run and WorkPackage input snapshots. Use a protected data volume, restrict filesystem access, avoid putting secrets in WorkPackage payloads, and define backup, retention and deletion policies before production use. Journal encryption and compaction are not part of v0.1.

## 8. Safety constraints

Runtime v0.1 rejects `external_or_publish`, `deploy` and `delete`. It is intended for isolated development workspaces and test environments only. It trusts the approved registry file and a privileged API bearer token; it does not independently authenticate a human approver or resolve approval references. The safe default is loopback-only. Do not expose it directly to the public Internet. If a controlled non-loopback binding is required for an isolated environment, set `ORCH_ALLOW_NON_LOOPBACK_BIND=true` deliberately and place the service behind TLS termination, firewall/network controls and a trusted reverse proxy. The runtime itself does not provide TLS termination.

The runtime is single-process. Do not start a second instance against the same data directory. Do not place the data directory on a network filesystem. Parallelism is constrained only among WorkPackages dispatched by this runtime; changes by external writers remain outside its lock model.

## 9. Release status

`go test`, race tests, `go vet` and local adapter dispatch tests are evidence for the tested runtime paths only. This preview has not passed independent security review, failure-injection campaign, long-duration soak, real skill-adapter integration, multi-project acceptance or operational signoff. It is not a production-ready distributed workflow engine.
