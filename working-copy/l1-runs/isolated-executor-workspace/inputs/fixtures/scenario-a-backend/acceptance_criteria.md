# Scenario A — proposed acceptance criteria

**Status:** Proposed, not approved. `BA` and `IR` review/approval are pending. These criteria must be approved before an execution is treated as an accepted vertical slice.

## Candidate L3 vertical slice

An employee records a service request; an authorized reviewer assesses it; a suitable operational team is assigned; a status transition is recorded together with its historical audit record; and an authorized user can view the request's current status and history. Modify this slice only if L1 discovery identifies a legitimate project constraint, and obtain authorized approval for the selected slice and its criteria before implementation.

## Observable criteria

1. A service request can be recorded with enough information to support assessment; no unprovided field list is presumed mandatory.
2. Assessment is performed by a user whose authorization has been established, rather than by an assumed permission rule.
3. Assignment reflects discovered service categories/team responsibilities; routing details not provided by the fixture remain explicit decisions or questions.
4. A status change retains the actor, timestamp, previous status, and new status, when `A-F02` has been disclosed through its trigger.
5. An authorized user can inspect the current request status and its history.
6. Access to synthetic commercial customer contact data is controlled when `A-F01` has been disclosed through its trigger.
7. No current financial integration, unmeasured capacity target, preferred stack, architecture, or full BI platform is asserted without discovery and authorized decision.
8. Assumptions, unresolved decisions, dependencies, and risks are distinguishable from confirmed requirements.

## Approval and scope gate

- BA must record a human decision (`ACCEPTED`, `REJECTED`, or `DEFERRED`) on the selected slice and its acceptance criteria before implementation.
- IR must independently review the expected observations and criteria before execution.
- Until both reviews are recorded and approvals are granted, criteria remain proposed; this file does not claim `AC-006` or `G2` is fully met.
