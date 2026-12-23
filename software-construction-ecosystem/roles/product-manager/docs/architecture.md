# Product Manager Architecture — v1.1.0

## Logical capability structure

```text
Authorized goals + ProjectContext
          |
          v
 product-vision-and-prd  ---- ProductBrief@1.0.0 (sole writer)
          |                         |
          |                         +--- ProductBriefControlRecord@1.0.0
          v
 feature-slicing-and-batching -> ProductBatchPlan@1.0.0
          |
          +----------------------> approved ProductBrief batches

source systems -> ProductFeedbackEvidence -> feedback-and-backlog-evolution
                                      |             |
                                      |             +-> ProductBacklogItem
                                      |             +-> BacklogEvolutionRecord
                                      |             +-> ProductBriefChangeProposal --(approval)--> product-vision-and-prd
                                      |             +-> ProductOutcomeReviewRecord (post-release)

ProductBrief + acceptance criteria + evidence -> business-acceptance-and-release-signoff
                                      |             +-> BusinessAcceptanceRecord (human decision distinct)
                                      |             +-> ReleaseDecisionEvidencePackage -> external Release Authority

ProductBrief@1.0.0 -> requirements-analyst -> Requirement@2.0.0
```

## Architectural invariants

1. ProductBrief is a shared public contract and is unchanged in this release. Detailed revision/measurement/approval data lives in a role-local sidecar.
2. The product backlog is independent from published ProductBrief small batches; selected items can be considered for future product batch planning but are not delivery tickets.
3. Each skill has a single owned output family and cannot write another skill's artifact.
4. Evidence source systems own raw records and permissions; the Product Manager layer stores references and normalized metadata only.
5. Outcome follow-up is post-release product learning; business acceptance is a pre-release criteria/decision process.
6. Business acceptance does not imply quality approval or release authorization.
7. Schema checks are supplemented by semantic validation for references, state, and authority invariants.

## Profiles

The four existing Product Manager Profiles remain: product-discovery, greenfield-product, brownfield-product and feature-evolution-product. Their v1.1.0 definitions now specify skill applicability. Profile applicability is conditional and never overrides missing evidence, authority or input prerequisites.
