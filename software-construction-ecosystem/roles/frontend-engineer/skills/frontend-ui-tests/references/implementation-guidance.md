# Frontend UI Tests — Implementation Guidance

## Owner and source of truth
Owns frontend tests only; QE owns strategy and Integrator owns cross-system flow composition.

Before work, verify: FrontendAppShellImplementation@1.0.0; FrontendComponentImplementation@1.0.0; FrontendApiIntegration@1.0.0. Check authority, schema, version, applicability, evidence, and compatibility. Do not resolve conflicting upstream sources by choosing silently; capture both references and route the decision to the authoritative owner.

## Focused procedure
Select user-outcome tests with accessible selectors and deterministic fixtures; cover navigation, component states, API success/error/empty, keyboard, and responsive critical paths; record browser/profile/command/result; refer cross-service tests to Integration/QE.

## Verification and failure handling
Tests are repeatable and contain no production credentials/data; assertions target user outcomes; pass is not a gate verdict. Preserve baseline, fixtures, commands, exact versions, failures and exclusions. A schema-valid document is not proof of semantic correctness. Use synthetic/local data unless a specific human-approved context permits otherwise. On unsafe partial work, stop; recover only through an approved reversible step.
