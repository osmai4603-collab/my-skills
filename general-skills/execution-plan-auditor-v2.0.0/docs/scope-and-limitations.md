# Scope and Limitations — v2.0.0

## In scope

Plan completeness, requirement traceability and semantic preservation, ambiguity, task readiness, architecture/technology fit based on project evidence, dependencies, ordering, parallelism assessment, acceptance design, evidence integrity, risk, resources, schedule, change impact and handoff consistency.

## Out of scope

Creating or editing plans; deciding unresolved business/product/domain questions; verifying that implementation will succeed; running project tests by default; executing migrations/deployments; granting authorization; replacing repository safety controls or human approval.

## Limitations

- The LLM's semantic interpretation can still be wrong; behavioral qualification and independent adjudication are mandatory.
- Static report validation can enforce declared relationships but cannot prove an evidence artifact's semantic sufficiency without inspecting its contents.
- The local evidence-root option validates path containment and hashes; it does not establish whether a document's argument is correct.
- URI records are not fetched automatically and cannot be claimed CURRENT without inspected local snapshots.
- Planner v3.2.0 compatibility is pinned; other planner versions require a compatibility update and regression tests.
- The 56-scenario registry and runner do not themselves prove those scenarios were run.
