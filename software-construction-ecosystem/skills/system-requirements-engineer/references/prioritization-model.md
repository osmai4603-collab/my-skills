# Requirements Prioritization & Impact Model

**Owner:** `software-construction.system-requirements-engineer` · **Version:** `1.0.0` · **Status:** Decision support only

## Keep separate

- `Priority`: relative order for planning/release decisions.
- `Impact`: consequence if the need is not met.
- `Urgency`: time sensitivity or deadline.
- `Confidence`: strength of evidence supporting the estimate.
- `Effort`: estimated delivery cost/complexity, owned/confirmed by delivery specialists.
- `Risk`: combination of likelihood and consequence where a project risk model exists.

Do not collapse these into a single unqualified score.

## Weighted decision-support score

Rate each factor from 0 to 5 with a short evidence-based rationale. Use the following default weights only as a starting model; an approved project policy may replace them.

| Factor | Weight | Rating guide |
|---|---:|---|
| Business value / outcome contribution | 25% | 0 = none demonstrated; 3 = material contribution; 5 = directly enables a critical approved outcome |
| User/stakeholder impact | 20% | 0 = negligible; 3 = affects a major user group/task; 5 = blocks essential or broad user outcomes |
| Risk / compliance / harm reduction | 25% | 0 = no evidenced risk reduction; 3 = materially reduces a documented risk; 5 = addresses confirmed severe exposure/obligation |
| Time criticality | 15% | 0 = no time constraint; 3 = meaningful dependency/deadline; 5 = hard date or rapidly increasing consequence |
| Dependency / enabling value | 15% | 0 = isolated; 3 = enables several valuable items; 5 = blocks a major release/system capability |

Formula: `score = Σ((factor_rating / 5) × factor_weight) × 100`.

When evidence or an authorized prioritization decision is unavailable, use `not_assessed` rather than assigning an arbitrary low/medium value.

Suggested interpretation for discussion (not an automatic decision):

- `80–100`: strong candidate for `high` consideration.
- `60–79`: `medium` / high candidate depending on capacity and dependencies.
- `40–59`: `low` unless other justified constraints apply.
- `0–39`: `low` or reconsider scope/value; record rationale.

The score does not assign `critical`. Reserve `critical` for an explicitly authorized decision addressing a confirmed legal, safety, security, essential-continuity or similarly severe consequence. The score is not a substitute for mandatory work.

## Optional MoSCoW mapping

| MoSCoW | Requirement priority suggestion | Rule |
|---|---|---|
| Must have | `critical` or `high` | Must be justified by scope/obligation and approved by owner; not every stakeholder preference is a Must. |
| Should have | `high` or `medium` | Important; workaround or deferral is possible with acknowledged impact. |
| Could have | `medium` or `low` | Valuable but not essential for the target release. |
| Won't have this release | `deferred` | Explicit release decision; preserve the need and rationale for future review. |

Do not map MoSCoW automatically when project governance uses another method.

## Decision governance

For each prioritized requirement record:

- Factor values and evidence/rationale (or why scoring was skipped).
- Proposed priority and proposed release/scope where relevant.
- Dependencies, blocking items, cost/effort source and uncertainty.
- Decision owner, decision, date and decision reference.
- Revisit trigger (scope, deadline, risk, capacity, regulation or dependency changes).

If the owner is unknown or unavailable, leave the priority as proposed and mark approval as open. Never promote a recommendation to approved by the analyst.
