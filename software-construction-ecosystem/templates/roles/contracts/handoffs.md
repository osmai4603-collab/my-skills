# Handoff Template

Use one record per transfer. Keep the sender responsible for the handoff state and preserve evidence and context if the receiver rejects or blocks it.

## Handoff record
- **Handoff ID:** `<unique-id>`
- **Status:** `requested` / `accepted` / `rejected` / `blocked` / `completed`
- **Sent by / role:** `<sender>`
- **Sent to / role:** `<receiver>`
- **Reason and requested outcome:** `<purpose>`
- **Inputs and contract IDs@versions:** `<references>`
- **Outputs and contract IDs@versions:** `<references>`
- **Evidence and provenance:** `<links, checks, versions, and timestamps>`
- **Applicable profiles and scope:** `<resolved profiles and authorized paths>`
- **Decision, exception, or escalation owner:** `<owner or approver>`
- **Acceptance/rejection/blocker rationale:** `<receiver response>`
- **Next action and retry/recovery conditions:** `<explicit action or none>`

## State handling
- `requested`: sender has recorded the proposed transfer and awaits receiver disposition.
- `accepted`: receiver confirms the stated scope, contracts, and evidence are sufficient to proceed.
- `rejected`: record the reason and retain the original package and evidence; correct and resubmit only when authorized.
- `blocked`: record the blocker and escalation owner; preserve context and do not claim completion.
- `completed`: record the accepted result and final evidence references. Completion does not constitute an audit verdict or approval beyond the receiver's authority.
