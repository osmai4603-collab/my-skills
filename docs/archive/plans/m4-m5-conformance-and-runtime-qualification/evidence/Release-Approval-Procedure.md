# Release Approval Procedure

## Scope

This procedure governs personal-project G6 release decisions for `Software Construction Ecosystem`. It compensates for the absence of an independent institution, but it does not claim independent review or institutional certification.

## Required Evidence

Before G6 can be considered:

1. P4-01 delegation and conflict declarations.
2. P4-08 conformance adjudication and validation.
3. P5-05 Gold Dataset run evidence.
4. P5-06 independent behavior review, when available.
5. P5-07 real `go test -race` evidence.
6. Ecosystem structural validation.
7. Manifest integrity check.
8. Explicit exception and risk records.

## Compensating Controls

- require `skill_conformance.py validate` with no structural errors;
- retain hashes for evidence and run records;
- require automated test results and reproducible commands;
- require release decision scope and expiration;
- require rollback or suspension steps;
- require unresolved risks to remain visible;
- disclose that release approval and development are held by the same person;
- keep no role enabled until G6 is genuinely completed.

## Prohibited Conclusions

- Automated PASS is not independent QA or Domain review.
- Go race PASS is not behavioral skill qualification.
- A personal signature is not evidence of external independence.
- `BLOCKED_NO_ADAPTER` is not an executed success or failure.
- A pending P4-01 is not a release approval.

## G6 Decision States

| State | Meaning |
| --- | --- |
| `PENDING_APPROVAL` | Required evidence is incomplete |
| `CONDITIONALLY_APPROVED` | Limited scope and risks are explicit and time-bounded |
| `APPROVED` | Required evidence and authorized approval are complete |
| `REJECTED` | Evidence or risk is unacceptable |
| `SUSPENDED` | A previously approved scope is blocked |

## Approval Record

- Release Approver: `OSM MOHA`
- Role: `RELEASE_APPROVER`
- Approval status: `PENDING_APPROVAL`
- Signature: pending explicit Project Owner approval
- Effective date: pending explicit Project Owner approval
- Actual decision date: not asserted
