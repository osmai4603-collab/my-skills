# UI Components and Design Tokens — Implementation Guidance

## Owner and source of truth
Owns UI component realization, not design-system governance or authoritative visual decisions.

Before work, verify: DesignArtifact@1.0.0; ArchitectureDecision@1.0.0. Check authority, schema, version, applicability, evidence, and compatibility. Do not resolve conflicting upstream sources by choosing silently; capture both references and route the decision to the authoritative owner.

## Focused procedure
Resolve approved tokens, variants and interaction states; implement explicit component APIs; use semantic elements and accessible names/focus; handle validation/disabled/loading/error states; test variants and keyboard behavior.

## Verification and failure handling
No unapproved token/design decision is presented as authoritative; component states match source artifact and remain presentation-focused. Preserve baseline, fixtures, commands, exact versions, failures and exclusions. A schema-valid document is not proof of semantic correctness. Use synthetic/local data unless a specific human-approved context permits otherwise. On unsafe partial work, stop; recover only through an approved reversible step.
