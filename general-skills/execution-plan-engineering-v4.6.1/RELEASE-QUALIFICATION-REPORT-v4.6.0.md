# Release Qualification Report — Execution Plan Engineering 4.6.0

## Decision

**Release state: `DRAFT / NOT QUALIFIED`.** The package implements the v4.6.0 repairs and passes the targeted local security regression set. It is not approved for production or execution without the required live controls and campaigns.

## Implemented changes

- Execution Contract 1.1.0 uses stable `action_id` values, explicit `approval_required` flags and exact `approval_policy_ref` gate bindings; validator matching no longer depends on display text.
- `protected_resources` is a typed collection with stable resource IDs, descriptive labels, explicit path patterns and protected operations.
- Segment-aware glob semantics are centralized: `*` and `?` do not cross `/`; `**` is a complete segment; malformed patterns are rejected; symlink components are denied.
- `ALLOW_LIST`, `DENY_LIST`, `EXPLICIT_APPROVAL`, `permitted_operations` and protected-resource rules are applied to both change records and every produced output.
- Each change refers to a unique `action_execution_id`; each output refers to a `change_id` and must match the linked change's exact path and file hash.
- Ed25519 approval attestations are checked against an externally provisioned trust store and bind the exact WorkPackage/Execution Contract revisions, action IDs, approval policy, validity window and any scope grant.
- Execution Record 1.2.0 requires a separately signed sandbox workspace attestation binding the clean baseline, repository commit, action inventory, changed paths and mandatory isolation claims. The validator compares the claim against actual Git inventory and requires OS-audit completeness metadata.
- Historical Execution Contract 1.0.0, Intake 1.0.0/1.1.0 and Execution Record 1.1.0 are retained only for historical compatibility.
- Behavioral qualification has been expanded to 44 scenarios and 132 explicit rubric checks. The 44 result rows remain `NOT_RUN` until real agent/reviewer execution is performed.

## Local verification performed

| Verification | Result | Scope |
|---|---:|---|
| Python syntax compilation | PASS | EPE and Execution Safety validation modules |
| JSON Schema/catalog validation | PASS | 9 planning schemas, 6 Execution Safety schemas, 2 security schemas, rubric and examples |
| Contract Bundle validator regression | 10/10 PASS | Existing deterministic fixtures |
| v4.1 hardening regression | 34/34 PASS | Existing deterministic fixtures |
| v4.6 security/path/approval/output/workspace tests | 14/14 PASS | Disposable Git repositories, generated Ed25519 keys and OS audit log fixtures |
| Qualification template validators | PASS | Templates are correctly `NOT_RUN` / pending |

The extended v4.2 capability, governance and tools suites were excluded from the default bounded v4.6 runner; no PASS is claimed for those modules in this release check. An attempt to run the full `run_release_checks.py` sequence in this constrained review environment timed out during the third TCA Intake test; the Intake suite (3/3) and the security suite (14/14) were therefore executed and verified separately. The full aggregated runner is not reported as PASS. The historical v4.5 cross-skill suite is not treated as v4.6 live integration evidence. Run retained extended suites individually when historical regression coverage is required.

## Not performed / blocking qualification gaps

- The 44 behavioral scenarios were prepared but **0/44** have been run by a real planner agent and independently reviewed.
- The independent reviewer identity is not available from a trusted external issuer.
- No trusted OS/container sandbox launcher has issued enforcement attestations for network denial, workspace-only writes, process termination and complete filesystem write-event capture.
- No end-to-end execution has been run by the actual Execution Safety 3.5.0 agent using TCA Intake 1.2.0 and Execution Record 1.2.0.
- VS Code and Antigravity host qualification has not been performed for the exact v4.6.0 ZIP.
- No independent real-project audit, external CI attestation or authorized signed release approval has been recorded.
- The test trust store uses generated test keys and is not a production trust anchor.

## Required release sequence

1. Build the final immutable ZIP and verify its SHA-256 and internal file manifest.
2. Provision independent planner/reviewer identities, the external trust store and a trusted sandbox launcher outside the project workspace.
3. Run all 44 scenarios with exact package and repository identity; retain per-scenario prompts, transcripts, artifacts and independent reviews.
4. Execute separate VS Code and Antigravity host campaigns.
5. Perform a live Execution Safety 3.5.0 preflight and execution using TCA Intake 1.2.0; validate Execution Record 1.2.0 and Verification Record against the exact bundle and signed attestations.
6. Complete the independent real-project audit, external CI evidence and authorized release approval.
7. Bind all evidence families to the same final ZIP SHA-256 and re-run release readiness validation.

**Disposition:** v4.6.0 is a repaired engineering candidate, not a qualified release. Keep `DRAFT / NOT QUALIFIED` until every blocking evidence family is complete and independently accepted.
