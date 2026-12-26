# execution-plan-auditor v2.1.0

**Status:** `DRAFT — IMPLEMENTED — TOOL TESTED — NOT BEHAVIORALLY QUALIFIED`  
**Planner target:** `execution-plan-engineering@3.2.0`  
**Report contract:** `2.0.0` (unchanged)

An independent, read-only, evidence-based auditor for execution plans. It checks requirement preservation, traceability, task clarity, architecture/technology fit, dependencies, sequencing, parallelism, acceptance design, evidence, risk, resources, schedule, change impact and handoff consistency. It never repairs a plan, executes tasks, or authorizes execution.

## v2.1.0 changes

- Added a calibration engine for finding precision/recall and complete per-criterion status/applicability accuracy, macro-F1, exact verdict agreement, severity-weighted agreement, blocking classification and readiness agreement.
- Added a fail-closed campaign gate requiring an independently adjudicated 70-case gold standard and pinned Planner-generated fixture trees. Change-impact Gold labels explicitly cover the six fixed criteria plus every scenario-specific affected criterion.
- Added dual-review gold adjudication records and per-run independent review attestations.
- Fixed scenario coverage counting to use unique scenario IDs rather than result-record counts.
- Added explicit qualification coverage for all four Profiles: FULL_PLAN_AUDIT, DRAFT_PLAN_REVIEW, PLAN_CHANGE_IMPACT and EXECUTION_HANDOFF_REVIEW.
- Expanded the scenario registry from 56 to 70 cases.
- Fixed direct CLI execution and retained module execution support.
- Added a runtime-only installation manifest so agents do not receive evaluation briefs or oracle labels.
- Kept the Plan Audit Report contract at 2.0.0; package version 2.1.0 does not introduce an unnecessary report-contract break.

## Package structure

- `SKILL.md` — auditor instructions.
- `references/` — 75-criterion catalog, audit procedure, evidence model, gate map and compatibility references.
- `profiles/` — authoritative profile policies.
- `contracts/` — JSON report contract 2.0.0.
- `validation/` — report contract and evidence/readiness validator.
- `evaluation/` — 70-scenario registry, full per-criterion Gold state labels (pending adjudication), metrics engine, dual review/adjudication contracts, release-approval gate, runner and snapshot utility.
- `deployment/` — runtime installation manifest and instructions.
- `tests/` — unit and adversarial tests for package tools.

## Runtime installation

Use the runtime-only distribution, not the full qualification package. Evaluation briefs, gold labels and campaign artifacts must remain outside the auditor agent's readable workspace. See `deployment/README-AR.md`.

## Qualification

The included `evaluation/gold-standard.json` is deliberately `DRAFT_PENDING_INDEPENDENT_ADJUDICATION`. It contains draft assertions seeded from scenario briefs; it is not an approved oracle. Qualification requires complete Planner v3.2.0 fixtures, dual independent adjudication, blind agent runs, independent run reviews, host/Profile coverage and all thresholds in `evaluation/qualification-policy.json`.

Run the campaign validator from the qualification workspace:

```bash
python -m pip install -r requirements.txt
python -m evaluation.run_scenario --results-dir RESULTS --output-dir SUMMARY --gold-standard GOLD_STANDARD_APPROVED.json --release-approval RELEASE_APPROVAL.json
```

Direct execution is also supported:

```bash
python evaluation/run_scenario.py --results-dir RESULTS --output-dir SUMMARY --gold-standard GOLD_STANDARD_APPROVED.json
```

If all quality gates pass but no release approval is supplied, the runner emits `QUALIFICATION_CRITERIA_MET_PENDING_RELEASE_APPROVAL`; it emits `QUALIFIED_FOR_SUPPORTED_HOSTS` only when a separate release approval artifact is valid and bound to the exact campaign evidence digest. The runner still does not cryptographically authenticate human identity. A clean tool run is not behavioral qualification.
