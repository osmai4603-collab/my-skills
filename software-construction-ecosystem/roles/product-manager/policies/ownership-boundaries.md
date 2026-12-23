# Product Manager Ownership Boundaries — v1.1.0

## Primary responsibility

Product Manager owns product intent: **what** value should be created and **why**. Technical design, formal requirements, implementation, independent verification and release authority remain with their designated roles.

## Artifact ownership matrix

| Artifact / decision | Sole primary owner | Product Manager role boundary |
|---|---|---|
| ProductBrief@1.0.0 | `product-vision-and-prd` | Sole writer/publisher through its controlled revision process. |
| ProductBriefControlRecord@1.0.0 | `product-vision-and-prd` | Role-local revision, measurement and approval-provenance sidecar; does not alter shared ProductBrief. |
| ProductBatchPlan@1.0.0 | `feature-slicing-and-batching` | Owns product-level Feature/Slice/Batch decomposition; not engineering schedule or task plan. |
| ProductBacklogItem@1.0.0 / BacklogEvolutionRecord@1.0.0 | `feedback-and-backlog-evolution` | Owns role-local Product Backlog; not ProductBrief batches or execution tickets. |
| ProductFeedbackEvidence@1.0.0 | Evidence source owns raw source data; Feedback skill owns normalization record | Uses authorized references; does not take ownership of source payload, access or retention. |
| ProductBriefChangeProposal@1.0.0 | `feedback-and-backlog-evolution` proposes; `product-vision-and-prd` applies | Proposal never writes ProductBrief. |
| ProductOutcomeReviewRecord@1.0.0 | `feedback-and-backlog-evolution` | Owns post-release product outcome follow-up; not pre-release business acceptance. |
| BusinessAcceptanceRecord@1.0.0 | `business-acceptance-and-release-signoff` | Assesses criteria and prepares recommendation; authorized human owns decision. |
| ReleaseDecisionEvidencePackage@1.0.0 | `business-acceptance-and-release-signoff` (compilation only) | Aggregates source references; Release Authority owns authorization. |
| Requirement records | `requirements-analyst` | ProductBrief is the input; PM does not author or own Requirement. |
| Technical architecture / feasibility | Architecture and engineering owners | PM records product need and referrals; no feasibility claim without owner evidence. |
| Quality verdict / security approval / operational readiness | Independent control owners | PM may supply evidence references but cannot certify or issue verdict. |
| Release Authorization | Authorized Release Authority | PM compiles references only; no implied or automatic transition. |

## Change control

1. Exactly one writer owns each published artifact.
2. Every approved change is scoped to an artifact ID and revision and carries decision authority, source reference and timestamp.
3. Proposals and recommendations are not approvals. Silence is not approval.
4. Backlog state, batch state, delivery state, business acceptance, verification and release state remain separate.
5. Shared contract changes require a separate contract version/change-impact process; this package does not modify ProductBrief@1.0.0.
