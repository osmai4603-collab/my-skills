# External CI Evidence Protocol — v4.3.0

The workflow `.github/workflows/validate.yml` runs the package-local checks, builds the distribution ZIP, validates its internal file manifest, and emits a CI evidence candidate when the build succeeds.

The resulting `ci-release-evidence.json` must include:

- `workflow_name`;
- `workflow_run_url` pointing to the hosted run;
- `commit_sha` for the exact source commit;
- `conclusion: success`;
- `package_sha256` matching the immutable v4.3.0 ZIP;
- timezone-aware `attested_at`.

The candidate JSON does not cryptographically prove the remote workflow outcome by itself. The Release Approver must open the workflow URL, verify that the run is complete and successful, verify the artifact package SHA-256, and retain the JSON with the release evidence. Pull-request workflows are not treated as release CI evidence.

Pass the verified file to `validate_release_readiness.py` using `--ci-evidence <ci-release-evidence.json>`.
