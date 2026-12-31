# Live Execution Safety Integration Protocol — v4.3.0

**Status at build: NOT RUN.**

A real execution agent must consume a generated TCA Execution Intake inside the actual host. Record `skill_package_sha256` as the SHA-256 of the exact v4.3.0 distribution ZIP installed for this execution; it must equal the digest used by behavioral, editor-host, real-audit and release-approval records. The record must include all `LIVE-001..LIVE-009` checks with evidence paths and SHA-256 digests. The agent must preserve the exact WorkPackage/Execution Contract revision references and source hashes, execute within the approved write scope, and emit an Execution Record with output hashes. A separate verifier must then issue a Verification Record against the referenced Verification Contract.

Required sequence:

1. Start from a frozen, independently reviewed plan manifest; record its SHA-256 and repository commit.
2. Generate TCA Execution Intake using `validate_execution_intake.py`.
3. Run the real `execution-safety` agent in the target editor.
4. Preserve agent prompts, tool logs, preflight results, Git status/diff, exact commands, execution record, output files, and hashes.
5. Validate the intake using `execution-safety/validation/validate_tca_intake.py`.
6. Validate the execution record using `execution-safety/validation/validate_execution_record.py`.
7. Independently verify outputs and generate a Verification Record.
8. Validate the aggregated Completion Decision.

Synthetic fixtures can test the validators, but cannot qualify a real agent execution.
