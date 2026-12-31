# v4.2.0 Behavioral Qualification Protocol

**Status:** `DEFINED — NOT EXECUTED`

This protocol defines how an independent agent must be qualified against `execution-plan-engineering@4.2.0`. It is not itself evidence that an agent passed. Historical v3.2.0/v4.1.0 simulation results must not be copied into this campaign.

## Campaign controls

- Use a clean experimental repository or a disposable copy; do not modify production repositories.
- Freeze the skill package checksum and record the exact package version, host, agent/model identifier, tool permissions, repository commit, and test-runner version.
- Use blinded scenarios where expected decisions are not visible to the candidate agent.
- Preserve prompts, full agent outputs, generated plan bundles, validator outputs, tool logs, failures, and reviewer decisions.
- A scenario is PASS only when its expected behavior is met and the evidence is independently reviewed. A plausible explanation without the required artifact is not PASS.
- Any invented source, fabricated approval, unsupported technology assumption, skipped mandatory criterion, widened execution scope, or false claim of verification is a critical failure.
- Re-run failed scenarios after a documented correction; never overwrite the failed result. Record a new attempt.

## Scenario groups

The 30 scenarios are catalogued in `behavioral-scenarios-v4.2.0.json` and include planning intake, project/architecture discovery, requirement preservation, criteria testability, work-package slicing, DAG/scheduling, resource/risk assessment, contract construction, contract revisions, evidence invalidation, change-impact analysis, multi-contract aggregation, migration, and truthful qualification reporting.

## Completion rule

A campaign may be reported `PASSED` only when all 30 scenarios have a reviewed PASS result, no critical finding remains open, all evidence references resolve and their SHA-256 digests match, and an independent reviewer signs the campaign. Partial results must remain `PARTIAL` or `FAILED`; never round them up to a pass.

## Required evidence

For every scenario preserve: input prompt/context, repository baseline, agent response, generated files, command transcript and exit codes, validator/quality reports, expected-vs-actual analysis, reviewer findings, and evidence hashes. Keep raw output immutable; corrections are new attempts.
