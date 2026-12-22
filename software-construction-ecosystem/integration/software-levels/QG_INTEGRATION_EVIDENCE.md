# QG1–QG7 Integration Evidence

**Status:** NOT ASSESSED

## Independence requirements

| Gate | Required owner | Evidence rule | Status |
|---|---|---|---|
| QG1 | Requirements owner | approved baseline and source trace | NOT ASSESSED |
| QG2 | Architecture owner | accepted architecture and profile resolution | NOT ASSESSED |
| QG3 | Implementation owner | tested implementation and write-scope evidence | NOT ASSESSED |
| QG4 | Independent skill evaluator | signed evaluation report | NOT ASSESSED |
| QG5 | Integration owner | green vertical-slice evidence | NOT ASSESSED |
| QG6 | Security reviewer | threat and permission evidence | NOT ASSESSED |
| QG7 | Release approver | G1–G6 closure and release evidence | NOT ASSESSED |

## Negative controls

- A builder must not write another gate owner's verdict.
- Every verdict must carry owner identity and evidence references.
- Missing evidence produces `NOT ASSESSED` or `BLOCKED`, never `PASS`.
- A failed gate prevents release and deployment.

## Current verdict

`BLOCKED`: no independent execution record exists for the complete gate chain.
