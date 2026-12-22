# Brownfield SOP — Requirements Analyst

1. Discover current behavior, artifacts, owner, contracts, baseline and provenance before proposing edits.
2. Record a read-only baseline snapshot and distinguish confirmed state from inferred legacy behavior.
3. Obtain a bounded change request; map compatibility constraints, external consumers, and artifacts that must remain unchanged.
4. Compare proposed work against baseline and analyze impact; add regression/acceptance checks before changing an approved specification.
5. Make only scoped changes; preserve stable IDs and old versions, record actual deltas, and do not overwrite user work.
6. Validate schema, semantic links, profile applicability, and affected-consumer handoffs; separate artifact status from validation status.

**Completion:** traceable change set, impact record, preservation of unaffected contracts, and acknowledged handoffs. **Recovery:** restore the last approved baseline only with authorization; otherwise stop and escalate.
