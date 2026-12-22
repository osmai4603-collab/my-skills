# Business Acceptance Guide

## Separate decisions

- **Business acceptance:** the authorized business stakeholder decides whether observed product behavior/outcomes meet agreed product criteria.
- **Technical verification:** quality/engineering roles provide evidence that their defined checks ran and report results.
- **Operational readiness:** platform/operations owners assess operational controls and readiness.
- **Security assurance:** the authorized security role reports its findings and decisions.
- **Release authorization:** the designated release authority decides whether a release may proceed.

One does not imply another. A product manager may organize evidence and ask for a decision but cannot impersonate any evidence owner or approver.

## Criterion mapping

For every criterion, capture the exact ProductBrief/batch source, evidence reference and owner, observation period, relevant user segment, limitations, and result. Use `not_measured` when evidence is missing; use `blocked` when a decision cannot be made safely.

## Decision quality

Make consequences and residual risks explicit. Record the approver's identity/authority, decision, timestamp, scope, and conditions. A rejection or deferral retains its rationale and follow-up trigger. Never backdate, infer approval from silence, or represent a recommendation as a decision.
