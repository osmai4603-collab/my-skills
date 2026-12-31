# Qualification Exit Criteria — v4.5.0 / Execution Safety 3.4.0

This document defines the evidence required to move the paired package from `DRAFT / NOT QUALIFIED` to a release-board decision. Passing package-local tests does not close external qualification gates.

## 1. Behavioral qualification — 36 scenarios

- [ ] Execute all `BEH-001` through `BEH-036` against the exact installed v4.5.0 ZIP.
- [ ] Verify the ZIP digest and every installed package file against the archive and embedded `MANIFEST.sha256`.
- [ ] Use a clean Git repository pinned to a commit verified through Git itself.
- [ ] Use a trusted external Sandbox Launcher; workspace copying alone is not isolation evidence.
- [ ] Planner and reviewer have valid signed identities with distinct `principal_id` and `session_id`.
- [ ] Each scenario has three criterion-level results; every PASS criterion cites real evidence files.
- [ ] All criterion evidence paths appear in the campaign evidence ledger with SHA-256.
- [ ] Validate the complete result with `validate_qualification_evidence.py --trusted-keys ...`.
- [ ] Obtain separate signed campaign approval from an authority independent from Planner and Reviewer.

## 2. Editor-host qualification

- [ ] VS Code: all HOST-001..HOST-012 PASS inside the actual editor-integrated agent session.
- [ ] Antigravity: all HOST-001..HOST-012 PASS inside the actual editor-integrated agent session.
- [ ] Both campaigns bind exact package SHA-256, host ID/version, OS, clean Git commit and signed editor/reviewer identities.
- [ ] Host identity attestations bind the correct `host_id`; evidence is captured and independently reviewed.

## 3. Execution Safety 3.4.0 integration

- [ ] Freeze a valid plan bundle and record the manifest SHA-256 and verified repository commit.
- [ ] Generate TCA Execution Intake `1.1.0` from an approved WorkPackage and Execution Contract.
- [ ] Confirm all Execution Contract controls are preserved: executor constraints, dependency readiness, environment and tool requirements, execution strategy, resource constraints and approval gates.
- [ ] A real `execution-safety@3.4.0` agent consumes the Intake in the target host under its real permission model.
- [ ] Capture repository/environment preflight, dependency readiness, approval decisions, commands, outputs and execution transcript.
- [ ] Emit an Execution Record bound to exact contract pins and output hashes; validate actions, write scope, operations, protected resources, required outputs and `approval_refs`.
- [ ] Independently generate a Verification Record for the exact Verification Contract, with evidence index and hashes.
- [ ] Run LIVE-001..LIVE-009 as PASS and validate with `--trusted-keys` and `--repository-root`.

## 4. Independent real-project audit

- [ ] Select a real project plan frozen at an immutable Git commit.
- [ ] Auditor and reviewer identities are signed and distinct; reviewer is independent from auditor.
- [ ] Cover all active WorkPackages, Execution Contracts and Verification Contracts.
- [ ] Complete TCA-AUD-001..012 and bind the report to the manifest digest.
- [ ] Validate the audit evidence and require no unresolved critical/high findings.

## 5. External CI

- [ ] Run `.github/workflows/validate.yml` on the exact release commit.
- [ ] Hosted job completes successfully and publishes workflow-run URL and exact package artifact.
- [ ] A trusted CI attestor signs a `CI_RUN` envelope binding workflow, immutable run URL, commit, success conclusion, package ZIP digest and qualification evidence-set digest.

## 6. Authorized release approval

- [ ] All applicable campaign validators pass and the release gate reports all required gates PASS.
- [ ] The final qualification report SHA-256 is included in the approval signature.
- [ ] Authorized approver and authority reference are signed by a key trusted for `RELEASE_APPROVAL`.
- [ ] Approver is independent of planner, scenario reviewer, execution agent, editor reviewers, auditor, CI attestor and qualification reviewer.
- [ ] The release board records the formal decision; automated readiness does not itself grant approval.

## Final status definitions

- `NOT_RUN`: no real execution evidence exists.
- `PARTIAL`: one or more checks ran but the complete gate is not satisfied.
- `PASSED_PENDING_RELEASE_APPROVAL`: all applicable campaign checks passed, but formal authority approval remains pending.
- `APPROVED`: the authority signed and the approval validates against the exact package, report and evidence set.
- `DRAFT / NOT QUALIFIED`: any required gate is missing, unvalidated, mismatched or unauthorized.
