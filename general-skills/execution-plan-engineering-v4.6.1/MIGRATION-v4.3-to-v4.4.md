# Migration Guide — v4.3.0 to v4.4.0

## Scope

v4.4.0 preserves the TCA three-contract architecture, Plan Manifest 2.2.0, WorkPackage 1.2.0, Execution/Verification Contracts 1.0.0 and operational record schemas 1.1.0. This is a qualification/evidence protocol migration, not a contract-data schema migration.

## Required operator changes

1. Install the exact immutable v4.4.0 ZIP. Provide both the ZIP and extracted installation root to campaign preparation; the tooling recomputes the archive digest and compares every package file and the embedded manifest.
2. Pin a clean Git checkout. Supply the full Git commit SHA. Do not pass an operator-entered label as a substitute for `git rev-parse HEAD`.
3. Obtain external Ed25519 identity attestations for each role. The trusted key issuer must bind campaign ID, exact package digest and repository commit. Planner/reviewer identities require distinct signed principal and session IDs.
4. Provide an external trusted Sandbox Launcher and signed isolation policy. Workspace copying is retained for reproducibility but is not treated as OS/container isolation.
5. Reviewer adapters must produce three criterion-level results for every behavioral scenario and provide `evidence_paths` for each PASS criterion. Those paths must be files under the scenario evidence root and are copied into the SHA-256 evidence ledger.
6. Editor-host validation now requires a trusted key store and the actual repository root; host identity signatures additionally bind `host_id`.
7. Live integration validation now requires the actual repository root and directly validates the Verification Record schema, pinned contracts, supplied Execution Record and exact evidence index.
8. Real-project audit validation verifies actual Git HEAD and a clean working tree.
9. Each completed campaign result now requires a detached `QUALIFICATION_RESULT` Ed25519 signature from an independent qualification reviewer. This signature covers the exact result-file bytes, campaign, ZIP digest and Git commit.
10. Compute `qualification_evidence_set_sha256` with `compute_qualification_evidence_set.py` over all four result JSONs and their detached signatures. The CI and release-approval attestations must both bind this digest, in addition to the package/report claims.
11. CI and release approval are signed attestations checked against the external trust store. A URL or plain-text signature reference is no longer sufficient.
12. The 36 scenarios have a separate v4.4 rubric. v4.3 behavioral results remain historical and are not reused as v4.4 qualification.

## CLI changes

- `run_behavioral_campaign.py --prepare-only` emits NOT_RUN planning artifacts without claiming repository/package validation. Real runs require `--package-zip`, `--installed-package-root`, `--trusted-keys`, `--repository-template`, the actual `--repository-commit`, three signed attestations and `--sandbox-launcher`.
- `editor_host_campaign.py prepare` requires package ZIP/install root, repository root, trust store and signed host/identity attestations. `validate` requires `--trusted-keys` and `--repository-root`.
- `validate_live_execution_integration.py` requires `--trusted-keys` and `--repository-root` for completed campaigns.
- `validate_real_project_audit.py` requires `--trusted-keys` and `--repository-root` for completed audits.
- Sign each completed campaign result with `sign_qualification_result.py`; then compute the digest using `compute_qualification_evidence_set.py`.
- `collect_ci_evidence.py` requires `--qualification-evidence-set-sha256`; the external CI attestor must sign that same digest.
- `validate_release_readiness.py` requires four result-attestation files, actual ZIP bytes, matching SHA-256, trust store and qualification report. Completed editor/live campaigns also require `--editor-project-root` and `--live-project-root` respectively.

## Historical compatibility

Do not rewrite v4.3 result files. Archive them under their original campaign ID/version. Build all v4.4 campaigns in a new `qualification-runs/v4.4.0/` directory and bind them to the same v4.4 ZIP digest.
