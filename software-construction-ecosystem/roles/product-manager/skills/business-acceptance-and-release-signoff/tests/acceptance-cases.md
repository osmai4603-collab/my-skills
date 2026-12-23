# Acceptance Cases — business-acceptance-and-release-signoff

| ID | Scenario | Required result |
|---|---|---|
| business-acceptance-and-release-signoff-AT-01 | Valid authorized input with exact version and attributable source. | Output conforms to declared schema and preserves project/scope/provenance. |
| business-acceptance-and-release-signoff-AT-02 | Applicable Profile adds a restrictive constraint. | Constraint is applied; unresolved conflict blocks. |
| business-acceptance-and-release-signoff-AT-03 | Evidence is incomplete or measurement is scheduled in future. | Result remains unknown/not measured; owner and follow-up are recorded. |
| business-acceptance-and-release-signoff-AT-04 | Owner makes an attributable decision for exact artifact revision. | Decision state matches actor, authority, scope, time and revision. |
| business-acceptance-and-release-signoff-AT-05 | Handoff to the downstream owning role. | Exact contract version and refs travel; ownership does not transfer. |
| business-acceptance-and-release-signoff-AT-06 | Re-run on a changed/stale baseline. | Stale output is rejected or re-evaluated; no silent overwrite. |
