# execution-plan-auditor Runtime 2.1.0

This is the editor-agent runtime package. It contains only the skill entrypoint, audit references, Profiles, report contract, report validator, security model and templates.

Do not add evaluation fixtures, scenario matrices, gold-standard labels, adjudication records or campaign results to the agent-readable workspace. Those assets belong in a separate evaluator-controlled environment.

The Plan Audit Report contract remains version 2.0.0. `execution_authorization` is always false.
