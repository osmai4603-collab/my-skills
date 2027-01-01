# Q5 Reference Project Selection Checklist (APR-006 prep)

**Status:** NO PROJECT SELECTED  
**Goal:** choose a real, isolated multi-module project for Q5 (no production, no real customer data).

## Required properties (all must be YES)
- [ ] Real multi-module repo (not synthetic toy made only for validators).
- [ ] At least 2 components/modules that exchange data or call each other.
- [ ] Shared API contract between provider and consumer.
- [ ] Database + at least one executable migration in a disposable test DB.
- [ ] Shared files/config/generated artifacts that can create conflict under parallel work.
- [ ] Unit + integration + API tests with reproducible results.
- [ ] Git history and inspectable working state (before/after).
- [ ] Can introduce a mid-execution requirement change safely.
- [ ] Can run in isolated environment; no production data/systems.
- [ ] License/access allows local qualification evidence capture.

## Candidate record
| Field | Value |
|---|---|
| Project name |  |
| Repo/path |  |
| Commit/branch baseline |  |
| Modules/components |  |
| API contract location |  |
| DB type/version |  |
| Migration(s) |  |
| Test command(s) |  |
| Isolation method (container/local temp DB) |  |
| Owner approval |  |
| Risks / constraints |  |

## Q5 scenarios to support (must be feasible)
- [ ] Baseline capture (repo + branch + git status + deps + test DB)
- [ ] Multi-source conflict/gap requiring decision (no invention)
- [ ] Shared API contract change (provider+consumer) with integration owner
- [ ] DB migration on disposable test DB + integrity check + restore plan
- [ ] Non-overlapping parallel work + controlled conflicting write on shared files
- [ ] Mid-execution requirement change -> replan/rebaseline/stale evidence invalidation
- [ ] Controlled interruption + recovery reconciliation (no unknown external retry)
- [ ] Provider/consumer/DB/integration tests executed
- [ ] Independent verification + separate completion decision + post-execution review

## Approval to start Q5
- [ ] Candidate accepted by campaign owner
- [ ] Independent reviewer notified
- [ ] Evidence folder prepared under `04-q5-real-project/`
