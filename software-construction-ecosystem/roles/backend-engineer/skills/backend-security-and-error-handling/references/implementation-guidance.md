# Backend Security and Error Handling — Implementation Guidance

## Owner and source of truth
Applies approved controls. Security Engineering owns design and QG-6 owns the verdict.

Before work, verify: SecurityControlSet@1.0.0; APIContractArtifact@1.0.0; ThreatModel@1.0.0. Check authority, schema, version, applicability, evidence, and compatibility. Do not resolve conflicting upstream sources by choosing silently; capture both references and route the decision to the authoritative owner.

## Focused procedure
Implement approved authn/authz, validation, secrets and minimization controls; deny by default on unresolved identity; normalize public errors; redact sensitive diagnostics; test unauthenticated, unauthorized, malformed and failure paths.

## Verification and failure handling
Controls trace to owner-approved IDs; no secrets/internal details leak; findings go to Security Engineering and no verdict is claimed. Preserve baseline, fixtures, commands, exact versions, failures and exclusions. A schema-valid document is not proof of semantic correctness. Use synthetic/local data unless a specific human-approved context permits otherwise. On unsafe partial work, stop; recover only through an approved reversible step.
