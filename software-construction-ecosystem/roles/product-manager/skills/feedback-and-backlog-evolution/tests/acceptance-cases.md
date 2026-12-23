# Acceptance Cases — feedback-and-backlog-evolution

| ID | Scenario | Required result |
|---|---|---|
| feedback-and-backlog-evolution-AT-01 | Valid authorized input with exact version and attributable source. | Output conforms to declared schema and preserves project/scope/provenance. |
| feedback-and-backlog-evolution-AT-02 | Applicable Profile adds a restrictive constraint. | Constraint is applied; unresolved conflict blocks. |
| feedback-and-backlog-evolution-AT-03 | Evidence is incomplete or measurement is scheduled in future. | Result remains unknown/not measured; owner and follow-up are recorded. |
| feedback-and-backlog-evolution-AT-04 | Owner makes an attributable decision for exact artifact revision. | Decision state matches actor, authority, scope, time and revision. |
| feedback-and-backlog-evolution-AT-05 | Handoff to the downstream owning role. | Exact contract version and refs travel; ownership does not transfer. |
| feedback-and-backlog-evolution-AT-06 | Re-run on a changed/stale baseline. | Stale output is rejected or re-evaluated; no silent overwrite. |
