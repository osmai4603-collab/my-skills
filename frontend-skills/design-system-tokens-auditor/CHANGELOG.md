# Changelog

## 2.0.0 — 2026-12-18

### Added

- Scope profile, file coverage register, category inventory, token dependency analysis workflow.
- Direct-value exception taxonomy and quantitative metrics with explicit denominators.
- Expanded token-category checklist and platform discovery guide.
- Context/theme parity matrix and acceptance gates.
- Machine-readable finding schema and report template.
- Dependency-free static candidate scanner and unit tests.

### Changed

- DTCG is accurately described as a Design Tokens Community Group specification, not a W3C Standard.
- Primitive/Semantic layering is treated as an architectural pattern, not a DTCG conformance requirement.
- Hardcoded values are candidates until project policy and context confirm a violation.
- Light/Dark parity is conditional on scope and semantic role coverage; inversion/one-to-one matching is not required.
- Severity, priority, confidence, evidence type and audit status are separate concepts.

### Fixed

- Removed universal 4px grid and Elevation 0..5 assumptions.
- Clarified that visual runtime verification cannot be claimed from static source analysis alone.
- Added explicit handling for generated, vendor, test, asset and platform/system values.
