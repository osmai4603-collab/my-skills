# Handoff and Contract Tests — Requirements Analyst

1. Validate every consumed and produced contract ID/version and referenced shared JSON Schema; unknown major or missing required field is rejected.
2. Verify semantic owner, provenance, lifecycle state, source IDs, and profile resolution, not merely filename or contract label.
3. For each output, check minimum evidence, status, traceability, and downstream owner declared in `produces.yaml`.
4. Exercise requested→accepted and accepted→completed, with stable IDs, versions, evidence, and receiver rationale.
5. Exercise rejection and verify original artifact/evidence remains unchanged, reason and correction owner are logged.
6. Exercise blocked handoff and verify decision authority and retry condition are explicit; no unsupported completion claim.
7. Remove evidence, use stale baseline, or inject conflicting profile; validation fails or blocks affected work.
8. Simulate compatible and incompatible contract change; preserve old version and require impact analysis before major-version migration.
9. Verify cross-role boundary: requirements outputs feed UX; UX DesignArtifact feeds frontend; frontend implementation remains owned by frontend engineer.
10. Verify no role/skill can issue QG verdict; recorded gate evidence is not a pass/fail judgment.

Each run records input fixture, versions, validation method, result, timestamp, and evidence reference.
