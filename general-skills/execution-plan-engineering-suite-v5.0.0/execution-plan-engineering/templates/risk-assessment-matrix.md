# Calibrated Risk Assessment Matrix — v1.0.0

This matrix is normative for `execution-plan-engineering` and `execution-safety` v3.2.0. Both skills must use the same factor names, weights, score bands, and escalation rules. A numeric score is a prioritization aid, not a statistically calibrated probability of loss.

## 1. Scoring factors and weights

Score each factor from 1 (lowest exposure) to 5 (highest exposure). Record the evidence and rationale for every score; do not score by intuition alone.

| Factor | Weight | 1 — Minimal | 2 — Limited | 3 — Material | 4 — Major | 5 — Severe |
|---|---:|---|---|---|---|---|
| `impact` | 3 | No user-visible effect; isolated cosmetic or internal issue | Small, contained feature degradation with simple correction | Material workflow interruption or contained business impact | Broad customer/service disruption or important business process affected | Severe safety, legal, financial-integrity, security, or production-data impact |
| `reversibility` | 3 | One-step rollback verified | Straightforward rollback with no persistent data conversion | Controlled rollback or forward-fix required | Recovery depends on backup, manual repair, or coordinated restoration | Irreversible or recovery path unknown/unproven |
| `data_sensitivity` | 3 | Public or synthetic test data | Internal non-confidential data | Confidential business data | Personal, financial, commercially sensitive, or secret-bearing data | Regulated/highly sensitive production data, credentials, or privileged secrets |
| `scope` | 2 | One isolated local file/artifact | One component or module | Multiple modules within one service | Multiple services, shared contracts, or cross-team boundaries | Broad cross-system/platform or production-wide scope |
| `uncertainty` | 2 | Known, repeatable, well-tested behavior | Known pattern with minor unfamiliarity | Partial specification or some unverified dependencies | New architecture, poorly understood dependencies, or external uncertainty | Unknown behavior with multiple critical unknowns and no reliable test path |
| `concurrency_external_effects` | 2 | Isolated, no shared or external side effects | Limited local shared state, reversible | Shared test resources or external API with controlled/idempotent behavior | Concurrent production-like activity or non-idempotent external side effects | Irreversible financial/external outcomes, duplicate posting/payment risk, or uncontrolled concurrent writes |

## 2. Weighted score

Calculate:

`score = sum(weight × factor_score) / sum(weights)`

Weights: `impact=3`, `reversibility=3`, `data_sensitivity=3`, `scope=2`, `uncertainty=2`, `concurrency_external_effects=2`. Store the score rounded to two decimal places. Do not manually override the calculated value.

| Weighted score | Base level |
|---:|---|
| 1.00–1.79 | `LOW` |
| 1.80–2.59 | `MEDIUM` |
| 2.60–3.59 | `HIGH` |
| 3.60–5.00 | `CRITICAL` |

## 3. Mandatory escalation rules

The base weighted level is a floor, not a ceiling. Apply these rules after calculating the weighted score:

- `CRITICAL` if any of `impact`, `reversibility`, `data_sensitivity`, or `concurrency_external_effects` equals 5.
- At least `HIGH` if any of those four factors is 4.
- A change involving production-data deletion, real financial posting/movement, production credentials/privileges, or an irreversible external transaction is `CRITICAL` regardless of the numeric average. Record the corresponding explicit `hard_escalation_triggers` value in the plan/handoff contract: `production_data_deletion`, `real_financial_posting_or_movement`, `production_credentials_or_privilege_changes`, or `irreversible_external_transaction`.
- An empty trigger array means each trigger was assessed and none applies; it must not be used when trigger applicability is unknown. Use `null` for `hard_escalation_triggers` while `UNASSESSED`, with a limitation; after assessment use an array, including `[]` only when no trigger applies.
- Missing information is not a low score. Set the assessment to `UNASSESSED`, level `UNKNOWN`, and record limitations. Do not approve high-impact work on an unassessed risk.

The validator enforces the weighted calculation and the hard escalation rules. It does not infer whether the selected factor scores accurately reflect reality; that remains an evidence-based review responsibility.

## 4. Minimum control response

| Level | Minimum controls |
|---|---|
| `LOW` | Preflight, scoped verification, and preserved change evidence |
| `MEDIUM` | Relevant integration checks and documented recovery/rollback approach |
| `HIGH` | Independent review, expanded verification, named recovery owner, and tested or otherwise evidenced recovery plan where practicable |
| `CRITICAL` | Explicit scoped authorization, independent review/approval as required by organizational policy, controlled execution window, verified recovery plan, stop criteria, and post-action verification; do not proceed if controls cannot be met |

## 5. Evidence and change control

For each risk assessment retain `risk_id`, description, category, all six factors, computed score, resulting level, mitigations, owner, review timestamp, and supporting evidence in the plan or handoff. Reassess when scope, data class, execution mode, dependencies, environment, or external side effects materially change.

A human reviewer may raise a level above the validator-computed level only by recording `manual_escalation_rationale`; the validator accepts a justified upward escalation but never a lower level. If the project requires a more conservative policy, the stricter policy wins.
