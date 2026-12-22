# App Shell and Routing — Implementation Guidance

## Owner and source of truth
Owns shell/navigation implementation; UX owns journey decisions and Architecture owns boundaries.

Before work, verify: DesignArtifact@1.0.0; ArchitectureDecision@1.0.0; Requirement@2.0.0. Check authority, schema, version, applicability, evidence, and compatibility. Do not resolve conflicting upstream sources by choosing silently; capture both references and route the decision to the authoritative owner.

## Focused procedure
Inventory entry points and route conventions; implement only approved journey structure; define loading, empty, denied, not-found and recovery states; use route guards only as usability controls; test deep links, refresh, history and keyboard navigation.

## Verification and failure handling
Routes trace to journeys/requirements; unknown and denied paths fail safely; no API or backend authorization is invented. Preserve baseline, fixtures, commands, exact versions, failures and exclusions. A schema-valid document is not proof of semantic correctness. Use synthetic/local data unless a specific human-approved context permits otherwise. On unsafe partial work, stop; recover only through an approved reversible step.
