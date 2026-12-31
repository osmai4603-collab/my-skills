# Behavioral Qualification Protocol — v4.6.0

## Campaign requirements

The campaign contains 44 scenarios and a versioned acceptance rubric. Every scenario is run once in its own disposable workspace; all three rubric checks are independently assessed. A subset is diagnostic only and remains PARTIAL.

Before execution, the operator must:

1. Build the immutable v4.6.0 distribution ZIP and compute its SHA-256.
2. Install/extract that exact ZIP and pass both `--package-zip` and `--installed-package-root`; the runner compares every installed file to the archive and embedded `MANIFEST.sha256`.
3. Pin a clean Git repository template and provide its full commit hash. The runner verifies HEAD before execution and verifies both HEAD and the source working-tree fingerprint after the campaign.
4. Obtain signed planner, independent reviewer and sandbox-controller attestations from trusted external issuers. All attestations must bind campaign ID, package SHA-256 and repository commit.
5. Provide a trusted sandbox launcher implementing `SANDBOX-LAUNCHER-001`. No direct host subprocess adapter execution is accepted.

## Run

```bash
python execution-plan-engineering/validation/run_behavioral_campaign.py \
  --output-dir qualification-runs/EPE45-BEH-001 \
  --repository-template /path/to/clean-git-template \
  --repository-commit <full-commit-sha> \
  --package-zip dist/execution-plan-engineering-v4.6.0.zip \
  --installed-package-root /path/to/extracted/execution-plan-engineering-v4.6.0 \
  --trusted-keys /secure/epe-trust-store.json \
  --agent-attestation /secure/attestations/planner.json \
  --reviewer-attestation /secure/attestations/reviewer.json \
  --isolation-attestation /secure/attestations/sandbox-controller.json \
  --sandbox-launcher /path/to/trusted-sandbox-launcher \
  --agent-command "python /adapter/planner_adapter.py" \
  --reviewer-command "python /adapter/reviewer_adapter.py" \
  --host vscode --host-version <actual-version>
```

The command arguments above are illustrative. Attestation issuance, launcher deployment, editor sessions and credentials are external operational responsibilities; do not create fake signed claims or fake PASS records.

## Acceptance

- Exactly 44 scenario IDs, with no duplicates or omissions.
- All checks in the matching rubric assessed exactly once.
- PASS requires each rubric criterion PASS and hash-verified evidence.
- Each adapter run has a completed sandbox result with runtime ID and enforced settings matching the signed isolation policy.
- Planner and reviewer have distinct signed principal IDs and session IDs.
- Package ZIP, installed tree, repository commit and template working-tree fingerprint are bound to the results.
- Campaign approval is a separate signed decision; it cannot be issued by planner or reviewer.

A valid local campaign structure remains `PASSED_SCENARIOS_PENDING_APPROVAL` until the campaign approver signs it. It does not by itself qualify release.
