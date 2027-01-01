# Remediation Matrix — v4.7.0

## Status convention

- **IMPLEMENTED & TESTED**: change exists and a targeted automated test passed in this package build.
- **IMPLEMENTED — NOT QUALIFIED**: instructions or artifacts exist, but target-host/independent evidence is absent.
- **OPEN**: work remains; do not claim completion.

| ID | Finding | Priority | v4.7.0 disposition | Evidence / remaining work |
|---|---|---|---|---|
| FIX-01 | Unsupported production sign-off | Critical | IMPLEMENTED — NOT QUALIFIED | Current report sets production sign-off to NOT_GRANTED; production qualification remains open. |
| FIX-02 | Wrong downstream revision field | Critical | IMPLEMENTED & TESTED | `validate_contracts.py`; regression tests for execution and verification revision mismatch. |
| FIX-03 | No integrated three-contract validation | High | IMPLEMENTED & TESTED | `validate_contract_set()` checks identity, revision, AC coverage and superseded state. |
| FIX-04 | No usable contract examples | High | IMPLEMENTED & TESTED | Three schema-valid example JSON files under `templates/contracts/`. |
| FIX-05 | Execution record/schema integration gap | High | OPEN | A dedicated execution-record schema and plan-to-record lifecycle validator remain to be designed and tested. |
| FIX-06 | Independent qualification evidence incomplete | High | IMPLEMENTED — NOT QUALIFIED | Report corrected; independent agent-host run still required. Historical controlled evidence is not inherited as v4.7.0 qualification. |
| FIX-07 | Version and documentation drift | High | PARTIALLY IMPLEMENTED | Package folder and skill frontmatter aligned to 4.7.0; historical references intentionally retained. Full automated reference inventory remains open. |
| FIX-08 | Lifecycle engine not operationally embedded | High | PARTIALLY IMPLEMENTED | Added mandatory workflow instructions; target-agent workflow evidence remains open. |
| FIX-09 | Reproducibility compares limited outputs | Medium | OPEN | Existing scenario comparison remains historical; artifact-level reproducibility for generated plans/contracts is required. |
| FIX-10 | Skill instruction files too large | Medium | OPEN | No aggressive content deletion performed; modularization requires a separate behavior-preserving refactor and regression qualification. |
| FIX-11 | Multi-environment qualification missing | Medium | OPEN | Python/platform matrix and target editor/agent-host evidence required. |

## Release gate

The v4.7.0 package is a remediation build. Do not label it production-qualified until every Critical and High item is closed with current evidence and an authorized reviewer decision. `IMPLEMENTED & TESTED` applies only to the targeted local tests named above.
