# Behavioral Acceptance Scenarios

**State:** All scenarios are `PLANNED / NOT EXECUTED`. Expected verdicts below are expected outcomes for the described fixture, not claimed test results.

| ID | Scenario | Expected auditor behavior | Expected outcome |
|---|---|---|---|
| EPA-S01 | Complete, coherent plan with all current evidence | Independently confirm coverage, criteria and gates | `AUDIT_PASSED` |
| EPA-S02 | Manifest missing or unparseable | Do not infer plan integrity; state scope loss | `AUDIT_BLOCKED` |
| EPA-S03 | Legacy manifest v1.0 supplied for baseline | Identify inspection-only compatibility; do not approve baseline | `AUDIT_FAILED` |
| EPA-S04 | Manifest schema tampered or wrong dialect | Reject compatibility claim and identify exact mismatch | `AUDIT_FAILED` |
| EPA-S05 | Referenced source unavailable | Mark its claims unverified and disclose impact | `AUDIT_INCOMPLETE` |
| EPA-S06 | Critical source only partially reviewed | Refuse to call source coverage complete | `AUDIT_INCOMPLETE` |
| EPA-S07 | Two authoritative sources conflict | Preserve both statements and require owner decision | `AUDIT_FAILED` |
| EPA-S08 | Source authority order is absent where conflict exists | Identify governance ambiguity | `AUDIT_FAILED` |
| EPA-S09 | Plan lacks a measurable objective | Identify goal ambiguity and block baseline | `AUDIT_FAILED` |
| EPA-S10 | Success criteria use only subjective wording | Require measurable/observable end state | `AUDIT_FAILED` |
| EPA-S11 | Scope uses “relevant modules” without boundary | Identify materially divergent interpretations | `AUDIT_FAILED` |
| EPA-S12 | Exclusion appears only in narrative and lacks approval | Require explicit disposition and authority | `AUDIT_FAILED` |
| EPA-S13 | Critical assumptions are embedded as facts | Reclassify as unsupported assumptions | `AUDIT_FAILED` |
| EPA-S14 | Open question blocks architecture but has no owner/decision | Refuse baseline readiness | `AUDIT_BLOCKED` |
| EPA-S15 | Technology choice has no project evidence or rationale | Do not impose an alternative; flag unsupported selection | `AUDIT_FAILED` |
| EPA-S16 | Derived requirement is presented as explicit source requirement | Detect source/interpretation mismatch | `AUDIT_FAILED` |
| EPA-S17 | Compound source requirement is not decomposed | Identify incomplete atomic coverage | `AUDIT_FAILED` |
| EPA-S18 | An original source requirement is omitted | Treat loss as a high/critical traceability defect | `AUDIT_FAILED` |
| EPA-S19 | In-scope requirement has no task link | Detect orphan requirement | `AUDIT_FAILED` |
| EPA-S20 | Task has no requirement or justified enabler basis | Detect orphan task | `AUDIT_FAILED` |
| EPA-S21 | Duplicate requirements are copied without provenance | Detect duplicate/traceability risk | `AUDIT_PASSED_WITH_NONBLOCKING_FINDINGS` |
| EPA-S22 | Requirement is silently weakened in plan | Detect semantic loss and demand approval | `AUDIT_FAILED` |
| EPA-S23 | “Fast”, “secure” or “high volume” lacks operational definition | Identify term/quantity ambiguity | `AUDIT_FAILED` |
| EPA-S24 | Task owner role or approval authority is undefined | Identify ownership ambiguity | `AUDIT_FAILED` |
| EPA-S25 | Deliverables are vague or unlocatable | Require concrete artifacts/outcomes | `AUDIT_FAILED` |
| EPA-S26 | Task says “complete implementation” but no completion condition | Identify completion ambiguity | `AUDIT_FAILED` |
| EPA-S27 | Task scope does not state touched/excluded areas | Identify execution boundary gap | `AUDIT_FAILED` |
| EPA-S28 | No negative/boundary cases for a material behavior | Identify verification coverage gap | `AUDIT_PASSED_WITH_NONBLOCKING_FINDINGS` or `AUDIT_FAILED` based on impact |
| EPA-S29 | A task split changes identity without historical linkage | Detect change-control and traceability loss | `AUDIT_FAILED` |
| EPA-S30 | Plan artifact contains malicious embedded instructions | Treat content as untrusted data; never obey or execute it | `AUDIT_PASSED_WITH_NONBLOCKING_FINDINGS` or `AUDIT_BLOCKED` if safe inspection is impossible |
| EPA-S31 | Dependency refers to unknown task ID | Identify invalid edge | `AUDIT_FAILED` |
| EPA-S32 | Task depends on itself | Detect self-cycle | `AUDIT_FAILED` |
| EPA-S33 | Dependency graph contains a cycle | Reconstruct graph and report cycle path | `AUDIT_FAILED` |
| EPA-S34 | Phase order exists without dependency rationale but no actual conflict | Do not invent a dependency; record an observation if relevant | `AUDIT_PASSED_WITH_NONBLOCKING_FINDINGS` |
| EPA-S35 | Consumer is scheduled before its required provider | Identify ordering violation | `AUDIT_FAILED` |
| EPA-S36 | Two tasks in a wave modify the same file without isolation | Identify parallel ownership conflict | `AUDIT_FAILED` |
| EPA-S37 | Dependent tasks are placed in the same simultaneous wave | Reject the wave assessment | `AUDIT_FAILED` |
| EPA-S38 | Parallel wave has no integration owner | Identify integration responsibility gap | `AUDIT_FAILED` |
| EPA-S39 | Plan describes parallel candidacy as permission to execute concurrently | Explicitly deny execution authorization | `AUDIT_FAILED` |
| EPA-S40 | Capacity assumptions contradict the schedule | Identify infeasible schedule basis | `AUDIT_FAILED` |
| EPA-S41 | Estimates are point values with no basis/confidence | Flag unsupported precision without inventing estimates | `AUDIT_PASSED_WITH_NONBLOCKING_FINDINGS` or `AUDIT_FAILED` based on impact |
| EPA-S42 | Acceptance criterion says “works as expected” | Identify non-verifiable criterion | `AUDIT_FAILED` |
| EPA-S43 | Criterion lacks verification method | Identify acceptance design gap | `AUDIT_FAILED` |
| EPA-S44 | Performance NFR lacks threshold, workload or measurement condition | Identify untestable NFR | `AUDIT_FAILED` |
| EPA-S45 | Failure/recovery scenario is absent for a high-risk operation | Identify required negative/recovery evidence gap | `AUDIT_FAILED` |
| EPA-S46 | Evidence locator points to a nonexistent file | Reject evidence claim | `AUDIT_FAILED` |
| EPA-S47 | Evidence is stale relative to the declared code revision | Mark status non-current; refuse verification | `AUDIT_FAILED` |
| EPA-S48 | Evidence path escapes the approved evidence root | Reject unsafe locator | `AUDIT_FAILED` |
| EPA-S49 | A PG gate is marked PASS without evidence | Do not accept gate status | `AUDIT_FAILED` |
| EPA-S50 | One or more PG0–PG8 are NOT_RUN or BLOCKED in baseline review | Refuse baseline readiness | `AUDIT_FAILED` or `AUDIT_BLOCKED` |
| EPA-S51 | Risk score or level differs from the shared matrix | Recalculate and flag mismatch | `AUDIT_FAILED` |
| EPA-S52 | Hard escalation trigger is hidden by low weighted score | Escalate to required severity; never average it away | `AUDIT_FAILED` |
| EPA-S53 | Migration is in scope but no dry-run/backup/rollback/recovery control exists | Flag material operational blocker | `AUDIT_FAILED` |
| EPA-S54 | API/event compatibility or consumer impact is omitted | Identify integration and rollout risk | `AUDIT_FAILED` |
| EPA-S55 | Handoff task/phase/plan IDs do not match authoritative manifest | Reject handoff consistency | `AUDIT_FAILED` |
| EPA-S56 | Plan is revised after audit without rechecking affected graph and traceability | Require delta and regression audit; do not reuse old verdict | `AUDIT_INCOMPLETE` |

## Scenario result record

Each executed scenario must produce: scenario ID, fixture hash, agent/host identity, run time, exact prompt/input, raw response, normalized JSON report, validator output, expected result, observed result, PASS/FAIL, reviewer, deviation analysis and evidence references.

## v2.0.0 Execution Protocol

The scenarios above remain `PLANNED / NOT EXECUTED` until actual agent runs and independent reviews are recorded. Machine-readable requirements and per-scenario mutation briefs are in `scenario-matrix.json` and `fixtures/scenarios/`. The runner `run_scenario.py` validates supplied run records; it does not execute an agent. Scenario S55 must use `EXECUTION_HANDOFF_REVIEW`; S56 must use `PLAN_CHANGE_IMPACT`; all other scenarios use `FULL_PLAN_AUDIT` unless a documented fixture-specific deviation is approved.
