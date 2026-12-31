# Live Execution Safety Integration Protocol — v4.6.0

This campaign must use a real `execution-safety` agent in its actual host permission model. A manually assembled record or package-local test is not live integration.

The campaign record binds campaign ID, exact package ZIP SHA-256, clean repository commit, frozen Plan Manifest, TCA Execution Intake, Execution Record and Verification Record. Final validation requires `--repository-root` and independently verifies actual Git HEAD plus a clean working tree. Signed `EXECUTION_AGENT`, `INDEPENDENT_REVIEWER` and `SANDBOX_CONTROLLER` attestations must match these pins.

The Verification Record is now independently validated rather than merely hashed. The validator:

- applies the bundled Verification Record 1.1.0 JSON Schema;
- resolves the exact WorkPackage and Verification Contract revisions from the frozen manifest;
- checks WorkPackage pins across the Verification Contract, Execution Record and Verification Record;
- requires the Verification Record to reference the supplied successful Execution Record;
- requires exact criterion coverage for its selected Verification Contract;
- checks verifier identity against the signed independent reviewer;
- requires required evidence IDs to be referenced by criterion results;
- resolves each evidence ID through a verification evidence index containing path, SHA-256 and criterion mapping;
- verifies each evidence file digest and rejects undeclared or unmapped evidence.

The evidence index is a JSON file with `verification_record_id` and `evidence` entries. Each entry contains `evidence_id`, `path`, `sha256`, `criterion_ids` and, where relevant, `output_refs`. The index must be stored under the campaign evidence root and pass `qualification/v4.6.0/verification-evidence-index.schema.json`; it must contain exactly the referenced evidence IDs, with no duplicate IDs.

All LIVE-001..LIVE-009 checks must PASS. The validator re-runs the TCA Intake, Execution Record, bundle and Verification Record validators. `execution_status` must be `SUCCEEDED` and `verification_status` must be `PASSED`. The signed isolation policy must require CONTAINER or OS_SANDBOX, network DENY, scenario-workspace-only writes and process-tree termination.


## Mandatory OS filesystem-write audit evidence

The sandbox controller must export the actual OS-level filesystem write-event log as a separate artifact. The signed workspace attestation must include its relative path and SHA-256. The log must conform to `execution-safety/contracts/schemas/filesystem-write-audit.schema.json`, bind the exact Execution Record ID and repository commit, and contain the applied write events. `validate_execution_record.py` verifies the file hash and schema, then compares its path/operation/action_id events with `change_set`. A digest string without the referenced log file is insufficient.
