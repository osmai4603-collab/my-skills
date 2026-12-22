# Blocker Escalation SOP — API Contract Architect

## Stop conditions
Mark work `blocked` rather than guess or exceed authority when scope, ownership, evidence, approval, data classification, profile resolution, or contract conditions are missing or contradictory. Stop immediately for a request to implement, alter production, bypass a control, fabricate evidence, or issue a verdict.

## Blocker record
Record blocker ID and time; affected artifact and current state; category and precise conflict; input/output contract IDs and versions; profile and write scope; evidence and source references; work completed and last known-good version; attempted checks and impact; decision needed; and authorized human / role owner.

## Escalation and retry
1. Preserve source artifacts, logs, versions, and provenance. Do not delete disputed evidence.
2. Send the blocker to the relevant requirement, domain, data, API, security, or architecture owner using the role handoff process.
3. Retain sender ownership and mark the handoff blocked until an authorized resolution is recorded.
4. Resume only after scope, decision, approval, and any required profile / contract revalidation are recorded.
5. Retry only within a bounded scope; after rejection, retain the original package and rejection rationale and do not claim completion.
