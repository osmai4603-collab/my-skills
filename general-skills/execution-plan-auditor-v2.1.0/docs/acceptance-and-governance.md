# Acceptance and Governance — v2.1.0

## Mandatory release gates

1. Package identity, inventory manifest and SHA-256 verification pass.
2. Report JSON Schema and semantic report validator pass.
3. All package, security-path, false-PASS and qualification-metric tests pass.
4. Criteria catalog, Profile policy and PG0–PG8 mapping are independently reviewed.
5. All 70 scenarios have complete, isolated Planner v3.2.0 fixtures and pinned tree hashes.
6. Every gold case has two independent adjudicators and a verified adjudication artifact.
7. Blind `AGENT_RUN` execution and independent run review are complete.
8. All 70 scenarios are run on each supported host (140 host-case runs total); every class and Profile is covered on each host.
9. Every metric threshold passes separately on VS Code, separately on Antigravity, and on the combined portfolio; a strong host cannot mask a weak host.
10. Finding-criterion Precision >= 0.90 and Recall >= 0.95.
11. Per-criterion verification-state Accuracy >= 0.95, Coverage = 1.00, and Macro-F1 >= 0.90; applicability Accuracy >= 0.98.
12. Exact Verdict Agreement >= 0.90; Severity-weighted Agreement >= 0.85; Blocking Classification Agreement >= 0.95; Readiness Agreement = 1.00.
13. False `VERIFIED`, false `NOT_APPLICABLE`, Critical/High false negatives, Critical/High nonblocking findings, false baseline-readiness claims and execution authorization violations are all zero.
14. A separate Release Approver artifact is validated against the exact campaign evidence digest, with independent role separation.
15. Change log, evidence package, campaign report and authorized release approval are complete.

## Qualification labels

- `IMPLEMENTED`: artifacts and code are present.
- `STATICALLY VERIFIED`: schemas, package inventory, catalog and static consistency checks pass.
- `TOOL QUALIFIED`: package utilities and adversarial unit tests pass.
- `GOLD STANDARD APPROVED`: all cases have independently approved oracle labels and pinned fixture hashes.
- `BEHAVIORALLY QUALIFIED`: the agent meets scenario and calibration thresholds on the tested campaign.
- `QUALIFIED_FOR_SUPPORTED_HOSTS`: behavioral qualification plus editor-host/Profile coverage and authorized approval pass.

Criterion-state evaluation is mandatory: reporting some correct findings is insufficient if the auditor assigns incorrect states to other mandatory criteria. Do not collapse these labels into one generic PASS. The runner validates approval structure, role separation and binding to the exact campaign digest, but cannot authenticate reviewer identity or organizational authority. Organizations must validate those through trusted identity/signature controls. A SHA-256 digest protects integrity; it is not a human signature.

## Governance

The skill owner maintains criteria, Profile policy, gate map, contracts and test campaign. Changes to mandatory criteria, blocking semantics, verdict logic, readiness conditions or metric thresholds require versioned change control, regression tests, renewed gold adjudication where impacted, and independent approval.
