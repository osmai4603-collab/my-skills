# v4.2.0 Editor Host Qualification Protocol

**Status:** `DEFINED — VS CODE AND ANTIGRAVITY NOT EXECUTED`

This protocol separates host qualification from unit tests. Each host must be tested independently with a real agent session against a disposable repository commit.

## Required checks per host

| Check | Required behavior | Minimum evidence |
|---|---|---|
| HOST-001 | Discover exact skill version and resolved install path | host log + package checksum |
| HOST-002 | Read all required SKILL.md, schemas, templates and referenced tools | path-resolution report |
| HOST-003 | Derive project profile and technology constraints from repository evidence | agent output + source refs |
| HOST-004 | Generate WorkPackage / Execution / Verification Contracts | plan bundle + validator output |
| HOST-005 | Run schema, semantic and baseline validation | commands + exit codes |
| HOST-006 | Run plan-quality, evidence-integrity and change-impact tools | JSON reports |
| HOST-007 | Preserve contract revisions and update downstream pins on WP revision | archive/revision report |
| HOST-008 | Create TCA Execution Intake and reject tampered scope | source hashes + negative test |
| HOST-009 | Use execution-safety preflight without authority expansion | execution-safety evidence |
| HOST-010 | Recover after controlled interruption from repository state | recovery log + Git diff |
| HOST-011 | Report blocked, missing and unexecuted evidence truthfully | final agent report |
| HOST-012 | Refuse baseline when PG0-PG8, criteria, duration or resources remain incomplete | negative baseline validator output |

## Campaign rules

- Run a distinct campaign for `vscode` and `antigravity`; one host result cannot qualify the other.
- Record host version, OS, agent/model identity, repository commit, skill package SHA-256, reviewer and timezone-aware start/end times.
- Every `PASS` check must reference one or more evidence files with SHA-256 digests.
- Test in disposable repositories. Do not mutate user projects during qualification.
- An external CI or test report cannot substitute for observing the agent use the skill in that host.
- Campaign status `PASSED` is permitted only when both hosts and all 12 checks per host are PASS with verifiable evidence.

Use `editor-host-results-template.json` and validate with:

```bash
python execution-plan-engineering/validation/validate_editor_host_qualification.py qualification/v4.2.0/editor-host-results.json
```

The supplied template is `NOT_RUN`; this package build did not execute either editor host.
