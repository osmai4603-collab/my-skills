# Handoff contract — SRE Observability Engineer

Sender retains handoff status and preserves context/evidence on rejection or blockage. Gate routing `QG-5` is evidence-only, not verdict authority.

## Handoff record
- Handoff ID and status: `<unique ID>` · `requested` / `accepted` / `rejected` / `blocked` / `completed`
- Sending and receiving roles; accountable owner: `<IDs>`
- Purpose, requested outcome, scope, and authorized paths: `<details>`
- Inputs and outputs with exact contract IDs@versions: `<references>`
- Source revision, provenance, evidence, results, and limits: `<references>`
- Resolved profiles, precedence, and human decision: `<references>`
- Acceptance/rejection/blocker rationale, next action, retry conditions: `<details>`

`requested` awaits receiver; `accepted` confirms input sufficiency only; `rejected` retains evidence and explains correction; `blocked` names decision owner with no completion claim; `completed` records transfer only, not production approval, risk acceptance, certification, or gate verdict.
