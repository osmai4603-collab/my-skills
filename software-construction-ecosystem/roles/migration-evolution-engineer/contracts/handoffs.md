# Migration Evolution Engineer Handoff Contract

Use one record per transfer. Sender retains the state and original evidence after rejection or block. Required fields: unique ID; state `requested`/`accepted`/`rejected`/`blocked`/`completed`; sender and receiver; reason; artifact IDs/versions; profile/scope/baseline; evidence/provenance; limitations; acceptance/rejection/blocker rationale; decision owner; next action and retry/recovery conditions.

## Ownership routing
API/wire semantics → `api-contract-architect`; data design → `data-architect`; domain semantics → `domain-architect`; system boundary → `solution-architect`; Backend/Frontend implementation → their respective engineer; cross-system composition → `system-integrator`; test strategy → `quality-engineer`; production execution → `platform-engineer` or specifically authorized operator with human approval. Migration role coordinates only.

`accepted` means the receiver can proceed; `completed` records the accepted transfer, not a QG verdict or production approval. Rejected/blocked transfers retain evidence and cannot be silently marked complete.
