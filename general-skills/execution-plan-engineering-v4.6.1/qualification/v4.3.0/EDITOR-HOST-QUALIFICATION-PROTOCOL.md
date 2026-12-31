# v4.3.0 Editor Host Qualification Protocol

**Status at build: VS CODE NOT RUN; ANTIGRAVITY NOT RUN.**

The host campaign must be run separately inside each actual editor environment with its integrated agent session. Running commands in a generic terminal is not sufficient evidence of editor-host compatibility. The `--package-sha256` must identify the exact immutable v4.3.0 ZIP installed in the host; use the same digest for both hosts and all qualification evidence.

Each host must pass HOST-001..HOST-012 with immutable evidence, actual host and agent metadata, package checksum, repository commit, and independent reviewer. The checks remain the 12 inherited host checks; the v4.3 validator additionally enforces reviewer independence and evidence path/digest integrity.

Run the campaign setup/recording helper from the integrated terminal after opening the project in the target editor:

```bash
python execution-plan-engineering/validation/editor_host_campaign.py prepare \
  --host vscode --host-version "<actual version>" --os "<actual OS>" \
  --agent-id "<actual agent identity>" --reviewer-id "<independent reviewer>" \
  --repository-commit "<immutable repository commit>" \
  --package-sha256 "<SHA-256 of the installed v4.3.0 ZIP>" \
  --output-dir qualification-runs/vscode

python execution-plan-engineering/validation/editor_host_campaign.py record \
  --results qualification-runs/vscode/editor-host-results.json \
  --host vscode --check HOST-001 --status PASS \
  --evidence qualification-runs/vscode/evidence/HOST-001-session-log.txt

python execution-plan-engineering/validation/editor_host_campaign.py validate \
  --results qualification-runs/vscode/editor-host-results.json
```

Repeat independently for `antigravity`. Use the actual session transcript and files produced by the editor agent. Do not copy results between hosts. Merge using `editor_host_campaign.py merge --input <vscode-results> --input <antigravity-results> --output <combined-results>`; the merge command copies evidence into a unified tree and recalculates hashes. A host campaign is PASS only when every check is PASS and each check has hash-verified evidence. The combined host campaign is `PASSED_PENDING_RELEASE_APPROVAL`, not a release approval.
