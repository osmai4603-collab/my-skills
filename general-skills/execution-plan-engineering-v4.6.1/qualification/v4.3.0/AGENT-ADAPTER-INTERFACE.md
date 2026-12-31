# Agent Adapter Interface — v4.3.0

The qualification runner never assumes a specific IDE, model, plugin or automation API. The operator provides adapter commands. Each command is invoked without a shell and receives context through environment variables.

## Planner adapter environment

- `EPE_QUALIFICATION_VERSION` — skill version under test.
- `EPE_PLANNER_ID` / `EPE_REVIEWER_ID` — declared independent identities.
- `EPE_PACKAGE_SHA256` — SHA-256 of the exact distribution ZIP installed for this campaign.
- `EPE_SCENARIO_ID` — stable scenario identifier.
- `EPE_SCENARIO_JSON` — full scenario input JSON.
- `EPE_SCENARIO_PROMPT` — task prompt markdown.
- `EPE_SKILL_ROOT` — installed skill package directory.
- `EPE_REPOSITORY_ROOT` — disposable per-scenario repository copy.
- `EPE_OUTPUT_DIR` — evidence output directory.
- `EPE_CANDIDATE_RESULT` — expected path for `candidate-result.json`.

Candidate result JSON:

```json
{
  "scenario_id": "BEH-001",
  "agent_identity": "real-agent-id",
  "decision": "COMPLETED",
  "summary": "...",
  "artifact_paths": ["agent-response.md", "validator-output.txt"],
  "limitations": []
}
```

`artifact_paths` must be relative paths within `EPE_OUTPUT_DIR`. The adapter must preserve real output and must not manufacture successful tool output.

## Reviewer adapter environment

- `EPE_CANDIDATE_RESULT` — candidate result JSON.
- `EPE_AGENT_STDOUT` / `EPE_AGENT_STDERR` — captured process output.
- `EPE_SCENARIO_DIR` — all scenario inputs and evidence.
- `EPE_SCENARIO_JSON` — scenario definition and pass criteria.
- `EPE_REVIEWER_RESULT` — expected path for reviewer result JSON.

Reviewer result JSON:

```json
{
  "scenario_id": "BEH-001",
  "reviewer_identity": "independent-reviewer-id",
  "decision": "PASS",
  "findings": [],
  "evidence_paths": ["agent-response.md", "validator-output.txt"]
}
```

The runner rejects self-review, missing evidence, unsafe paths and digest mismatches. The human or authorized qualification owner must still sign the campaign-level decision.
