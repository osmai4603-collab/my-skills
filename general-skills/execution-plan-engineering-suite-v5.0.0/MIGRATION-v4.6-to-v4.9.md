# Migration Guide — v4.6.0 to v4.9.0

## 1. Legacy format preservation

v4.6.0 used TCA-SPEC-001 1.0.0, TCA Execution Intake 1.2.0, Plan Manifest 2.2.0, WorkPackage 1.2.0, Execution Contract 1.1.0 and Execution Record 1.2.0. These assets and their validator path are retained as compatibility materials only. v4.9.0's current planning contracts follow the v4.8 line and are not field-compatible by implication.

## 2. Do not relabel schemas

Do not relabel v4.6 WorkPackage 1.2.0 or Execution Contract 1.1.0 as the current v4.9 contract. Keep the legacy schema in `execution-plan-engineering/legacy-contracts/v4.6.0/schemas/`. Historical records remain readable using their matching legacy validators.

## 3. Security control migration

The following controls were restored in v4.9:

- segment-aware path matching and symlink rejection;
- stable Action IDs and action-execution identity;
- typed protected resources and operation allow-list;
- approval attestations signed with Ed25519 and a trust store outside the repository;
- output/change path and digest binding;
- workspace attestation and filesystem-write audit validation.

For new v4.9 records, these are represented by Security Assurance Record 1.0.0. The legacy TCA validator remains available only when input contracts/records are genuinely in the v4.6 schema family.

## 4. Migration procedure

1. Identify the actual schema versions for each plan, contract and record; do not infer from package version.
2. Validate legacy documents against legacy schemas first.
3. Create a new v4.9 plan/contracts set using the current v4.9 templates and registry.
4. Map requirement, WorkPackage and acceptance identities explicitly; record any unmappable field as a migration issue.
5. Generate new execution and verification records for new work. Do not rewrite historical execution records.
6. Verify security attestation trust and issuer governance outside the project repository before requiring HIGH Assurance.
7. Run both functional and security regression suites before adopting the new package.
