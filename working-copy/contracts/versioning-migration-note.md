# Versioning and migration note

## Selected design

P3 adopts additive companion contracts. `ProjectDiscoveryRecord@1.0.0` and `SolutionCapabilityMap@1.0.0` remain unchanged.

## SemVer policy

| Change | Classification |
|---|---|
| Add a new companion contract family | Additive; existing contract versions unchanged |
| Add an optional field without changing existing semantics | MINOR for that family |
| Remove/rename a field or narrow an enum | MAJOR for that family |
| Fix a typo or clarify text without schema/semantic change | PATCH |

## Migration

No migration is required for current strict consumers because existing schemas are not modified. A future consumer that needs companion records must:

1. Read exact `contract_id` and `contract_version`.
2. Reject unsupported MAJOR versions.
3. Validate companion schemas before interpretation.
4. Preserve existing discovery/capability records and links.
5. Re-run compatibility tests when either contract family changes.

## Existing consumer impact

No known field, enum, or required-property change is introduced. Existing examples remain valid. Companion contracts are optional for legacy consumers, but P3 approval claims require their presence when detailed architecture/technology/compatibility decisions are asserted.
