# Requirements Baseline & Change Management

**Owner:** `software-construction.system-requirements-engineer` · **Version:** `1.0.0`

## Baseline lifecycle

`draft → in_review → approved → superseded → retired`

- `draft`: prepared, incomplete or not yet submitted for review.
- `in_review`: submitted to designated owners/stakeholders; changes may be requested.
- `approved`: approval evidence exists for the exact baseline version and scope.
- `superseded`: replaced by a later baseline; retain historical identifiers and references.
- `retired`: no longer maintained for new work; preserve history for audit/compatibility.

`baselined` is an event/state of inclusion in a versioned baseline; it does not mean approved. A baseline may be proposed and versioned while awaiting approval, but must not be presented as an approved baseline.

## Change request minimum

- Change request ID, requestor role, date and source reference.
- Target baseline ID/version and affected requirement IDs.
- Change type: add, modify, split, merge, defer, reject, retire or clarify.
- Business rationale and evidence.
- Proposed before/after statements and acceptance changes.
- Priority/quality target changes and decision owner.
- Impact assessment across dependent requirements, business rules, stakeholders, domain model, architecture, UX, API, data, security, tests, operations, training and migration.
- Risks, assumptions, open questions, approvals and validation plan.

## Stable identifier and revision policy

- Keep a requirement ID when the underlying obligation remains materially continuous; increment `revision` and record the change.
- Create a new ID when meaning/ownership/outcome changes so much that the old identity would be misleading, or when a compound requirement is split into independent obligations.
- When splitting/merging, preserve `supersedes` / `superseded_by` and related links.
- Never reuse a retired ID. Keep prior revisions and baseline versions immutable.
- Do not overwrite an approved baseline in place. Publish a new version after required review/approval.

## Impact analysis

For each change, classify affected links as `direct`, `indirect`, `potential` or `not_applicable` and state why. Review:

1. Parent need, source, stakeholders and business rule.
2. Related and dependent requirements.
3. Domain model, architecture decisions and solution constraints.
4. User journeys, UX states, API/interface and data contracts.
5. Security/privacy controls, compliance evidence and operations/SLOs.
6. Acceptance criteria, test cases, test data, automation and coverage.
7. Migration, backward compatibility, release and training materials.

A missing downstream artifact is an open gap, not an assumed no-impact result.

## Approval and concurrency

- Require approval from the designated owner for changes affecting approved scope, business policy, priority, regulatory interpretation or quality targets.
- Approval is tied to baseline ID/version, change ID, scope, approver role and date.
- Detect stale baseline versions before update. If another change has altered the baseline, re-run impact analysis against the current version.
- Keep the prior approved baseline intact when approval is missing or impact cannot be assessed.

## Recovery and audit trail

For a failed baseline update, restore the last known published version and mark the attempted version/change as failed or cancelled; do not delete the failed record. Verify that source refs, requirement IDs, approvals and RTM links remain intact. This workflow governs specification artifacts only; implementation changes use the appropriate ChangeSet contract and implementation owner.
