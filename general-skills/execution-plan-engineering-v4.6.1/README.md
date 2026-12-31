# Execution Plan Engineering v4.6.1

**Release state:** `DRAFT / NOT QUALIFIED`  
**Primary skill:** `execution-plan-engineering@4.6.1`  
**Paired skill:** `execution-safety@3.5.0`  
**Native TCA Intake:** `1.2.0`  
**Plan Manifest:** `2.2.0`  
**TCA Specification:** `TCA-SPEC-001 v1.0.0` (unchanged)

## Purpose

A project-neutral skill for engineering traceable, executable and verifiable plans using three independent contracts: WorkPackage (what), Execution (how/constraints) and Verification (proof/acceptance). It does not execute project changes or grant execution authority.

## v4.6.0 changes

- Execution Contract 1.1.0 replaces free-text action matching with stable `action_id` values and explicit approval requirements.
- Protected resources are typed objects with `resource_id`, description, path patterns and protected operations.
- Path matching is segment-aware; symlinks are denied.
- Execution Safety 3.5.0 applies the same ALLOW/DENY/protected-resource rules to change records and every produced output.
- Each output references a specific `change_id` whose path must match the artifact path.
- Execution Record 1.2.0 includes stable action/change identities and signed approval evidence references.
- Ed25519 attestations bind approvals to exact WorkPackage and Execution Contract revisions, action IDs, validity windows and optional scope grants.
- A trusted sandbox workspace attestation binds the clean baseline, action inventory, Git changed paths and isolation claims. It also references a separately supplied OS filesystem-write audit log whose SHA-256, schema, execution/commit identity and applied write events are checked against the change set.
- Legacy Execution Contract 1.0.0, Intake 1.0.0/1.1.0 and Execution Record 1.1.0 schemas remain available for historical compatibility. They are not the current execution path for v4.6.0.

## Architecture and authority boundary

1. **WorkPackage Contract:** what must be achieved.
2. **Execution Contract:** how it may be achieved and which actions/resources are permitted.
3. **Verification Contract:** how correctness and acceptance are demonstrated.

`execution-plan-engineering` designs and validates the plan. `execution-safety` performs repository/environment preflight, enforces execution boundaries and validates records. TCA Intake does not authorize execution (`execution_authorized=false`, `authority_expansion_permitted=false`).

## Local checks

Install dependencies:

```bash
python -m pip install -r execution-plan-engineering/requirements.txt
```

Run all package-local checks:

```bash
python execution-plan-engineering/validation/run_release_checks.py
python execution-plan-engineering/validation/run_v460_security_tests.py
python execution-plan-engineering/validation/test_v420_capabilities.py  # extended historical regression; run separately
python execution-plan-engineering/validation/test_v460_execution_intake.py
```

The default runner executes the current v4.6 tests and fast core regression checks. Extended legacy suites are retained for explicit execution because they are comparatively slow and some exercise historical v1.1 execution records. The v4.6 security tests use disposable repositories, generated test keys and synthetic sandbox attestations. They validate validator behavior only; they are not live agent, editor-host or production qualification.

## Live validation

For each real execution, Execution Safety must run repository preflight, obtain a trusted sandbox workspace attestation and validate Execution Record 1.2.0 using a trust store provisioned outside the repository. For approval-gated actions, the approver must issue an Ed25519-signed approval artifact through the trusted approval service.

## Qualification status

The prior v4.5 behavioral campaign remains historical and does not transfer to v4.6.0. The new 44-scenario catalog (132 rubric checks) is prepared, but all 44 scenarios remain `NOT_RUN`. VS Code/Antigravity campaigns, live cross-skill agent execution, independent real-project audit, external CI attestation and authorized release approval remain pending. **Do not promote to APPROVED or production.**

See `RELEASE-QUALIFICATION-REPORT-v4.6.0.md` and `MIGRATION-v4.5-to-v4.6.md`.
