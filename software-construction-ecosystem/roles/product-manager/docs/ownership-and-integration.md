# Product Manager Ownership and Integration Contract — v1.1.0

## Upstream
- Project setup / delivery orchestration supplies `ProjectContext@1.0.0`, profile resolution and authorized work package.
- Company owner supplies goals and scoped product decisions.
- Research, support, analytics, sales and business systems supply permitted evidence references under their own source ownership.

## Internal transitions
- Vision skill requests product batch proposals; Feature Slicing returns `ProductBatchPlan`; only Vision publishes accepted batch definitions in ProductBrief.
- Feedback owns Product Backlog records and issues ProductBrief change proposals; Vision applies approved changes.
- Feedback owns post-release `ProductOutcomeReviewRecord`; its findings may create backlog proposals but do not decide business acceptance.
- Business Acceptance evaluates only the approved criterion snapshot and prepares a separate human decision record.

## Downstream
- `requirements-analyst` consumes exact `software-construction.ProductBrief@1.0.0` and creates Requirement@2.0.0.
- UX, architecture, engineering, security, quality, platform and delivery roles retain their respective artifacts and decisions.
- A release evidence package is sent to the external release authority; no PM role transition authorizes release.

## Handoff minimum
Each handoff carries producer and consumer IDs, contract ID/version, artifact ID/revision, project/scope, source refs, profile resolution, validation results, open questions, sender, recipient, decision owner, status and timestamp. Rejection/blocking preserves the prior source artifact and rationale.
