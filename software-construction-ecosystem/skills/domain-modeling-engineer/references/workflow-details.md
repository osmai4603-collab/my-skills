# Domain Modeling Workflow Details

## الأدلة and source handling

Start from approved requirements, business policies, process examples, domain documents and domain-owner interviews. Register each source and each material claim. Distinguish intended business rule from observed implementation.

## Modeling sequence

1. Frame scope, stakeholders, outcomes and exclusions.
2. Resolve context profiles.
3. Register sources and conflicts.
4. Build glossary before detailed entity modeling.
5. Use EventStorming/process analysis when it adds discovery value.
6. Classify domain/subdomains.
7. Propose Bounded Contexts using language, model, rules, ownership and change boundaries.
8. Map relationships and translation responsibilities.
9. Identify concepts, behavior, lifecycle and invariants.
10. Propose Aggregate boundaries only after testing true consistency requirements.
11. Record commands, events, policies, services and state transitions.
12. Walk through normal, alternative, failure and relevant concurrency scenarios.
13. Validate with domain owners; record unresolved decisions.
14. Package, contract-check and hand off.

## Validation prompts

- Does each term have one meaning inside its context?
- Are context boundaries based on semantic evidence?
- Does each Aggregate protect a real invariant?
- Are cross-context dependencies and ownership explicit?
- Are observed and intended behaviors distinguished?
- Are assumptions and contradictions visible?
- Is DDD depth proportionate to complexity?
