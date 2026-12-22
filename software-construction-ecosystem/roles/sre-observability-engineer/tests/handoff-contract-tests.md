# Handoff contract tests — SRE Observability Engineer

For every contract in `consumes.yaml`/`produces.yaml`, validate artifact ID, SemVer, owner, schema/acceptance meaning, required evidence, and consumer; name matching alone is insufficient.

1. Valid complete input: accepted only when owner, version, evidence, approval, and profile meet conditions.
2. Missing owner/version/evidence/approval: rejected or blocked according to declared rules; no unsafe execution.
3. Unsupported major version or changed semantics: blocked and referred to contract owner, not coerced.
4. Valid output: validate against `contracts/schemas/role-evidence.schema.json`; verify source revision, profile, owner, results, and limitations.
5. Failed/not-run/inconclusive result: status and evidence remain honest and traceable.
6. State machine: test requested→accepted/completed, requested→rejected, and requested→blocked; sender retains record and retry conditions.
7. Compatible optional-field change: consumer remains valid only after owner review.
8. Breaking change: tests fail until explicit new contract, compatibility policy, and migration path are approved.
9. Evidence-only route: `QG-5` owner receives evidence; this package emits no verdict or waiver.
