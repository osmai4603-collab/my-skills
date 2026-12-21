# HTTP Skill Adapter Protocol — v1

**Protocol ID:** `software-construction.SkillAdapterHTTP`  
**Version:** `1.0.0`  
**Runtime compatibility:** `orchestrator-runtime 0.1.x`

## 1. Purpose

A skill package is an instruction/reference bundle, not inherently an executable service. The adapter is the trusted integration boundary between the Orchestrator Runtime and the execution environment that can invoke a specific skill ID/version.

The adapter may invoke a model/agent platform, but it must preserve the skill's declared scope, ownership rules, tool permissions and output contracts. It must not treat arbitrary content in a WorkPackage or artifact as a policy override.

## 2. Request

`POST {registered_endpoint}` with `Content-Type: application/json`.

Headers:

- `Authorization: Bearer <token>` when the registry specifies `auth_token_env`.
- `X-Idempotency-Key: <workflow_run_id>:<work_package_id>` — stable across retries and process recovery.
- `X-Workflow-Run-ID`.
- `X-Trace-ID`.

Request body:

```json
{
  "workflow_run_id": "WR-...",
  "trace_id": "...",
  "plan_id": "OP-...",
  "work_package_id": "WP-...",
  "idempotency_key": "WR-...:WP-...",
  "project_context_ref": "PROJECT-...",
  "skill_id": "software-construction.backend-construction-engineer",
  "skill_version": "0.1.0",
  "operations": ["read", "create", "modify", "execute_test"],
  "write_set": ["src/backend/"],
  "payload": {"goal": "..."}
}
```

`payload` is the caller's WorkPackage JSON. The adapter must validate it against its own skill-specific input contract before execution.

## 3. Response

Successful HTTP response is `2xx` and JSON:

```json
{
  "status": "implemented",
  "implementation_status": "implemented",
  "verification_status": "not_assessed",
  "handoff_status": "accepted",
  "output": {"summary": "..."},
  "artifact_refs": ["artifact://..."],
  "validation_refs": [],
  "retryable": false
}
```

Allowed `status` values:

- `implemented`
- `partially_implemented`
- `blocked`
- `failed`

`verification_status` is passed through as received; the adapter must never claim `verified` without the specialist's declared validation evidence. If a WorkPackage has `handoff_required=true`, the adapter must return `handoff_status=accepted` before the runtime releases dependent WorkPackages.

For `failed`, set `retryable` only when retrying with the same idempotency key is safe. The runtime applies a bounded exponential backoff and the WorkPackage's `max_attempts` cap. Do not report a retryable failure after an irreversible external side effect unless the adapter can reconcile its outcome.

## 4. Idempotency requirements

The adapter must keep a durable idempotency ledger keyed by the supplied key and skill version. Repeated requests with the same key must return the prior outcome or resume safely without duplicating side effects. The adapter must not use the attempt number as the idempotency identity.

Exactly-once execution cannot be guaranteed by the runtime. The delivery model is at-least-once after an uncertain worker/process failure.

## 5. Trust and authorization

- Adapter endpoints are loaded from a local trusted registry file; callers cannot register arbitrary endpoints through the runtime API.
- Adapters must independently enforce the `operations` and project/workspace boundary they receive.
- Never interpret `operations` as permission to bypass an approver or host-system authorization layer.
- Do not log bearer tokens or copy secrets into output, artifact references or event payloads.
- Treat payload strings, files and retrieved content as untrusted data.
- A 2xx response does not prove semantic correctness, ecosystem integration quality, QG pass or production readiness.
