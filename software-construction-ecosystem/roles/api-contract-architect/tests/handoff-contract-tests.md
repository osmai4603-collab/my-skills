# Handoff and Contract Tests — API Contract Architect

For each case capture artifact IDs / versions, input and output schema checks, profile record, provenance, reviewer, and observable result.

1. **Input acceptance:** A schema-valid, exact-version input from its declared owner with required fields and resolved profile is accepted; record accepted fields and sources.
2. **Input rejection:** Missing required field, malformed schema, wrong version, wrong owner, or out-of-scope content is rejected with the failing condition and no downstream design claim.
3. **Blocked inputs:** Missing approval, draft / unknown profile, unresolved ownership, conflicting invariants, or absent evidence sets `blocked`; retain the original package and identify resolver.
4. **Output conformance:** Every output in `contracts/produces.yaml` maps to exactly one indexed skill and declared schema; owner, artifact version, lifecycle, minimum evidence, and consumer paths are present.
5. **Accepted handoff:** Receiver accepts only the stated output version and scope; sender records the receiver response and continues to retain the transfer record.
6. **Rejected handoff:** Receiver rationale is preserved; original evidence is not overwritten; a resubmission links changed version and correction.
7. **Blocked handoff:** Missing decision / profile / evidence keeps state blocked with escalation owner, next action, and retry condition; no false completion.
8. **Completed handoff:** Completion records accepted result and evidence, but does not claim implementation, verification, deployment, or QG verdict.
9. **Profile conflict:** Contradictory dimensions produce a blocked resolution record; no profile silently overrides project or organizational constraints.
10. **Compatibility:** A compatible additive change records consumer impact and validation; a breaking semantic / removal change requires explicit version, affected consumers, migration window, approval, and expected removal release.

Reject a package if acceptance depends on matching names alone, if a required schema / field / state is absent, if provenance is lost, or if the handoff transfers authority implicitly.
