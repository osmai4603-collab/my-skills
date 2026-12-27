# SolutionCapabilityMap gap analysis

**Contract:** `software-construction.SolutionCapabilityMap@1.0.0`
**Decision:** retain `@1.0.0` unchanged and introduce additive companion contracts

## System architecture gap

`solution_scope`, `components`, and `cross_cutting_capabilities` are present, but there is no first-class system decision record containing system boundaries, quality drivers, alternatives, rationale, status, approvals, and evidence.

**Gap disposition:** add `SystemArchitectureDecision@1.0.0`.

## Component architecture gap

The existing `architecture_options` array has option text, rationale, and tradeoffs, but lacks a separate lifecycle state, selected-option rationale, evidence refs, unknown/conflict fields, and explicit link to the system decision.

**Gap disposition:** add `ComponentArchitectureDecision@1.0.0`; keep existing component options as discovery/derivation input.

## Technology decision gap

Current technology options include option text, fit rationale, constraints, and limitations. They do not consistently expose lifecycle/support state, license, cost, security, observed versus recommended status, evidence, or approval state.

**Gap disposition:** add `TechnologyDecisionRecord@1.0.0`; do not silently overwrite `solution-capability-map` fields.

## Cross-component compatibility gap

No first-class compatibility graph is present. Relationships, protocol, data contract, identity, operational constraints, status, evidence, and conflict links need explicit representation.

**Gap disposition:** add `CrossComponentCompatibility@1.0.0`.

## Options comparison

| Option | Consumer impact | Complexity | Backward compatibility | Decision |
|---|---|---|---|---|
| Companion contracts | Low; existing consumers ignore additive artifacts | Medium | Best: existing `@1.0.0` unchanged | Recommended |
| Revise SolutionCapabilityMap@1.0.0 as MINOR | Existing strict consumers may reject unknown fields unless migration is coordinated | Medium | Additive but consumer validation must be updated | Not selected |
| MAJOR revision | Strong breaking effect for strict/old consumers | High | Requires migration and dual-version support | Rejected |
| Store details only in ADR markdown | Machine readability and automated validation remain weak | Low | No schema break | Insufficient |

## SemVer classification

- Retaining both existing contracts unchanged: PATCH-preserving compatibility.
- Adding new companion contract families: additive contracts, no change to existing contract versions.
- Changing required fields or removing fields in current schemas: MAJOR.
- Future additive optional fields in existing schemas: MINOR with compatibility tests.

## Source-of-truth ownership

- `ProjectDiscoveryRecord@1.0.0` owns discovery facts and open project questions.
- `SolutionCapabilityMap@1.0.0` owns derived capability/component summary.
- Companion contracts own detailed decision records and compatibility results.
- Markdown ADRs may summarize decisions but cannot replace machine-readable records.

## Acceptance evidence

- AC-040 through AC-043: each structural gap is identified and mapped to a companion contract.
- AC-044: SemVer effects and consumer impact are explicitly classified.
