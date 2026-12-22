# Handoffs — Requirements Analyst

Create one record per transfer using the fields below. Keep the sender responsible for tracking its disposition.

## Receivers and acceptance conditions

- **Requirement@2.0.0:** receiver(s) ux-ui-designer, solution-architect, quality-engineer, QG-1; accept only with stable artifact IDs/versions, source/provenance, relevant profile resolution, validation evidence, limitations, unresolved decisions, and a named accountable receiver.
- **RequirementsBaseline@1.0.0:** receiver(s) ux-ui-designer, solution-architect, quality-engineer, QG-1; accept only with stable artifact IDs/versions, source/provenance, relevant profile resolution, validation evidence, limitations, unresolved decisions, and a named accountable receiver.
- **RequirementChangeImpactRecord@1.0.0:** receiver(s) product-manager, domain-architect, ux-ui-designer, delivery-orchestrator; accept only with stable artifact IDs/versions, source/provenance, relevant profile resolution, validation evidence, limitations, unresolved decisions, and a named accountable receiver.

## State and rejection handling

Use `requested`, `accepted`, `rejected`, `blocked`, or `completed`: `requested` awaits receiver disposition; `accepted` confirms inputs and evidence are sufficient; `rejected` records a correction reason; `blocked` names the missing decision and escalation owner; `completed` records the accepted transfer outcome. On rejection retain the original package and evidence, record the reason and owner, and resubmit only after a scoped correction. A blocked handoff identifies the decision authority and precise retry condition. Completion does not imply an audit verdict or transfer artifact ownership.

- **Handoff ID:**
- **Status:**
- **Sent by / to:**
- **Reason and requested outcome:**
- **Inputs and outputs (contract IDs@versions):**
- **Profiles, scope, provenance, and evidence:**
- **Acceptance/rejection/blocker rationale:**
- **Next action, owner, and retry/recovery condition:**
