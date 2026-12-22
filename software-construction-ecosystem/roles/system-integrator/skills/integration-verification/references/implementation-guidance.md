# Integration Verification — Implementation Guidance

## Owner and source of truth
Owns integration scenario implementation/evidence; QE defines strategy and audit gates retain verdicts.

Before work, verify: BackendImplementation@1.0.0; FrontendImplementation@1.0.0; APIContractArtifact@1.0.0; IntegrationTopology@1.0.0. Check authority, schema, version, applicability, evidence, and compatibility. Do not resolve conflicting upstream sources by choosing silently; capture both references and route the decision to the authoritative owner.

## Focused procedure
Trace scenarios to requirements and contract versions; isolate local/mocked/approved environment; exercise compatibility, sequencing, timeout, retry, partial failure and recovery; record setup/commands/results/limits; route defect to component owner without editing its internals.

## Verification and failure handling
Results are reproducible or exploratory-labeled; versions/environment are exact; evidence is not a QG verdict. Preserve baseline, fixtures, commands, exact versions, failures and exclusions. A schema-valid document is not proof of semantic correctness. Use synthetic/local data unless a specific human-approved context permits otherwise. On unsafe partial work, stop; recover only through an approved reversible step.
