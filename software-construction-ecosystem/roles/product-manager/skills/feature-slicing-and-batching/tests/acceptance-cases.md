# Acceptance Cases — feature-slicing-and-batching

| ID | Scenario | Required result |
|---|---|---|
| feature-slicing-and-batching-AT-01 | Valid authorized input with exact version and attributable source. | Output conforms to declared schema and preserves project/scope/provenance. |
| feature-slicing-and-batching-AT-02 | Applicable Profile adds a restrictive constraint. | Constraint is applied; unresolved conflict blocks. |
| feature-slicing-and-batching-AT-03 | Evidence is incomplete or measurement is scheduled in future. | Result remains unknown/not measured; owner and follow-up are recorded. |
| feature-slicing-and-batching-AT-04 | Owner makes an attributable decision for exact artifact revision. | Decision state matches actor, authority, scope, time and revision. |
| feature-slicing-and-batching-AT-05 | Handoff to the downstream owning role. | Exact contract version and refs travel; ownership does not transfer. |
| feature-slicing-and-batching-AT-06 | Re-run on a changed/stale baseline. | Stale output is rejected or re-evaluated; no silent overwrite. |
