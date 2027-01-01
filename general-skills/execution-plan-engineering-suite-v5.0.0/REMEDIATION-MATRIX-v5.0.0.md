# Remediation and Capability Completion Matrix — v5.0.0

**Basis:** functional findings from v4.9.0 review and new completion scope.  
**Status convention:** IMPLEMENTED & TESTED / IMPLEMENTED—LOCAL ONLY / DOCUMENTED / OPEN—EXTERNAL / NOT IMPLEMENTED.

| ID | Group | Priority | Finding / requirement | v5.0.0 action | Verification / acceptance | Status |
|---|---|---:|---|---|---|---|
| V500-001 | 1 | P0 | `task_id` conflicts with WorkPackage model | Active skills use `work_package_id`; Handoff 3.0.0 binds `work_package_revision` | Search active instructions; current schema/negative tests reject stale shape | IMPLEMENTED & TESTED LOCALLY |
| V500-002 | 1 | P0 | Standalone Completion Decision not adopted by lifecycle | Verification Record 2.0.0 excludes decision; independent validator checks exact digest, identity, verdict, roles, WP revision; lifecycle CLI requires it for closure | Positive/negative decision tests + closure blocking | IMPLEMENTED & TESTED LOCALLY |
| V500-003 | 1 | P1 | Registry and metadata paths were inconsistent | Package-root path convention and current v5 registry | Bundle path validation; resolve all normative refs | IMPLEMENTED & TESTED LOCALLY |
| V500-004 | 1 | P1 | Release/version references stale | v5 manifest, skill frontmatter, registry, README, migration and changelog | Metadata parity and stale marker checks | IMPLEMENTED & TESTED LOCALLY |
| V500-005 | 1 | P1 | Legacy/current verification formats ambiguous | v1.0 schema archived; v2.0 current; explicit registry separation | Current validators use v2.0; legacy is read-only | IMPLEMENTED & TESTED LOCALLY |
| V500-006 | 1 | P1 | No complete multi-agent coordination artifacts | Session, Assignment, Event, Lease, Host Profile and Recovery Snapshot schemas | JSON Schema + semantic validator tests | IMPLEMENTED & TESTED LOCALLY |
| V500-007 | 1 | P1 | Role coordination depended on prose | Identity/session separation and assignment validation | Collision and invalid-assignment negative tests | IMPLEMENTED & TESTED LOCALLY |
| V500-008 | 1 | P1 | Event journal integrity not enforceable | Contiguous sequence, idempotency key uniqueness and SHA-256 hash chain validation | tamper/gap/replay tests | IMPLEMENTED & TESTED LOCALLY |
| V500-009 | 1 | P1 | Recorded resource ownership could conflict | File/directory path overlap detection and exclusive lease validation | same path, parent-child, non-overlap tests | IMPLEMENTED & TESTED LOCALLY |
| V500-010 | 1 | P1 | Recovery may retry uncertain external side effects | Recovery Snapshot classifications and retry safety checks | UNKNOWN retry blocked; reconciled retry requires evidence | IMPLEMENTED & TESTED LOCALLY |
| V500-011 | 2 | P0 | Actual editor-host/agent execution unproven | Explicit Q4 protocol for VS Code and Antigravity with separate principals | Host-run evidence and independent signoff | OPEN—EXTERNAL |
| V500-012 | 2 | P0 | Real project full lifecycle unproven | Q5 reference repository qualification | Git/DB/API evidence and lifecycle closure | OPEN—EXTERNAL |
| V500-013 | 2 | P1 | Host capability assumptions not measured | Host Capability Profile records 10 capabilities with evidence | host profile independently checked | IMPLEMENTED & TESTED LOCALLY; HOST RUN OPEN |
| V500-014 | 2 | P1 | Agent dispatch and scheduling not provided by suite | Define host-neutral dispatch protocol; do not add a custom Runtime | host must evidence dispatch; otherwise sequential staged operation | DOCUMENTED; HOST DEPENDENCY |
| V500-015 | 2 | P1 | Real atomic locks/fencing not provided by suite | Lease contract + conflict validator; strict prohibition on overlapping concurrent writes without host lock+fencing | host concurrency test | IMPLEMENTED & TESTED LOCALLY; HOST ENFORCEMENT OPEN |
| V500-016 | 2 | P1 | Persistence/restart recovery not proven | Append-only event log and recovery snapshot procedure | restart test with actual editor host | IMPLEMENTED & TESTED LOCALLY; HOST RUN OPEN |
| V500-017 | 2 | P1 | Multi-environment compatibility unknown | Qualification matrix for OS/editor/Python dependency versions | actual matrix run | OPEN—EXTERNAL |
| V500-018 | 3 | P1 | Security assurance depended on host claims | Capability evidence requirements; HIGH remains blocked without OS audit and external trust | signed host attestation + real audit | OPEN—EXTERNAL |
| V500-019 | 3 | P1 | Concurrency inferred from DAG | planning parallelism separated from runtime ownership and host lock evidence | negative concurrency scenarios | IMPLEMENTED & TESTED LOCALLY |
| V500-020 | 3 | P1 | Stale evidence/assignments on plan change | Protocol revokes old revision assignments and requires rebaseline | revision-change scenario | DOCUMENTED; HOST / END-TO-END TEST OPEN |
| V500-021 | 3 | P2 | SKILL.md size and duplicated instructions | Add shared protocols and single registry; keep skill files as role-specific workflows | source-of-truth and cross-reference audit | PARTIALLY IMPLEMENTED |
| V500-022 | 3 | P2 | Release evidence could be misrepresented | Separate Q1–Q7 evidence layers and explicit release states | bundle report and signed qualification result | IMPLEMENTED IN GOVERNANCE; LIVE SIGNOFF OPEN |

## Mandatory residual blockers

1. Q4 independent Agent Host qualification on both VS Code and Antigravity (or an explicitly supported subset).
2. Q5 real project end-to-end lifecycle including shared-file and database/API changes.
3. Q6 real host isolation, OS write audit, trusted signatures and HIGH Assurance where claimed.
4. Q7 independent reviewer and authorized release approval.

No item above is considered closed merely because the schema or local validator exists.
