# Repair Matrix Implementation — v4.4.0

**Base:** `execution-plan-engineering-v4.3.0`  
**Target:** `execution-plan-engineering-v4.4.0`  
**Release status:** `DRAFT / NOT QUALIFIED`

This report maps the previously identified P1/P2 repairs to concrete artifacts and distinguishes package-local implementation from external qualification still required.

| Priority | Repair | v4.4 implementation | Local evidence / limitation | Remaining requirement |
|---|---|---|---|---|
| P1 | Prove agent/reviewer identity independence | Ed25519 signed identity envelope; trusted issuer purpose; principal/session mismatch check; host/campaign scope pins | `attestation_security.py`, signed-attestation schema and regression tests | Deploy trusted identity issuer and obtain real attestations; issuer governance is external |
| P1 | Bind package digest to actual installed package | Compute ZIP SHA-256; compare full extracted file inventory and file hashes; verify embedded manifest; reject symlinks | `release_integrity.py`, integrity regression test | Perform this check against the actual agent/editor installation in each environment |
| P1 | Verify actual Git commit | `git rev-parse HEAD`, clean-tree checks for behavioral/editor/live/audit flows; start/end checks in campaign runner | `release_integrity.py` and validator code | Execute campaigns against clean real repositories and retain native Git evidence |
| P1 | Enforce sandbox/process isolation | Require external trusted launcher; signed `SANDBOX_CONTROLLER` policy; runtime ID, completion and enforced policy checks; process-tree termination on runner timeout | Runner-protocol regression test; policy documented in sandbox contract | Deploy and independently validate a real OS/container controller. Runner does not itself create the sandbox |
| P1 | Direct Verification Record validation | Added dedicated VR validator and evidence-index schema; exact contract pins, execution-record pin, criterion coverage, reviewer binding, evidence hashes | `validate_verification_record.py` and positive/negative fixture tests | Produce and validate a real Verification Record from live Execution Safety execution |
| P1 | Make evidence provenance tamper-evident | Every criterion path must be present in campaign evidence ledger and match SHA-256; signed identity and isolation policy records are hashed | Behavioral and live validator regression tests | Use real agents/controllers and preserve original evidence capture chain |
| P2 | Verify CI and release signatures | Ed25519 `CI_RUN` / `RELEASE_APPROVAL`, trusted key purpose, package/report digest claims and participant separation | `validate_release_readiness.py`; schemas/protocols | Trusted hosted CI attestor, real workflow run, authorized release key and authority |
| P2 | Resolve TCA Addendum status | Explicitly preserve `TCA-ADDENDUM-001 v1.0.0` as DRAFT/non-normative; v4.4 implementation policies are not represented as approved amendments | `SKILL.md`, this report and README | Governance owner must decide whether to revise/approve the Addendum in a separate controlled change |
| P2 | Detail acceptance for all 36 scenarios | Three rubric checks per scenario, required evidence, fail-closed outcome, decision rule and independent-review requirements | Rubric JSON + schema + coverage test | Execute all 36 on real agents and collect independently reviewed criterion-level evidence |
| P2 | Clarify scheduler/resource planning limit | Explicitly distinguish critical-path/capacity diagnostics from calendar scheduling and resource leveling | `SKILL.md`, README and protocols | Use project scheduling/resource system when dated allocation, holidays or availability planning is required |

## Verification status

- The package contains executable implementation for the listed local controls.
- A passing local test validates code behavior on its test fixtures; it does not prove external identity issuer integrity, sandbox enforcement, live editor behavior or real-project audit quality.
- v4.4 scenario campaign, VS Code, Antigravity, live execution integration, real-project audit, hosted CI attestation and release approval remain external release gates.
- The TCA Addendum remains `DRAFT`; v4.4 does not claim its approval.

## Decision

The P1/P2 matrix has been translated into implementation changes and local regression coverage where the package can enforce them. The release must remain `DRAFT / NOT QUALIFIED` until external evidence and formal approval close the remaining requirements.


### P1 follow-through — authenticate result artifacts

In addition to signed planner, agent, reviewer, sandbox, and identity records, v4.4.0 requires a detached `QUALIFICATION_RESULT` Ed25519 attestation over the exact bytes of each completed campaign result. The qualification reviewer is a third independent principal/session, distinct from the campaign agent and reviewer. Release readiness computes `qualification_evidence_set_sha256` across the four result JSON files and their detached signatures; CI and release approval must both sign/bind that digest. This prevents a valid identity signature from being misrepresented as proof that a later-edited result file is unchanged.
