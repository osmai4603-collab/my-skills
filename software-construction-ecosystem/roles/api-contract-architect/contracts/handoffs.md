# Handoff Contract — API Contract Architect

Use one record per transfer. The sender retains the record, context, and evidence until the receiver accepts. A handoff is not a verdict or an implicit ownership transfer.

## Handoff record
- **Handoff ID:** `<unique-id>`
- **Status:** `requested` / `accepted` / `rejected` / `blocked` / `completed`
- **Sent by / role:** `api-contract-architect`
- **Sent to / role:** `<domain-architect, solution-architect, data-architect, backend-engineer, frontend-engineer, system-integrator, security-engineer>`
- **Reason and requested outcome:** `<design question or transfer purpose>`
- **Inputs and contract IDs@versions:** `<references>`
- **Outputs and contract IDs@versions:** `<role-owned artifact references>`
- **Evidence and provenance:** `<source, checks, versions, timestamps, limitations>`
- **Applicable profiles and scope:** `<resolved profile IDs / versions, write_scope>`
- **Decision, exception, or escalation owner:** `<named authority>`
- **Acceptance/rejection/blocker rationale:** `<receiver response and evidence>`
- **Next action and retry/recovery conditions:** `<explicit action, owner, or none>`

## State handling
- `requested`: sender records proposed transfer and awaits receiver disposition.
- `accepted`: receiver confirms stated scope, versions, and evidence are sufficient for its next authorized work.
- `rejected`: retain original artifact and reason; correct only within authority and resubmit with traceability.
- `blocked`: record blocker and escalation owner; preserve context and do not claim completion.
- `completed`: record accepted result and final evidence. Completion is not implementation, verification, or approval beyond the receiver's authority.
