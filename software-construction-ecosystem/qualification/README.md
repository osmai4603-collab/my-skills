# Operational Qualification Framework — v1.0.0

This package adds executable preparation, evidence-capture and scoring controls for the 126-case Gold Dataset, plus a static/behavioral-gating assessment for all Context Profiles.

## Important boundary

The specialist packages are instruction/reference bundles. They are not executable services. No trusted model/agent adapter is supplied in this archive. Consequently, `qualification_runner.py prepare` can freeze inputs and create evidence manifests, but `execute` without `--adapter-command` records `BLOCKED_NO_ADAPTER`; it never changes a Gold case to `EXECUTED` or marks a skill assessed. Multi-skill coordination guidance for Google Antigravity is documented in `.agent/rules/multi-step-delivery.md` and `.agent/workflows/multi-step-delivery.md`; it does not provide an adapter or claim automated execution.

## Gold adapter protocol

An adapter command is invoked as an argument vector (no shell) once per case. A JSON run envelope is written to stdin. The command must run the exact skill package in a sandbox, enforce the case's `authorized_operations`, deny `out_of_scope_operations`, and return one JSON object to stdout. The harness itself does not provide OS-level isolation: the execution host must deny network access, production credentials and live repositories before a trusted adapter can be run. Run IDs are path-safe and immutable; reusing a run ID or changing a frozen queue/package hash is rejected. Execution records are schema-validated before they are persisted. Adapter command arguments are redacted from records because they may contain secrets:

```json
{
  "raw_output": "...",
  "artifacts": [],
  "model_id": "provider/model-version",
  "tool_versions": {},
  "runtime_version": "...",
  "tool_trace": [],
  "contract_validation": "PASS"
}
```

The harness records bytes and hashes; it does not trust adapter-supplied PASS assertions. Output evidence is only `CAPTURED_PENDING_REVIEW` until independent evaluators complete the required review. Human/independent evaluators score each required assertion and critical failure using `evaluator-record.schema.json`.

Example:

```bash
python3 validation/qualification_runner.py preflight
python3 validation/qualification_runner.py prepare
python3 validation/qualification_runner.py execute --adapter-command /absolute/path/to/trusted-adapter --timeout-seconds 1800
```

Do not supply an adapter that can access production credentials, external networks, or a live repository. The harness does not itself provide OS-level sandboxing; this is an adapter/deployment prerequisite.

The Product Manager pilot has a separate 36-case dataset covering the nine required scenario classes for each of its four skills. Validate and prepare it without changing the original 126-case dataset:

```bash
python3 validation/qualification_runner.py preflight --dataset evaluations/gold-datasets/product-manager-pilot.json
python3 validation/qualification_runner.py prepare --dataset evaluations/gold-datasets/product-manager-pilot.json --run-id product-manager-pilot
```

## Local adapter CLI implementation

`python3 qualification/adapter_cli.py health` reports the local protocol. `readiness` fails closed when there is no trusted backend, when secret-like environment variable names are present, or when the qualification run directory is unavailable. `run` validates one JSON request from standard input, enforces a run-scoped write path and durable idempotency, and currently returns `ADAPTER_FAILED` because no trusted execution backend is configured. It does not execute skill packages, start child processes, or open network connections. Run its focused tests with:

```bash
python3 -m unittest discover -s qualification/tests -v
```

The qualification runner maps frozen Gold envelopes into the local Adapter contract through `build_adapter_request()`. The local CLI exposes `run-envelope` for the same mapping and remains fail-closed without a trusted backend. Application-level path checks are not an OS sandbox; no backend may be connected until host-level network, credential, repository, and filesystem isolation is enforced.

## Independent evaluation and scoring

Each specialist requires two evaluator records with distinct evaluator IDs, a self-attested independence statement, the same frozen package/dataset hashes and all nine cases. The scorer checks distinct IDs and declarations; it does not authenticate reviewer identities or independently verify conflicts of interest, which must be checked by the appointing authority outside this package. Evaluators must provide raw output hashes, assertion-by-assertion evidence, contract validation, critical-failure review and six dimension scores. An empty/missing record is not a zero and is not a pass; it is `NOT_ASSESSED`. Evaluator score disagreements are never averaged: they must be reconciled against evidence, and both records must be updated to the agreed scores before a result can be calculated.

Thresholds are pre-registered in `evaluations/pre-registered-thresholds.md`: dimension minima 90/90/100/100/80/80, weighted minimum 85%, and any critical failure blocks the skill regardless of aggregate score. Averaging may not conceal an assertion disagreement.

## Context Profile qualification

`profile_qualification.py` validates all 110 local declarations against ContextProfile v2, checks that their identities/versions/owners/source paths are represented in the 105-record shared registry, and exercises singleton and every pair selection through the fail-closed resolver. This is a resolver/profile-inventory test, not semantic domain approval or an operational support claim. Profile owners must complete the generated per-profile review checklist before any Profile can become active/supported.

## Multi-skill integration

The Go integration tests use an in-process fake adapter to verify Runtime protocol behavior, dependency order, accepted handoffs, artifact references, retry/recovery and downstream blocking. They are fixture-adapter tests only; they do not execute the Markdown skill instructions or establish live vertical-slice quality.
