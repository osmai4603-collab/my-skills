# Product Manager Architecture Decision Records — v1.1.0

## PM-ADR-001 — Product Backlog is independent of ProductBrief batches
**Status:** Accepted for this Draft package. **Decision:** `ProductBacklogItem@1.0.0` is a role-local independent entity; ProductBrief `small_batches` represent selected batch definitions only. **Reason:** They have different lifecycles and selection semantics. **Consequence:** Maintain stable references between backlog items and batches without embedding all backlog items in ProductBrief.

## PM-ADR-002 — ProductFeedbackEvidence remains role-local
**Status:** Accepted for this Draft package. **Decision:** Normalize authorized source evidence into `ProductFeedbackEvidence@1.0.0` locally. **Reason:** Interview, analytics, support, survey and sales evidence have different source semantics, privacy and ownership. **Consequence:** Promote to a shared contract only when independent roles demonstrate recurring interoperability needs; keep source payload and access with source owners.

## PM-ADR-003 — ProductBrief has one writer
**Status:** Accepted for this Draft package. **Decision:** `product-vision-and-prd` alone publishes and revises ProductBrief; Feedback produces `ProductBriefChangeProposal`. **Reason:** Prevent concurrent writers and scope drift. **Consequence:** Every accepted proposal is applied through a new ProductBrief revision and matching control record.

## PM-ADR-004 — Outcome follow-up is separate from business acceptance
**Status:** Accepted for this Draft package. **Decision:** Feedback owns `ProductOutcomeReviewRecord`; Business Acceptance owns criterion evaluations and authorized business decision evidence. **Reason:** Post-release value realization and pre-release acceptance answer different questions. **Consequence:** Separate records, owners, timing and workflows.

## PM-ADR-005 — Release evidence package is reference-only
**Status:** Accepted for this Draft package. **Decision:** Business Acceptance skill compiles business/technical/security/operational references but never owns ReleaseAuthorizationDecision. **Reason:** Preserve independence and avoid implied certification. **Consequence:** External Release Authority remains the only authorizer.

## PM-ADR-006 — Product Manager adds local semantic validation
**Status:** Accepted for this Draft package. **Decision:** Validate ID uniqueness, cross-reference integrity, state transitions, evidence sufficiency and ownership beyond JSON Schema. **Reason:** JSON Schema cannot express all cross-record graph and authority rules. **Consequence:** Both schema and semantic tests are required before handoff.
