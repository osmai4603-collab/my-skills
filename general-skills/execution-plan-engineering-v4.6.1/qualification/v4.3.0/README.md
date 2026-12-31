# Qualification evidence — v4.3.0

This directory separates package-local automation from qualification that requires live agents, editors, real repositories, independent auditors, and authorized release authority. A protocol or result template is not qualification evidence.

## Campaigns

- `behavioral-scenarios-v4.3.0.json`: 36 behavioral scenarios.
- `BEHAVIORAL-QUALIFICATION-PROTOCOL.md`: agent-runner and independent review protocol.
- `EDITOR-HOST-QUALIFICATION-PROTOCOL.md`: 12 checks each for VS Code and Antigravity.
- `LIVE-EXECUTION-INTEGRATION-PROTOCOL.md`: real Execution Safety agent integration.
- `REAL-PROJECT-AUDIT-PROTOCOL.md`: independent audit against a frozen real project plan.
- `release-approval-template.json`: approval record reserved for the authorized approver.
- `ci-evidence-template.json`: external hosted CI evidence format.
- `approve_behavioral_campaign.py`: campaign-level approval after all 36 scenario records validate.

## Status at package build

All templates remain `NOT_RUN` / `PENDING`. This package build environment has no `code`, `antigravity`, or `agy` executable and no connected editor-agent session. No campaign is marked PASS.

The campaign runners support execution in the actual target environment. The local harness tests use fake adapters solely to test the runner contract; their result files are created in temporary directories and are never qualification evidence. Subset behavioral runs remain PARTIAL. All campaign records must bind the exact immutable v4.3.0 distribution ZIP SHA-256.
