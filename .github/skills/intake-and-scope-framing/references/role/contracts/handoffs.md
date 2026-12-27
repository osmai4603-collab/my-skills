# Handoff Contract — Delivery Orchestrator

Every transfer preserves its sender, context, ownership, evidence, and disposition. This local procedure follows the approved role handoff template and shared `Handoff@1.0.0`; the relationship between this register and shared-schema fields is provisional pending P2-07 review.

## Handoff record
- **Handoff ID:** `<stable unique ID>`
- **Status:** `requested` / `accepted` / `rejected` / `blocked` / `completed`
- **Sent by / role:** `<role and accountable sender>`
- **Sent to / role:** `<receiving role/skill or independent gate owner>`
- **Reason and requested outcome:** `<bounded purpose; no implied approval>`
- **Inputs and contract IDs@versions:** `<artifact refs, lifecycle/verification states>`
- **Outputs and contract IDs@versions:** `<expected owned output refs>`
- **Evidence and provenance:** `<source, validation, baseline, timestamps>`
- **Applicable profiles and scope:** `<resolved profiles, authorized boundary>`
- **Decision, exception, or escalation owner:** `<named specialist or human authority>`
- **Acceptance/rejection/blocker rationale:** `<receiver response or pending>`
- **Next action and retry/recovery conditions:** `<owner, bounded retry or none>`

## Status and ownership
- `requested`: sender submits a complete transfer and retains its record.
- `accepted`: receiver explicitly confirms the stated scope, inputs, and readiness; this is not approval of the eventual artifact.
- `rejected`: receiver identifies a contract, scope, ownership, version, or evidence defect. Sender retains the original handoff and requests correction from the relevant owner.
- `blocked`: progress requires missing information, approval, decision, or conflict resolution. Record the escalation owner and do not schedule blocked dependent work.
- `completed`: receiver reports the assigned output and evidence references. Completion does not imply verification, QG pass, release approval, or ownership transfer of upstream artifacts.

## State separation
Keep handoff status separate from workflow-run state, WorkPackage implementation status, verification status, artifact lifecycle, and QG status. No empty field, timeout, or dispatch event counts as acceptance. Maintain revision history when a handoff is corrected or retried.
