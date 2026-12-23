# Product Manager Handoffs

Use one record per transfer and preserve the ProductBrief version, owner-goal provenance, profile resolution, evidence, and disposition. A transfer never transfers ownership of the ProductBrief or grants authority to issue a verdict.

## ProductBrief to requirements-analyst

- **Handoff ID:** `<unique-id>`
- **Status:** `requested` / `accepted` / `rejected` / `blocked` / `completed`
- **Sent by / role:** `<sender> / product-manager`
- **Sent to / role:** `requirements-analyst`
- **Reason and requested outcome:** Elaborate the approved product intent into formal, traceable requirements.
- **Input and contract:** `software-construction.ProductBrief@1.0.0` plus accepted `ProjectContext@1.0.0`.
- **Downstream contract:** `software-construction.Requirement@2.0.0` (owned and authored by requirements-analyst).
- **Evidence and provenance:** `<goal references, source_refs, schema-validation result, approvals, timestamps>`
- **Applicable profiles and scope:** `<resolved profile IDs/versions, project and batch scope>`
- **Open questions / acceptance criteria:** `<explicit questions and expected analyst disposition>`
- **Decision, exception, or escalation owner:** `<authorized owner>`
- **Acceptance/rejection/blocker rationale:** `<receiver response>`
- **Next action and retry/recovery conditions:** `<explicit action or none>`

## UX collaboration

When requested, share the same versioned ProductBrief with `ux-ui-designer` for user journeys or early experience exploration. Record the collaboration as a separate handoff; UX artifacts remain owned by that role. Do not silently fork or change the approved product intent.

## State handling

- `requested`: sender has submitted the referenced artifact and awaits disposition.
- `accepted`: receiver confirms sufficient scope, inputs, and evidence to proceed.
- `rejected`: retain the original package and rationale; correct only within authority and resubmit as a new traceable revision.
- `blocked`: preserve context and name the decision owner; do not claim completion.
- `completed`: record accepted result and final evidence; this state is not an audit verdict or a release authorization.

## v1.1.0 skill-to-skill handoffs

- `feature-slicing-and-batching` returns `ProductBatchPlan@1.0.0` to `product-vision-and-prd`; proposed batches are not published or approved until the ProductBrief owner records the decision.
- `feedback-and-backlog-evolution` sends `ProductBriefChangeProposal@1.0.0` to `product-vision-and-prd`; only that skill applies an authorized change as a new revision.
- `feedback-and-backlog-evolution` creates `ProductOutcomeReviewRecord@1.0.0` for post-release measurement; Business Acceptance does not own or replace this follow-up.
- `business-acceptance-and-release-signoff` sends `BusinessAcceptanceRecord@1.0.0` and a reference-only `ReleaseDecisionEvidencePackage@1.0.0` to the respective authorized business/release decision owners. No handoff implies release approval.
