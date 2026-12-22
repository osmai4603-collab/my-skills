# Responsive and Accessibility Implementation — Implementation Guidance

## Owner and source of truth
Owns implementation, not independent accessibility certification or QG verdict.

Before work, verify: DesignArtifact@1.0.0; Requirement@2.0.0; SecurityControlSet@1.0.0. Check authority, schema, version, applicability, evidence, and compatibility. Do not resolve conflicting upstream sources by choosing silently; capture both references and route the decision to the authoritative owner.

## Focused procedure
Resolve viewport, zoom, input modality, language/RTL and target; implement semantic structure, logical focus and status announcements; prevent clipping; respect reduced motion and approved contrast; run automated and scripted keyboard checks.

## Verification and failure handling
Critical flows work under declared keyboard/accessibility expectations; findings and tool limits are recorded; no target is invented. Preserve baseline, fixtures, commands, exact versions, failures and exclusions. A schema-valid document is not proof of semantic correctness. Use synthetic/local data unless a specific human-approved context permits otherwise. On unsafe partial work, stop; recover only through an approved reversible step.
