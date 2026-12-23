# Product Manager Handoff Contract Tests — v1.1.0

1. Validate ProductBrief against the unchanged shared `contracts/json-schema/product-brief.schema.json`; require exact ID/version/producer and preserve its public compatibility.
2. Validate ProductBriefControlRecord; when ProductBrief status is `approved`, the control sidecar must match `brief_id`, contract version and revision and include attributable authorized approval evidence.
3. Verify requirements-analyst consumes only the canonical `software-construction.ProductBrief@1.0.0` contract with fields defined by the actual schema; no legacy alias may silently shadow it.
4. Validate ProductBatchPlan and semantically check unique IDs, feature/slice/batch references, dependency endpoints, no cycles and technical owner evidence.
5. Validate ProductFeedbackEvidence and ProductBacklogItem; source owner/authorization/retention and backlog lifecycle are explicit.
6. Validate ProductBriefChangeProposal; approved-for-application requires a decision reference and the target revision must be current.
7. Validate ProductOutcomeReviewRecord independently of BusinessAcceptanceRecord; not_measured cannot imply a positive outcome.
8. Validate BusinessAcceptanceRecord; mandatory criterion evidence and evaluation status govern recommendation; human approval requires actor, authority, scope and time.
9. Validate ReleaseDecisionEvidencePackage; evidence remains attributed to source roles and package assembly does not issue release authorization.
10. Rejected, blocked or stale handoffs preserve the source artifact, revision, evidence refs and rationale.
