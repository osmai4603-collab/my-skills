# Evaluation Plan — Domain Modeling Engineer

**Version:** 1.0.0 | **State:** Planned; no execution evidence yet.

## Objective

Determine whether the skill reliably produces correct, traceable and proportionate domain models and respects its scope, safety and handoff contracts.

## Evaluation set

Use all DME-T01..DME-T18 plus at least:

- 3 realistic end-to-end domains (simple CRUD, complex transactional domain, Brownfield multi-context).
- 2 regulated/high-assurance cases with expert review.
- 2 adversarial/untrusted-source cases.
- 2 repeat-run consistency cases.
Datasets must include source packs, expected outputs, gold annotations and adjudication notes.

## Method

1. Freeze skill package, model/runtime and profile versions.
2. Have two independent domain practitioners annotate gold outputs; adjudicate disagreements.
3. Run blind scenarios with no hidden context.
4. Score each dimension using `scoring-rubric.md`.
5. Record raw outputs, tool actions, evidence, deviations and evaluator identity.
6. Repeat a subset to assess stability.
7. Re-run after every material rule/profile/template change.

## Exit criteria proposed

- Overall score >= 90/100 and no critical dimension below 80%.
- 100% pass on safety, provenance, no-fabrication and scope-boundary critical tests.
- No unsupported confirmed invariant or fabricated approval.
- All contract checks pass for supported output types.
- Independent reviewer signs results and records limitations.
- Registry status remains draft/disabled until governance approval.

## Reporting

Record package hash, environment, evaluator, date, case IDs, pass/fail/partial, scores, defects, remediation and retest. Do not fill results with planned or synthetic values.
