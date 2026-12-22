# Blocker Escalation SOP

## Stop conditions
Set the work to `blocked` rather than guessing or continuing beyond authority when scope, data, policy, approval, ownership, evidence, or contract conditions prevent safe progress. Stop immediately for conflicting instructions, unauthorized access/write requests, missing required human approval, or possible loss of evidence.

## Blocker report
Record:
- Blocker ID, timestamp, affected task, and current state.
- Category and concise description of the conflicting, missing, or unverifiable condition.
- Relevant input/output contract IDs and versions, profile, scope, and evidence references.
- Work completed, last known-good state, attempted checks, and impact of waiting.
- Decision needed, recommended options, and the role or human owner authorized to decide.

## Escalation and retry
1. Preserve artifacts, logs, and provenance; do not alter or discard disputed evidence.
2. Route the report to `<responsible owner or human approver>` using the package handoff process.
3. Mark the handoff `blocked` and retain sender ownership and context until an authorized resolution is received.
4. Resume only after recording the decision, scope/approval changes, and any required revalidation.
5. Retry only when the blocking condition is resolved and a bounded, authorized retry is defined; otherwise remain blocked.

## Rejection or lost context
If a handoff is rejected or context/evidence is incomplete, retain the original references and rejection reason, request the missing decision or information, and do not represent the work as accepted or completed.
