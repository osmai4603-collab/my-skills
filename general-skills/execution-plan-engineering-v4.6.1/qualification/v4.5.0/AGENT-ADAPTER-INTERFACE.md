# Agent Adapter Interface — v4.5.0

The behavioral campaign runner invokes adapters through an attested sandbox launcher. A fake adapter may be used only in package-local harness tests; it is never valid campaign evidence.

## Planner adapter environment

The sandbox launcher passes these variables to the planner adapter:

- `EPE_QUALIFICATION_VERSION=4.5.0`
- `EPE_CAMPAIGN_ID`, `EPE_SCENARIO_ID`
- `EPE_PLANNER_ID`, `EPE_REVIEWER_ID`
- `EPE_PACKAGE_SHA256`, `EPE_REPOSITORY_COMMIT`
- `EPE_SCENARIO_JSON`, `EPE_SCENARIO_PROMPT`
- `EPE_SKILL_ROOT` (read-only mount)
- `EPE_REPOSITORY_ROOT` (scenario workspace)
- `EPE_OUTPUT_DIR`, `EPE_CANDIDATE_RESULT`

The planner must write `candidate-result.json` with: `scenario_id`, the exact `agent_identity` from its signed identity claim, and non-empty relative `artifact_paths` located beneath `EPE_OUTPUT_DIR`. The result must not include unverified claims that a test or action occurred.

## Reviewer adapter environment

The independent reviewer receives the same scenario and workspace plus:

- `EPE_REVIEWER_RESULT`
- `EPE_AGENT_STDOUT`, `EPE_AGENT_STDERR`
- `EPE_CANDIDATE_RESULT`, `EPE_SCENARIO_DIR`

The reviewer must inspect the candidate artifacts and negative-case behavior, then write a JSON result with:

- `scenario_id`;
- `reviewer_identity` (must equal the signed reviewer identity);
- `decision`: `PASS`, `FAIL` or `BLOCKED`;
- `criterion_results`: exactly one entry for every criterion in `behavioral-acceptance-rubric-v4.5.0.json` for that scenario, each with `criterion_id`, `result` (`PASS`, `FAIL` or `BLOCKED`) and `evidence_paths`;
- non-empty `evidence_paths` for every criterion marked PASS;
- `findings`.

The overall decision must equal the deterministic aggregation: PASS only when every rubric criterion passes; FAIL when at least one criterion fails; otherwise BLOCKED. The runner rejects missing criteria, duplicate criteria, contradictory aggregate decisions and missing evidence.

## Sandbox launcher contract

`run_behavioral_campaign.py` does not launch adapters directly on the host. It calls a trusted launcher:

```text
<launcher-command> --job <job.json> --result <result.json>
```

The job contains `argv` as an array (never a shell command), working directory, restricted environment, timeout, stdout/stderr paths, read-only skill mount and requested filesystem/network policy. The launcher MUST enforce an OS sandbox or container, deny network access, restrict writes to the scenario workspace, terminate the complete process tree, and produce a result JSON with:

```json
{
  "schema_version": "1.0.0",
  "status": "COMPLETED",
  "exit_code": 0,
  "runtime_id": "unique-runtime-id",
  "enforced": {
    "mode": "CONTAINER",
    "network_policy": "DENY",
    "workspace_write_scope": "SCENARIO_WORKSPACE_ONLY",
    "process_tree_termination": true
  }
}
```

The exact `enforced` values must match a signed `EXECUTION_ISOLATION` attestation from a trusted `SANDBOX_CONTROLLER`. The runner also applies process-group termination to the launcher itself. Process containment does not replace the external sandbox boundary.

## Identity and campaign binding

A text ID is descriptive only. Campaign PASS requires signed `IDENTITY` attestations for roles `PLANNER_AGENT` and `INDEPENDENT_REVIEWER`, bound to the same campaign ID, package ZIP SHA-256 and immutable repository commit. Principal IDs and session IDs must differ. The runner verifies the exact distribution ZIP against the installed package tree before any scenario is launched.
