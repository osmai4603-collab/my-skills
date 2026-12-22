---
name: business-acceptance-and-release-signoff
description: "Use when mapping business acceptance expectations to observable evidence and preparing a release-signoff recommendation for the authorized human."
---

# Business Acceptance and Release Signoff

## Purpose and ownership

Prepare business acceptance criteria and a traceable acceptance evidence record against an approved ProductBrief. This skill supports an authorized business decision; it does **not** issue an independent quality verdict, certify technical verification, authorize production release, or claim signoff on behalf of a human.

- **Primary archetype:** Design / Specification.
- **Standard:** `SKL-STD-001 v1.2.0`; role authority is defined in `../../ROLE.yaml`.

## Applicability and inputs

Use when a product batch is proposed for business acceptance or release decision. Require:

- Approved ProductBrief and the exact batch/version being considered.
- Observable success criteria and relevant owner-approved business constraints.
- Evidence from the roles that own implementation, verification, operations, and security where applicable.
- Named authorized business approver and release decision authority.

Missing technical/quality evidence is not a product acceptance result. Mark unknowns and refer them to evidence owners.

## Procedure

1. Confirm that the ProductBrief and target batch are the currently approved versions; identify scope and intended users.
2. Map each business success criterion to evidence, source, time, cohort, limitations, and accountable evidence owner.
3. Distinguish `met`, `not_met`, `not_measured`, and `blocked`; do not convert incomplete evidence to pass.
4. Check user/business outcome evidence, exclusions, known limitations, operational constraints, and outstanding product risks.
5. Summarize the business decision options and consequences; obtain decision from the named authorized approver.
6. Record business acceptance as requested/accepted/rejected/blocked with attribution. Keep release authorization separate and refer it to the authorized release owner.
7. Preserve the record and communicate any unmet criterion, residual risk, or follow-up action.

## Output and evidence

- **Role-local working artifact:** `BusinessAcceptanceRecord@1.0.0`, using `templates/business-acceptance-record.md`.
- **Evidence:** ProductBrief/batch versions, acceptance criterion mapping, result and source, evidence owner, limitations, approval decision, approver, and timestamp.
- The record is not a QG verdict, test report, security approval, or deployment authorization.

## Quality checks

- Criteria are copied from approved product intent or an explicitly approved change.
- Every result links to evidence; unknown or unverified items remain visible.
- Business acceptance, technical verification, operational readiness, and release authorization remain distinct.
- Only the authorized human can approve business acceptance or release signoff.

## Failure and referral

Block if no authorized approver exists, evidence is missing or contradictory, scope/version differs, or the requester asks this skill to attest to another role's work. Route evidence gaps to their owners and release decisions to the authorized human.

## References and checks

- `references/business-acceptance-guide.md`
- `templates/business-acceptance-record.md`
- `../../contracts/handoffs.md`
- Package tests: `../../tests/acceptance-tests.md`, `../../tests/evaluation-rubric.md`
