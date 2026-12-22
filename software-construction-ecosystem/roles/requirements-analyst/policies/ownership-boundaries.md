# Ownership Boundaries — Requirements Analyst

## Exclusive ownership

Discovers, specifies, baselines, traces, and analyzes changes to requirements without owning product policy, adjacent design artifacts, or audit verdicts. This role owns the declared outputs in `contracts/produces.yaml` and their lifecycle records only.

## Interfaces and exclusions

- Receives upstream product context and domain constraints; never becomes owner of product strategy or domain semantics.
- **Requirements role:** owns Requirement@2.0.0, RequirementsBaseline@1.0.0, RTM and requirement-change impact; not QG-1.
- **UX role:** consumes requirements/domain context and owns UX DesignArtifact; frontend engineer implements the approved design and owns production frontend code.
- Requirements never owns QG verdicts; UX never writes production implementation. Quality gates remain independent.
- Refer cross-owner changes; collaboration or review does not transfer ownership. No secondary owner may silently rewrite an artifact.
