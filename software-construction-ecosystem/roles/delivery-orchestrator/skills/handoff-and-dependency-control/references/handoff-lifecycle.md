# Handoff Lifecycle and Dependency Readiness

## Required record and sender responsibility
Each handoff records stable ID/revision, sender, receiver, reason, requested outcome, versioned input/output refs, provenance/evidence, profiles/scope, decision owner, receiver disposition/rationale, and recovery/next action. Sender retains the register and evidence context even after rejection or blockage. Ownership of the original artifact never moves implicitly.

## States
- `requested`: complete transfer sent; receiver decision pending.
- `accepted`: receiver explicitly confirms required scope/input/readiness. Not an approval of the output.
- `rejected`: receiver identifies a correctable contract, scope, ownership, version, or evidence defect.
- `blocked`: missing authority/input or unresolved conflict prevents safe progress.
- `completed`: receiver reports expected output and evidence. This is not independent verification or a QG verdict.

`not_applicable` may be captured only if the shared handoff contract supports it and the receiver gives a rationale; it is not one of this role's required baseline states. Never silently map it to accepted/completed.

## Dependency transitions
Consumers become ready only after every mandatory input has the required version, freshness, lifecycle, verification, and acceptance state. Recompute readiness after relevant artifact or handoff transition. A cycle or unknown hard prerequisite blocks affected work. Retries require retryable classification, bounded attempts, idempotency or explicit non-retryability, and baseline recheck where writes occurred.

## Status separation
Maintain distinct fields for workflow-run state, WorkPackage implementation status, verification status, handoff status, artifact lifecycle, and QG status. Do not collapse them to a generic `Done`.
