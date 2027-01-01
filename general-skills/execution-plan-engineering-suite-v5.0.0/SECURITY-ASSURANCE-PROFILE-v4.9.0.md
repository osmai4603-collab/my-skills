# Security Assurance Profile — v4.9.0

## Purpose

This profile defines how v4.9 supplemental security evidence is recorded and checked. It does not itself grant execution authority, create a sandbox, generate OS telemetry, or provision signing keys.

## Assurance levels

| Level | Required package evidence | Claims not allowed |
|---|---|---|
| BASIC | Base Execution Record ID/digest; exact plan and WorkPackage linkage; allowed action inventory | No claim of sandbox containment or independently audited writes |
| CONTROLLED | BASIC plus write-scope/operation policy, protected resources, unique action execution IDs, complete change/output mapping and SHA-256 checks; trusted signed approvals when gated actions occur | No claim of operating-system write audit unless real OS audit evidence is supplied and checked |
| HIGH | CONTROLLED plus independent signed workspace attestation, external Trust Store, filesystem write audit schema/hash, exact APPLIED event parity, repository commit and Git changed-path comparison, independent attestor | No claim if attestations are synthetic, self-issued by executor, unsigned, expired, untrusted, or not bound to exact record/commit |

## Contract

- Schema: `execution-safety/contracts/security-assurance-record.schema.json`.
- Example: `execution-safety/templates/security-assurance-record.example.json` (illustrative only; placeholder hashes are not evidence).
- Validator: `execution-safety/validation/validate_security_assurance.py`.
- Supporting path engine: `execution-safety/validation/path_policy.py`.
- Cryptographic verifier: `execution-plan-engineering/validation/attestation_security.py`.

## Expected evidence model

The Security Assurance Record pins:

- plan ID/version;
- WorkPackage ID/revision/schema;
- Execution Contract ID/revision/schema;
- exact base Execution Record ID, path and SHA-256;
- executor identity and repository commit;
- allowed/prohibited Action IDs and approval gates;
- action execution events and exact change set;
- output artifacts and SHA-256 digests;
- approval attestation files;
- optional workspace attestation and filesystem write audit.

All file references must resolve under the declared evidence root or workspace root as appropriate. Absolute paths, parent traversal and symlink path components are rejected by the path policy.

## Approval rules

An approval must be a valid Ed25519 signed envelope from an identity trusted for `EXECUTION_APPROVAL`, and the signer must be independent from the executor. It must bind the exact approval ID, WorkPackage reference, Execution Contract reference, action ID, approval policy, decision and any path/operation scope grant. A signed grant cannot override deny rules or protected resources.

## High-assurance workspace rules

The workspace attestation must be issued by a trusted external sandbox/OS attestor, not by Planner or Executor. It binds the exact execution record ID, repository commit, clean baseline claim, changed paths and action IDs. It must also bind the exact filesystem write audit path/hash and confirm complete OS-level events. The OS audit must pass its schema and digest checks and its APPLIED event set must exactly equal the change set. The validator then compares Git HEAD and changed paths to the pinned record.

## Validation command

```bash
python execution-safety/validation/validate_security_assurance.py <security-record.json> \
  --evidence-root <evidence-root> --workspace-root <git-root> \
  --execution-record <base-execution-record.json> --trusted-keys <trust-store.json>
```

The validator does not automatically generate credentials or host telemetry. The trust store and private keys must be managed outside the repository. Never commit private signing keys.

## Legacy v4.6 TCA path

`execution-safety/validation/validate_tca_intake.py` and `validate_execution_record.py` retain TCA 1.0–1.2 / Execution Record 1.1–1.2 compatibility. They are not the validator for the v4.8/v4.9 base Execution Record 1.0.0. The archived v4.6 schema directory and `TCA-SPEC-001 v1.0.0` reference are retained for explicit historical migration only.
