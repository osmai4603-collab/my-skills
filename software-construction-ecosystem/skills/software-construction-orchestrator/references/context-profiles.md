# Context Profiles — Orchestrator

The following are orchestration-level Profile definitions. They are draft and `NOT ASSESSED` until evaluated. Specialist-owned technology and architecture Profiles remain with their owning skills.

| Profile ID | Dimension | Use | Constraints |
|---|---|---|---|
| `software-construction.product-workload-greenfield` | product_workload | New system/project | Do not assume blank workspace; inspect first |
| `software-construction.product-workload-brownfield` | product_workload | Existing system/repository | Baseline, dirty-change and protected-path checks required |
| `software-construction.execution-mode.plan-only` | environment | Planning only | No dispatch that mutates workspace; no external side effects |
| `software-construction.execution-mode.sequential` | environment | Conservative workflow | One dependency wave at a time |
| `software-construction.execution-mode.parallel-safe` | environment | Independent tasks | Requires conflict/write-set analysis; default to sequential if uncertain |
| `software-construction.environment-local` | environment | Local workspace | Scope-limited; no external publication |
| `software-construction.environment-ci` | environment | CI evidence/work | No protected secret reads or CI policy changes without authority |
| `software-construction.environment-production-readonly` | environment | Production inspection | Read-only; no mutation/deployment |
| `software-construction.assurance-sensitive-data` | assurance_regulation | Sensitive project data | Minimize, redact, restrict retention and external transfer |

## Resolution policy

1. Record profile ID/version, owner, status, selection source and evidence.
2. Prefer user-selected or governing-policy Profiles over inferred Profiles.
3. Apply the most restrictive compatible permission and data-handling constraints.
4. A same-level conflict is not auto-resolved; mark `profile_conflict` and request the authorized owner.
5. An unassessed Profile is a declared target, not supported capability.
6. Do not create a Profile Resolution Record with fabricated versions or approval status.
