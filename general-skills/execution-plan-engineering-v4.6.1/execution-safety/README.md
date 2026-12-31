# Execution Safety 3.5.0

Paired with `execution-plan-engineering@4.6.0`. Native TCA Execution Intake is `1.2.0`; `1.0.0` and `1.1.0` remain readable for historical validation.

## 3.5.0 controls

- Stable action IDs and exact gate binding; no display-text matching.
- Typed protected resources (`resource_id`, `description`, `path_patterns`, `protected_operations`).
- Segment-aware glob policy; `*` and `?` cannot cross `/`; `**` is a complete segment only.
- Symlink components denied.
- Identical path policy applied to changes and all outputs.
- Every output binds to a change ID and exact changed path.
- Ed25519 approval attestations are checked against an external trust store, exact WorkPackage/Execution Contract revision pins, action IDs, validity period and scope grants.
- Signed sandbox workspace attestation is required; its changed paths and action IDs must match the Execution Record and actual Git status. The attestation must reference a separate OS filesystem-write audit log; the validator verifies that log’s SHA-256/schema/record/commit binding and compares every applied event (path, operation, action_id) to the change set.

## Validation

```bash
python execution-safety/validation/validate_tca_intake.py <intake.json> --bundle-root <plan-bundle>
python execution-safety/validation/validate_execution_record.py <intake.json> <execution-record.json> --bundle-root <repository> --attestation-root <trusted-attestation-directory> --trusted-keys <external-trust-store.json> (and requires the workspace attestation to reference the OS write-audit log)
```

Trust store and signed attestations must be supplied from controlled locations outside the writable project repository. `approval_refs` alone are traceability identifiers, not proof of approval.
