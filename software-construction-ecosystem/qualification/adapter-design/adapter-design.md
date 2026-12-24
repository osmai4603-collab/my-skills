> **Historical design — v2.3 and earlier.** Adapter-based qualification is not part of the v2.4.0 editor-native workflow.

# Adapter design: local isolated CLI

- Task: `P3-01`
- Status: `APPROVED_FOR_IMPLEMENTATION`
- Approved context: `OSM MOHA`, `SOLO_ENGINEER_AI_ROLE_SEPARATED`
- Former contract basis: removed `orchestrator-runtime/contracts/adapter-contract.json` (retained as historical design context; not used by v2.4.0).
- Gold evidence schema: [gold-run.schema.json](../gold-run.schema.json)

## Purpose

The local CLI defines the validation, readiness, redaction, write-scope, and idempotency boundary for future Gold Dataset execution. No trusted model/runtime backend is configured, so `run` fails closed and does not execute a skill, launch a child process, or open a network connection. `P3-03` must map the qualification runner envelope to this request contract; execution remains blocked until a trusted backend and host-level isolation are configured.

## AdapterRequest

The local CLI receives one JSON request on standard input:

```json
{
  "contract_version": "1.0.0",
  "workflow_run_id": "string",
  "work_package_id": "string",
  "attempt_generation": "integer",
  "skill_id": "string",
  "skill_version": "1.0.0",
  "timeout_seconds": 900,
  "input_fixture_sha256": "64-character lowercase SHA-256",
  "write_scope": ["qualification/runs/"]
}
```

Required fields: `contract_version`, `workflow_run_id`, `work_package_id`, `attempt_generation`, `skill_id`, `skill_version`, `timeout_seconds`, `input_fixture_sha256`, and `write_scope`. The only accepted write scope is `qualification/runs/<workflow_run_id>`.

## AdapterResult

The CLI writes one JSON result to standard output:

```json
{
  "contract_version": "1.0.0",
  "execution_status": "EXECUTED_PENDING_REVIEW",
  "workflow_run_id": "string",
  "work_package_id": "string",
  "attempt_generation": "integer",
  "raw_output_ref": "string",
  "raw_output_sha256": "64-character lowercase SHA-256",
  "redactions_applied": [],
  "errors": []
}
```

Until a trusted backend is configured, the only execution status is `ADAPTER_FAILED`; the CLI must not return a captured/executed success without actual backend output.

## Local isolation

- The Adapter is a local CLI with no listening HTTP port and does not launch a child process.
- It writes only the per-run idempotency ledger inside the validated `qualification/runs/<workflow_run_id>` directory; it does not read arbitrary paths.
- Readiness blocks if secret-like environment variable names (`TOKEN`, `SECRET`, `PASSWORD`, `KEY`, `CREDENTIAL`) are present. Values are not read or logged.
- Production secrets and production credentials are prohibited.
- Only fixture and test data are accepted in P3.
- These application checks are not an OS sandbox. Before a backend is added, the host must deny network access, production credentials, live repositories, and out-of-scope filesystem access.

## Idempotency

The idempotency key is derived from `workflow_run_id + work_package_id + attempt_generation + skill_version` and persisted in a locked, atomically replaced local ledger. Replaying an identical key returns the recorded failure/result; replaying with changed input is rejected.

## write_scope

The default allowed write scope is exactly `qualification/runs/<workflow_run_id>/`. The Adapter rejects traversal and symlink scopes and may not modify skill source, conformance assessments, plan manifests, or evidence registers. The test harness verifies that invalid scopes fail.

## Redaction

The result layer removes secret-bearing key names and secret-shaped values. Secret-shaped values include bearer tokens, private keys, connection strings, and common password assignments. No raw output is persisted until a trusted backend exists; the current failure response contains no fixture or environment contents.

## Health and readiness

The CLI exposes `health` and `readiness` subcommands:

- `health`: returns `OK` with protocol and executable identity.
- `readiness`: verifies isolated workspace access, local fixture directory, executable allowlist, and immutable out-of-scope paths.

The readiness result must include a nonzero exit on missing isolation prerequisites.

## Security review

The design satisfies the P3-01 security boundary by forbidding secrets, restricting file writes, constraining subprocess execution, requiring idempotency, and applying redaction before evidence persistence.
