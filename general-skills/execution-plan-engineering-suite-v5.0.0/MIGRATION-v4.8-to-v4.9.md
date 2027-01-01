# Migration Guide — v4.8.0 to v4.9.0

## 1. Preserve the original v4.8 artifacts

Do not overwrite the source v4.8.0 package. v4.9.0 is a separate suite build.

## 2. Contract version mapping

The current v4.8 schema versions remain current unless explicitly listed otherwise in the v4.9 registry. Do not rename an old schema or change `schema_version` without revalidation. Use `shared/CONTRACT-REGISTRY-v4.9.0.json` as the authoritative index.

## 3. New artifacts

- Add one `Security Assurance Record 1.0.0` when the task risk/policy requires it. It binds exact execution record bytes using record ID and SHA-256.
- Add standalone `Completion Decision 1.0.0` for explicit Acceptance Owner provenance. Until all consumers support it, keep the embedded v4.8 completion decision readable, but do not allow verifier self-acceptance where independence is required.
- Preserve the original Execution Record 1.0.0; the new security record is supplemental and does not silently replace its schema.

## 4. Security adapter warning

The restored v4.6 TCA Intake 1.0–1.2 and Execution Record 1.1/1.2 validator are legacy format-specific. They do not validate the v4.8 Execution Record 1.0.0. For v4.9 base records, use `execution-safety/validation/validate_security_assurance.py` with a supplemental Security Assurance Record. Do not fabricate signed attestations or OS audit records.

## 5. Operational adoption

1. Pin suite version and contract versions in the consumer repository.
2. Validate the plan manifest and the complete WorkPackage/Execution/Verification contract set.
3. Validate handoff against the exact plan.
4. Perform preflight, then execute only authorized actions.
5. Produce Execution Record and Security Assurance Record as applicable.
6. Produce Verification Record from current artifacts.
7. Have the Acceptance Owner create the standalone Completion Decision.
8. Run post-execution review; close only when all mandatory work is accepted.

## 6. Requalification

Treat all v4.8 role simulations and local test outcomes as historical. Re-run required tests and agent-host campaigns for exact v4.9.0 package digest.
