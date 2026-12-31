# Editor-host Qualification Protocol — v4.5.0

VS Code and Antigravity qualification must be performed inside real, named editor/agent sessions. Generic terminal tests do not qualify either host.

For each host, `editor_host_campaign.py prepare` verifies: the immutable ZIP against the installed package tree, the exact clean Git commit, signed `EDITOR_AGENT` and `INDEPENDENT_REVIEWER` identities, and a signed `EXECUTION_ISOLATION` policy from a trusted sandbox controller. The host identity claims bind `campaign_id`, `package_sha256`, `repository_commit` and `host_id`.

Complete HOST-001..HOST-012 inside the actual editor. Preserve the editor version, operating system, exact prompts, agent transcripts, tool calls, command results, project artifacts, and reviewer notes. A reviewer must assess each check; PASS requires evidence files and an independent reviewer identity.

Example preparation:

```bash
python execution-plan-engineering/validation/editor_host_campaign.py prepare \
  --host vscode --host-version <version> --os <OS> \
  --agent-id <signed-agent-identity> --reviewer-id <signed-reviewer-identity> \
  --repository-commit <full-commit-sha> --package-sha256 <zip-sha256> \
  --package-zip dist/execution-plan-engineering-v4.5.0.zip \
  --installed-package-root /path/to/extracted-package \
  --repository-root /path/to/clean-project-checkout \
  --trusted-keys /secure/epe-trust-store.json \
  --agent-attestation /secure/agent.json --reviewer-attestation /secure/reviewer.json \
  --isolation-attestation /secure/isolation.json \
  --output-dir qualification-runs/vscode
```

Use the `record` subcommand to capture HOST checks. Prepare a separate campaign for Antigravity. Merge only after both host result files and their signed attestation files are complete; the merge utility verifies, copies and re-hashes evidence. Then run `validate_editor_host_qualification.py --trusted-keys ... --repository-root <clean-project-checkout>` or the `editor_host_campaign.py validate` subcommand with both required arguments. The validator rechecks the actual Git HEAD and clean working tree.

No campaign may be marked PASS from an unverified identity string, package hash supplied by an operator without archive comparison, or a generic command-line test.
