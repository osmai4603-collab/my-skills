# Architecture and Technology Review — v2.4.0

## Existing strengths

- Project-driven intake and derivation sequence is explicitly documented: Project Evidence → Project Classification → Capability Needs → System Components → Architecture Options → Technology Options → Decision & Validation.
- Project classification is multi-dimensional; the design does not reduce all projects to a single project_type or assume Backend/Frontend/Database for every project.
- Architecture concerns are separated into System, Component, Data, Integration and Deployment/Runtime levels.
- Technology selection is tied to requirements, constraints, maturity/support, skills, cost, operations, security and integration.
- Skills are selected by capability coverage and qualification status; missing specialist coverage is meant to remain explicit.

## Design-level gaps / items to confirm

1. The reviewed `SolutionCapabilityMap@1.0.0` schema represents component-level architecture and technology options, but no explicit system-level architecture decision object or first-class cross-component compatibility graph is apparent in its inspected fields. This is a schema-level observation, not proof that narrative ADRs or other artifacts do not cover them.
2. Architecture options are represented with relatively generic fields; level/scope/type/decision criteria/evidence may need a companion artifact or contract extension.
3. Technology options need enough structured data to validate versions, lifecycle/support, licensing, runtime requirements, security posture and compatibility. These fields may exist in linked TechnologyDecisionRecord artifacts; the plan first inventories them before proposing a change.
4. The L1 runs were strong in resisting forced technology choices, but did not consistently produce structured JSON or precise skill IDs/versions.
5. The whole-system plus per-component co-evaluation needs an explicit compatibility pass, not independent component decisions only.

## Target approach

Preserve existing ProjectDiscoveryRecord and SolutionCapabilityMap where sufficient. Choose between a linked/companion contract, ADR-based normalized records, or a MAJOR contract revision only after consumer impact analysis and SemVer review. Do not assume the option in advance.
