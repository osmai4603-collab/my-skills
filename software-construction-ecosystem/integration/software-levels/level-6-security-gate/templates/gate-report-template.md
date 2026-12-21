    # QG-6 Security Gate — Gate Report

    | Field | Value |
    |---|---|
    | Skill | `level-6-security-gate` |
    | Gate | `QG-6` |
    | Date | `YYYY-MM-DD` |
    | Scope | `<system/service/repo/audit-unit>` |
    | Commit/Release | `<ref>` |
    | Auditor/Agent | `<name>` |
    | Framework | `SWL-QG-001` / `SWL-SHARED-001` |

    ## 1. Executive Summary

    - **Gate Verdict:** `PASS | CONDITIONAL PASS | FAIL`
    - **Maturity:** `0-3 (<label>)`
    - **MUST passed:** `X / 3`
    - **SHOULD passed:** `X / 3`
    - **Critical/High findings:** `<count>`
    - **Key risk:** `<one line>`

    ## 2. Scope and Inputs

    - In scope: `<...>`
    - Out of scope: `<...>`
    - Inputs reviewed: `<docs, code, CI, dashboards, tickets>`
    - Constraints/assumptions: `<...>`

    ## 3. Criteria Assessment

    | criterion_id | Normative | verification_status | Evidence IDs | Finding IDs | Notes |
    |---|---|---|---|---|---|
    | SC-01 | MUST | <Pass/Fail/Partial/Not Assessed/Blocked/Needs Verification> | EV-QG6-001 | FND-QG6-001 |  |
| SC-02 | MUST | <Pass/Fail/Partial/Not Assessed/Blocked/Needs Verification> | EV-QG6-001 | FND-QG6-001 |  |
| SC-03 | MUST | <Pass/Fail/Partial/Not Assessed/Blocked/Needs Verification> | EV-QG6-001 | FND-QG6-001 |  |
| SC-04 | SHOULD | <Pass/Fail/Partial/Not Assessed/Blocked/Needs Verification> | EV-QG6-001 | FND-QG6-001 |  |
| SC-05 | SHOULD | <Pass/Fail/Partial/Not Assessed/Blocked/Needs Verification> | EV-QG6-001 | FND-QG6-001 |  |
| SC-06 | SHOULD | <Pass/Fail/Partial/Not Assessed/Blocked/Needs Verification> | EV-QG6-001 | FND-QG6-001 |  |

    ## 4. Findings Register

    | finding_id | primary_skill | criterion_id | normative_level | verification_status | severity | impact | evidence[] | remediation_plan | owner | due_date | waiver |
    |---|---|---|---|---|---|---|---|---|---|---|---|
    | FND-QG6-001 | level-6-security-gate | SC-01 | MUST | Fail | High | `<impact>` | [EV-QG6-001] | `<action>` | `<owner>` | YYYY-MM-DD | null |

    ## 5. Evidence Register

    | evidence_id | type | location | summary | observed_at |
    |---|---|---|---|---|
    | EV-QG6-001 | doc/code/test/config/ci/runtime | `<path or URL>` | `<what it proves>` | YYYY-MM-DD |

    ## 6. Boundary Referrals

    | finding_id | referred_to | related_criterion | reason | status |
    |---|---|---|---|---|
    |  |  |  |  |  |

    ## 7. Waivers / Exceptions

    | waiver_id | criterion_id | justification | risk_owner | approved_by | expiry_date | compensating_controls | residual_risk |
    |---|---|---|---|---|---|---|---|
    |  |  |  |  |  | YYYY-MM-DD |  |  |

    ## 8. Verification Gaps

    List any `Not Assessed`, `Blocked`, or `Needs Verification` items and their impact on confidence.

    ## 9. Remediation Plan and Re-audit

    1. `<P0/P1 action>`
    2. `<P2 action>`
    - Re-audit trigger/date: `<condition>`

    ## 10. Approval

    - Decision: `APPROVED / BLOCKED / CONDITIONALLY APPROVED`
    - Approver: `<role/name>`
    - Date: `YYYY-MM-DD`
