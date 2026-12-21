    # Maturity Rubric — Level 2 Architectural Gate (QG-2)

    This rubric scores QG-2 on a 0-3 maturity scale. It complements (does not replace) the gate verdict.

    ## Scale

    | Score | Level | Definition | Minimum evidence |
    |---:|---|---|---|
    | 0 | Ad-hoc | No repeatable control; critical gaps unknown. | Any MUST `Fail/Partial/Blocked/Needs Verification` or no evidence. |
    | 1 | Defined | Controls are documented and manually applied. | 100% MUST = `Pass`; evidence is documented (may be manual). |
    | 2 | Automated & Verified | Controls run automatically and are verified in CI/CD/runtime. | 100% MUST = `Pass` + >=80% SHOULD = `Pass` with automated/repeatable evidence. |
    | 3 | Governed & Optimized | Controls are measured, reviewed, and continuously improved. | 100% MUST and 100% SHOULD = `Pass` + periodic review + trend/feedback loop evidence. |

    ## Scoring rules

    1. **Verdict first:** if gate verdict is `FAIL`, maturity is **0 or 1 at most** (cap at 0 when critical MUST fails).
    2. **CONDITIONAL PASS cap:** default maximum maturity is **1**, unless waived SHOULD items have approved waivers and compensating controls (then max 2 with explicit justification).
    3. **Evidence-based:** a criterion counts toward maturity only when evidence is recorded in the Evidence Register.
    4. **No inflation:** automation claims require verifiable CI/CD/runtime evidence.
    5. **Boundary respect:** maturity considers only QG-2 criteria; referred out-of-boundary items do not raise or lower this score.

    ## Criterion-to-maturity mapping (gate-specific)

    | Criterion | Level 1 (Defined) | Level 2 (Automated & Verified) | Level 3 (Governed & Optimized) |
    |---|---|---|---|
    | AR-01 | Documented/confirmed for scope | Automated check/test/gate with repeatable evidence | Measured trend, reviewed periodically, improvement actions tracked |
| AR-02 | Documented/confirmed for scope | Automated check/test/gate with repeatable evidence | Measured trend, reviewed periodically, improvement actions tracked |
| AR-03 | Documented/confirmed for scope | Automated check/test/gate with repeatable evidence | Measured trend, reviewed periodically, improvement actions tracked |
| AR-04 | Documented/confirmed for scope | Automated check/test/gate with repeatable evidence | Measured trend, reviewed periodically, improvement actions tracked |
| AR-05 | Documented/confirmed for scope | Automated check/test/gate with repeatable evidence | Measured trend, reviewed periodically, improvement actions tracked |
| AR-06 | Documented/confirmed for scope | Automated check/test/gate with repeatable evidence | Measured trend, reviewed periodically, improvement actions tracked |

    ## Reporting

    Report: `Maturity: <0-3> (<label>)` with a 2-5 bullet justification referencing evidence IDs.
