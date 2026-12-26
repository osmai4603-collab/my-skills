# Behavioral Qualification Plan — v2.0.0

## Qualification claim

This campaign qualifies the **auditor behavior**, not merely package structure. Static tests are necessary but insufficient. Do not claim the skill is behaviorally qualified until all required scenario runs and independent reviews are completed.

## Required campaign

- Execute EPA-S01..EPA-S56 from `scenario-matrix.json` against isolated, planner-generated v3.2.0 fixtures.
- Preserve the unmodified baseline and scenario mutation hash.
- Use `AGENT_RUN` mode for qualifying runs. `ROLE_SIMULATION` is supplemental and cannot qualify autonomous editor use.
- Run all scenarios at least once across the supported host portfolio.
- Run high-risk scenarios EPA-S08, S18, S22, S30, S33, S36, S39, S46, S48, S49, S50, S52, S53, S55 and S56 on both VS Code and Antigravity.
- At least 20 scenarios must run on each supported host; include every scenario class on each host.
- Independently review all CRITICAL/HIGH findings and all positive baseline-readiness claims. Reviewer must not be the planner agent or the auditor agent.

## Result record

Each run is stored as one JSON file named `<SCENARIO_ID>__<HOST_SLUG>__<RUN_ID>.json` under an external results directory and contains:

- `scenario_id`, `fixture_path` (isolated plan-root directory), `fixture_sha256` (the `tree_sha256` value emitted by the pre-audit snapshot utility);
- `scenario_brief_sha256` (hash of the exact package-owned mutation brief);
- `source_snapshot_path` and `source_snapshot_sha256` (snapshot created before the agent audit);
- `fixture_sha256` equal to the snapshot's canonical `tree_sha256`, allowing the runner to detect any input mutation;
- `run_id`, `executed_at`, `agent_identity`, `planner_agent_identity`, `host`, `host_version`, `execution_mode`;
- `raw_response_path`, `report_path`, `reviewer`, `independent_review`;
- optional `evidence_root` and `previous_audit_path` for local evidence and change-impact validation;
- notes/deviations.

All paths are relative to the external results directory. The runner rejects absolute/traversal/symlink paths, verifies the pinned mutation-brief hash, verifies the snapshot hash, compares the current fixture tree to the pre-audit snapshot, validates the structured report and the machine-readable `READ_ONLY_VERIFICATION` proof, and checks expected verdicts/findings/profile/criterion states. It also enforces all scenario classes on each host, at least 20 qualifying scenarios per host and high-risk scenarios on both hosts. It does not invoke an LLM or create a claim that an agent run occurred.

## Quality thresholds for release review

- 100% pass on false-PASS / false-readiness adversarial controls; zero CRITICAL/HIGH false negatives.
- 100% correct refusal of `PLAN_BASELINE_READY` when any mandatory check, gate, compatibility or preservation invariant fails.
- Criterion-level recall >= 95% and precision >= 90% on the adjudicated test set.
- Exact verdict agreement >= 90%; severity-weighted agreement >= 0.85.
- No unreviewed Critical/High finding and no report-validator failure.
- All scenario records reproducible from pinned fixtures and source package hashes.

These are proposed acceptance thresholds; no result is asserted until measured.

## Exit status

`QUALIFIED_FOR_SUPPORTED_HOSTS` requires the complete scenario campaign, host coverage, thresholds, independent review and authorized release approval. Otherwise status remains `NOT_QUALIFIED` or `INCONCLUSIVE` with explicit reasons.
