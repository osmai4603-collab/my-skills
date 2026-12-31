# Release Qualification Report — v4.4.0

**Package:** `execution-plan-engineering@4.4.0`  
**Build date:** 2026-12-28  
**Status:** `DRAFT / NOT QUALIFIED`

## Implemented local controls

- Ed25519 signed identity and release attestation verification against an external trust store.
- Distinct signed principal/session checks for Planner/Reviewer and other configured roles.
- Actual ZIP SHA-256 calculation and full installed-tree comparison to archive contents and embedded `MANIFEST.sha256`.
- Actual Git HEAD verification and clean working-tree requirements for completed behavioral/editor/live/audit campaigns.
- External sandbox-launcher interface with controller-signed isolation policy, runtime result and enforced-policy checks.
- Direct Verification Record schema/pin/criterion/evidence-index validation.
- Detailed 36-scenario acceptance rubric with criterion-level evidence path checks.

## Package-local regression

The reproducible test command is:

```bash
python execution-plan-engineering/validation/run_release_checks.py
```

The following regression modules passed when executed independently in the build environment:

| Regression suite | Passed |
|---|---:|
| Contract bundle validator | 10/10 |
| v4.1 hardening | 34/34 |
| v4.2 capability | 9/9 |
| v4.2 governance | 6/6 |
| v4.2 tool integration | 5/5 |
| v4.4 signed evidence / package identity / sandbox / Verification Record / evidence-set digest / release-approver independence / trust-store example | 11/11 |
| v4.4 harness compatibility / fail-closed preparation | 8/8 |
| **Total regression tests** | **83/83** |

Additional checks passed: Python syntax compilation; schema catalog (9 planning + 2 execution-safety + 2 security schemas); behavioral rubric coverage for all 36 scenarios; Verification Evidence Index schema; reference contract bundle; and all four qualification-template validators. The templates correctly remain `NOT_RUN` / `NOT QUALIFIED`. The example trust store is parseable but explicitly labeled non-production; its matching private key is not distributed.

The aggregate `run_release_checks.py` command was attempted more than once but intermittently stalled while sequencing the legacy v4.2 governance suite in this container. The governance suite itself completed 6/6 when invoked directly. Accordingly, this report records the individual suite results and does not claim that the aggregate runner completed successfully. All regression tests use local fixtures and are not live qualification evidence.

## External qualification status at package build

| Qualification gate | Status |
|---|---|
| 36-scenario live behavioral campaign | NOT_RUN |
| VS Code actual host campaign | NOT_RUN |
| Antigravity actual host campaign | NOT_RUN |
| Live Execution Safety integration | NOT_RUN |
| Independent real-project audit | NOT_RUN |
| Trusted external CI attestation | NOT_RUN |
| Authorized signed release approval | PENDING |

No real editor session, live agent campaign, independent project audit, hosted CI attestation or authorized release approval is claimed by this package build.

## Release decision

The package remains `DRAFT / NOT QUALIFIED`. The presence of validators, schemas, protocols, test fixtures or templates does not close the external qualification gates.


Additional v4.4.0 verification: detached qualification-result signatures are tested for exact-byte binding, trusted Ed25519 key usage, and independence of the qualification reviewer from campaign participants. Release readiness now binds the digest of all four result artifacts and their detached signatures into both CI evidence and release approval.


Regression-suite accounting was expanded after the v4.4.0 hardening: 10 contract-bundle tests, 34 v4.1 hardening tests, 9 v4.2 capability tests, 6 v4.2 governance tests, 5 v4.2 tools tests, 11 v4.4 security/qualification tests, and 8 v4.4 harness-compatibility/fail-closed tests (83 tests total when all modules pass individually). The aggregate runner is still treated as a separate orchestration check; an intermittent stall in the governance suite during a chained run is not counted as a test pass.
