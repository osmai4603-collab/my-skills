# Sampling, Confidence, Severity, and Prioritization Guide

> Model version: 1.0.0

## 1. Purpose

Use this guide when the system is too large to inspect every function or scenario in equal depth. Sampling is a
transparent scope-management method, not a substitute for reviewing known critical requirements.

## 2. Risk-based sampling

### 2.1 Build the population first

Before selecting samples, establish the audit unit and agreed scope, then identify the available population:
capabilities, workflows, actor types, state transitions, integrations, rules, and scenario categories. A selected
Project Type Profile may guide where to discover that population, but its prompts do not expand scope or make a behavior
mandatory. Record any parts of the population that could not be inventoried.

### 2.2 Prioritize using observable factors

Consider these factors and record the rationale:

- business impact if the behavior is wrong or unavailable;
- financial, legal, safety, privacy, or contractual consequence where applicable;
- frequency and reach of the workflow;
- complexity and number of branches or state transitions;
- number of actors, systems, or handoffs involved;
- historical defects, recent changes, or known incidents;
- irreversibility or difficulty of correcting the outcome;
- uncertainty or weakness of existing evidence.

Do not fabricate a probability or a numeric risk score when the project has no calibrated method. A qualitative High /
Medium / Low sampling priority is acceptable with a rationale.

### 2.3 Sampling tiers

| Tier | Selection rule | Review treatment |
| --- | --- | --- |
| `A — Mandatory deep review` | Critical/high-impact capabilities, sensitive permissions, material calculations, irreversible operations, key integrations, known incidents, or explicit user priority | Trace all known mandatory requirements and applicable critical scenarios; do not sample away a known blocker |
| `B — Representative review` | Medium-impact capabilities with repeated patterns or shared implementation | Select representative instances and at least one relevant negative/boundary path; expand when variation is found |
| `C — Lightweight review` | Low-impact, low-complexity, stable, repetitive functionality | Review representative evidence and document what was not examined |

The tiers guide effort, not the final status. A sampled capability cannot be called fully verified if unexamined
mandatory scenarios remain.

### 2.4 Sample selection protocol

1. Define the audit population and scope boundary.
2. Identify A-tier items from impact and uncertainty, not convenience.
3. Cover each distinct actor/role, workflow branch, state model, integration pattern, and materially different
   implementation pattern.
4. For repeated features, select at least one normal path and the highest-risk relevant negative or recovery path.
5. Expand the sample when a defect suggests a shared root cause or repeated pattern.
6. Record the selected sample, selection rationale, excluded sample, and limitations.
7. Use full-population inspection where a single missed item could invalidate the claim or where the population is small
   enough to inspect completely.

Never claim statistical representativeness unless a valid sampling design and adequate population data support it. This
is generally risk-based judgmental sampling, not statistical sampling.

## 3. Confidence model

Confidence describes confidence in a specific finding or conclusion, not severity.

| Confidence | Criteria |
| --- | --- |
| `High` | Direct, specific, reproducible evidence supports the claim; source meaning and authority are clear; material contradictions have been resolved or explicitly bounded. |
| `Medium` | Several credible indicators support the claim, but one material link is indirect, static-only, partially observed, or not independently reproduced. |
| `Low` | The claim relies mainly on inference, incomplete or ambiguous sources, limited sampling, or unverified runtime behavior. |

Use lower confidence when evidence is stale, environment differs from the target, source authority is unclear, or
relevant artifacts are inaccessible. State what evidence would raise confidence.

Do not raise confidence merely because several files repeat the same unverified assumption. Correlated sources are not
independent corroboration.

## 4. Severity model

Severity describes the consequence of the issue if the observed or suspected behavior occurs. Apply the existing skill
definitions consistently:

- **Critical:** Essential business operation cannot be completed, material business outcomes can be wrong, a serious
  authorization boundary is bypassed, or a severe integrity problem is demonstrated or strongly evidenced.
- **High:** A significant capability or key workflow is materially impaired; important rules or permission boundaries
  are incorrect; substantial rework or business disruption is likely.
- **Medium:** A meaningful but bounded workflow, validation, report, integration, or exception behavior is defective or
  incomplete.
- **Low:** Localized issue with limited business impact, such as a minor confusing interaction or non-critical
  inconsistency.
- **Informational:** Observation or improvement opportunity without a demonstrated defect.

Severity must cite the affected business outcome and explain impact. Do not equate code complexity, number of files, or
developer effort with severity.

## 5. Priority is not the same as severity

Use severity for consequence and priority for remediation order. Priority may also depend on exposure, dependency, fix
lead time, upcoming release, reversibility, and decision ownership.

Suggested priority labels:

- `P0 — Immediate`: release/operation blocker or critical issue requiring immediate containment or decision.
- `P1 — Before next release`: high-impact defect or dependency that should be resolved before the affected scope is
  released.
- `P2 — Planned`: material medium-impact gap or systematic improvement with a scheduled owner.
- `P3 — Backlog`: low-impact or informational improvement.

Document any case where priority differs from severity and explain why. Do not use priority labels to hide a Critical
finding.

## 6. Confidence and severity matrix

Do not mechanically combine confidence and severity into a single score.

| Severity | High confidence | Medium confidence | Low confidence |
| --- | --- | --- | --- |
| Critical | Immediate confirmed/strongly evidenced finding; escalate | Urgent verification and containment assessment | Critical-risk investigation; do not state as confirmed |
| High | Prioritize remediation | Prioritize targeted verification and remediation planning | Investigate before asserting defect; retain visible risk |
| Medium | Plan correction | Verify scope and plan | Record as unverified risk or question |
| Low / Informational | Backlog or observe | Clarify if useful | Avoid over-reporting; state uncertainty |

A low-confidence critical concern should not disappear; it requires urgent evidence gathering. But it must not be
described as a proven defect.

## 7. Required sampling disclosure

Every report based on sampling must state:

- population identified and how it was derived;
- items selected and why;
- items not examined or unavailable;
- any sample expansion caused by findings;
- why the selection is judgmental or statistical;
- impact of unexamined items on confidence and readiness.
