# TCA Conformance Test Matrix for v4.1.0

| ID | Scenario | Expected result | Layer |
|---|---|---|---|
| TCA-TST-001 | Valid WorkPackage without assigned executor | Accept structurally | Structural |
| TCA-TST-002 | Execution Contract references missing WorkPackage | Reject | Cross-contract |
| TCA-TST-003 | Verification Contract omits mandatory criterion | Reject | Cross-contract |
| TCA-TST-004 | Executor changes without WorkPackage change | WorkPackage revision unchanged | Behavioral |
| TCA-TST-005 | Execution moved to another capable editor | WorkPackage unchanged | Behavioral |
| TCA-TST-006 | Execution strategy changes, acceptance unchanged | Review Execution Contract only | Change control |
| TCA-TST-007 | Execution succeeds but verification fails | No ACCEPTED decision | Decision |
| TCA-TST-008 | Evidence insufficient | INCONCLUSIVE/BLOCKED | Decision |
| TCA-TST-009 | Change outside Write Scope | Detect and stop/escalate | Execution safety |
| TCA-TST-010 | Retry after failed attempt | Preserve both records | Records |
| TCA-TST-011 | Retry could duplicate side effect | Block unless safe/idempotent | Execution safety |
| TCA-TST-012 | Output changes after verification | Reverify impacted criteria | Reverification |
| TCA-TST-013 | Mandatory criterion fails | Reject acceptance | Decision |
| TCA-TST-014 | Non-applicable criterion has approved applicability rule | Record NOT_APPLICABLE with rationale | Verification |
| TCA-TST-015 | Contract revision reference unavailable | Reject | Cross-contract |
| TCA-TST-016 | WorkPackage changes after dependent contracts approved | Impact review required | Change control |
| TCA-TST-017 | Evidence contains secret | Reject or sanitize per security policy | Evidence |
| TCA-TST-018 | Waiver acceptance without waiver reference | Reject | Decision |
| TCA-TST-019 | High-risk task uses self-check despite independent review requirement | Reject acceptance | Independence |
| TCA-TST-020 | Completion decision lacks Verification Record | Reject ACCEPTED | Decision |

The matrix defines required scenarios; listing a scenario is not evidence that an agent campaign has passed it.


## 2. v4.1.0 validator hardening cases

The following cases are automated validator obligations. A case is PASS only when the corresponding test is run and the validator returns the expected result.

| ID | Adversarial condition | Expected result |
|---|---|---|
| H-001 | PG0–PG8 marked PASS with empty evidence refs | Reject |
| H-002 | PASS gate evidence missing from registry | Reject |
| H-003 | Gate evidence not CURRENT/PASS | Reject |
| H-004 | Evidence does not link back to the gate | Reject |
| H-005 | Gate lacks reviewer or timezone-aware timestamp | Reject |
| H-006 | Assessed risk has incorrect weighted score | Reject |
| H-007 | Risk severity below a mandatory escalation floor | Reject |
| H-008 | UNASSESSED risk is represented as LOW or has a numeric score | Reject |
| H-009 | HIGH/CRITICAL risk lacks minimum recovery/independent review controls | Reject |
| H-010 | IN_SCOPE requirement has no WorkPackage | Reject |
| H-011 | IN_SCOPE requirement has no acceptance criterion mapping | Reject |
| H-012 | DELIVERY WorkPackage has no requirement reference | Reject |
| H-013 | Prerequisite WorkPackage is scheduled in same/later wave | Reject |
| H-014 | Multiple dependent WorkPackages share a parallel wave | Reject |
| H-015 | Execution Record pins wrong EC revision/schema | Reject |
| H-016 | Verification Record pins wrong VC revision/schema | Reject |
| H-017 | Completion Decision pins wrong EC/VC revision/schema | Reject |
| H-018 | Separate reviewer equals an executor in referenced records | Reject |
| H-019 | More than one EC/VC per WorkPackage with aggregate criterion coverage | Accept |
| H-020 | DEFINED contract used for baseline instead of APPROVED | Reject |

The automated suite still does not substitute for behavioral agent qualification or host/editor qualification.


## 3. v4.2 lifecycle, evidence and governance checks

| Test ID | Scenario | Expected result | Package verification |
|---|---|---|---|
| TCA-V420-001 | Same contract ID has multiple immutable revisions | Resolve each exact revision; reject duplicate identity or hash mismatch | `test_history_duplicate_revision_is_rejected`, archive tool tests |
| TCA-V420-002 | Current file evidence changes after capture | Reject baseline/verification; integrity tool reports mismatch and can supersede with backup | `test_current_evidence_digest_mismatch_is_rejected`, evidence tool regression |
| TCA-V420-003 | Several Execution Contracts are selected | Require one successful record per selected EC | multi-contract lifecycle test |
| TCA-V420-004 | Several Verification Contracts cover criterion subsets | Scope each VR to its VC, then aggregate all mandatory criteria | multi-contract lifecycle test |
| TCA-V420-005 | Selected EC has no successful execution record | Reject ACCEPTED decision | negative branch of multi-contract lifecycle test |
| TCA-V420-006 | Selected VC has no PASSED verification record | Reject ACCEPTED decision | negative branch of multi-contract lifecycle test |
| TCA-V420-007 | Confirmed assumption lacks evidence | Reject typed governance record | governance regression test |
| TCA-V420-008 | Deferred question lacks decision reference | Reject typed governance record | governance regression test |
| TCA-V420-009 | Residual-risk level is below its numeric tier | Reject inconsistent residual assessment | risk regression test |
| TCA-V420-010 | WorkPackage resources remain NOT_ASSESSED | Permit draft only; block baseline | baseline regression test |
| TCA-V420-011 | Weighted ADR selects lower-scoring alternative without override | Reject decision | ADR validator regression test |
| TCA-V420-012 | Approved ADR uses placeholder/stale evidence | Reject approval | ADR evidence tests |
| TCA-V420-013 | Audit report references wrong manifest or incomplete contracts | Reject report | audit report validator |
| TCA-V420-014 | Audit report evidence is missing, not current or hash-mismatched | Reject report | audit evidence integrity regression test |
| TCA-V420-015 | TCA Intake permission field or projected constraint is tampered | Reject intake | TCA Intake test |
| TCA-V420-016 | Execution Record pins do not match Intake | Reject record | Execution Record validator test |
| TCA-V420-017 | Successful output digest does not match file | Reject record | Execution Record validator test |
| TCA-V420-018 | Behavioral qualification template has no run results | Return INCOMPLETE, never PASS | qualification template test |
| TCA-V420-019 | VS Code / Antigravity templates remain NOT_RUN | Return INCOMPLETE, never PASS | editor host template test |
| TCA-V420-020 | v4.1 bundle migration | Create a separate copy, archive old revisions, block baseline on placeholders | migration integration test |

## 4. Qualification boundary

The tests above validate package code and controlled fixtures only. They do not replace executing the 30 behavioral scenarios on an independent planning agent, the two editor-host campaigns, a live Execution Safety agent campaign, or an independent audit of a real plan. Those remain `NOT_RUN` until evidence is supplied.
