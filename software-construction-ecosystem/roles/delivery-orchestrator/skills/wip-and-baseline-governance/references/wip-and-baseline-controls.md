# WIP and Baseline Controls

## WIP discipline
WIP limits must have a named policy owner, scope (role/team/flow), unit, numeric or otherwise testable threshold, and rationale. Count active assignments consistently; define what waiting/blocked states mean for the limit. If limits are missing, do not invent policy; use conservative serialization and request the authorized owner. Never bypass a limit with an unrecorded parallel branch.

## Safe parallelism
Check hard dependencies, current input readiness, output ownership, shared mutable files/resources, write sets, shared decisions, incompatible versions, synchronization points, and runtime isolation. Parallelism requires evidence, not merely separate role names. Unknown lock/isolation behavior defaults to sequential.

## Brownfield baseline ownership
The executor supplies the workspace baseline (revision/snapshot/time), dirty and protected path inventory, relevant behavior/contracts/tests, and ChangeSet/recovery refs. The Orchestrator records and freshness-checks those references; it does not assert a baseline it did not capture. Stop on stale or unclassified drift. Do not overwrite or "clean up" user changes.

## Sources
Current Orchestrator `references/orchestration-model.md` and rules ORCH-06/15; role 1 analysis (WIP and write-set locking); `ROLE-PACKAGE-STANDARD-v1.0.0.md` Brownfield method and permission boundaries.
