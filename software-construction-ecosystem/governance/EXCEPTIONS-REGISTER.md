# Adoption Exceptions Register

**Status:** `PROPOSED CONTROLS — NOT FORMALLY APPROVED`

| ID | Requirement / conflict | Scope | Risk | Compensating control | Owner | Approver | Expiry / review | Status |
|---|---|---|---|---|---|---|---|---|
| G0-CONFLICT-01 | Governance Owner and Release Approver are the same person | This adoption only | Self-review / self-approval conflict | Independent technical reviewer and independent pilot evaluator must sign before G5; no self-authored evidence may be sole basis for high-impact acceptance; review interim assignment by 2027-03-31; arrangement expires 2027-12-30 | Osama Mohammed | Independent countersignature required; not Osama alone | 2027-03-31 review; 2027-12-30 expiry | Disclosed; conditional; not approved |
| G2-EX-01 | No independent technical reviewer currently named | G2 | Lack of independent challenge | G2 remains `IN PROGRESS`; no final acceptance until a real reviewer is named and signs | Governance Owner | Independent reviewer / authorized governance body | Before G5; target 2027-03-31 | Open — not an approved waiver |
| G3-EX-01 | No independent pilot evaluator currently named | G3 | Self-assessment bias | Pilot results remain preliminary; independent evaluator/reviewer must inspect evidence and sign acceptance | Governance Owner | Independent evaluator / authorized governance body | Before G5; target 2027-03-31 | Open — not an approved waiver |
| P0-04-ROLE-01 | Provisional independent role assignments (no named individuals yet) | P0/P4/P6/P7 | Execution may proceed with role separation by function, but formal sign-off invalid until named individuals appointed | Provisional functional assignments recorded below; no self-approval; named individuals required before G6/Release | Governance Owner | Governance Owner (provisional recording) + Release Approver (independent, to be named) | Before G6; target before any release decision | Provisional — recorded 2026-12-22 |

## Control rule

The same individual who is subject to the conflict must not approve the exception as the sole authority. No exception may waive the need for a valid approval authority, exact source identity, mandatory clause evidence, or independent review where this adoption plan requires it.

## Provisional Role Assignments (P0-04, 2026-12-22)

> **Status:** PROVISIONAL (functional separation). Named individuals MUST be appointed and recorded before G6. No self-approval.

| Role | Provisional Assignee (functional) | Independence constraint | Status |
|---|---|---|---|
| Governance Owner | Governance Owner (project governance function) | May not self-approve release evidence | PROVISIONAL |
| Standard Owner | Standard Owner (standards function) | May not be sole Release Approver | PROVISIONAL |
| Technical Reviewer | Independent Technical Reviewer (external to skill authoring for reviewed artifact) | Must be independent of authored artifact | PROVISIONAL - NAMED INDIVIDUAL REQUIRED |
| Independent Evaluator | Independent Evaluator (separate from skill authors and runtime owners) | Must not author the skill being evaluated | PROVISIONAL - NAMED INDIVIDUAL REQUIRED |
| Security Reviewer | Independent Security Reviewer | Must be independent of runtime implementation owner for security sign-off | PROVISIONAL - NAMED INDIVIDUAL REQUIRED |
| Release Approver | Independent Release Approver | Must not be Governance Owner/author of release evidence; final G6 signer | PROVISIONAL - NAMED INDIVIDUAL REQUIRED |

**No-self-approval rule (binding):** no role may approve its own authored artifact/evidence as the sole approval authority. Any conflict requires a disclosed exception + independent countersignature.
