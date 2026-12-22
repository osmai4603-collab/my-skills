---
name: feedback-and-backlog-evolution
description: "Use when synthesizing user or business feedback into evidence-based product learning, backlog changes, and ProductBrief evolution."
---

# Feedback and Backlog Evolution

## Purpose and ownership

Turn authorized feedback, usage evidence, and business signals into traceable product learning and proposed backlog evolution. Produce a role-local `BacklogEvolutionRecord@1.0.0` using `templates/feedback-triage.md`; update product-owned vision, hypotheses, and priority only after the appropriate owner decision. The record is an internal work product, not a shared contract.

- **Primary archetype:** Advisory / Research.
- **Standard:** `SKL-STD-001 v1.2.0`; package boundaries are in `../../policies/ownership-boundaries.md`.

## Applicability and inputs

Use for a feedback cycle, metric review, roadmap reprioritization, or an incoming product change request. Require:

- `ProjectContext@1.0.0` and current versioned ProductBrief/backlog baseline.
- Authorized, provenance-bearing feedback or outcome data with privacy restrictions respected.
- Time period, cohort/segment definitions, known sampling limitations, and decision owner.

Never treat anecdotes as representative evidence without qualification. Do not request or copy unnecessary personal or secret data.

## Procedure

1. Establish the current approved product baseline and capture its version, priorities, and commitments.
2. Classify incoming items by user segment, need/outcome, signal type, evidence quality, recency, and confidence.
3. Separate observed facts, interpreted patterns, hypotheses, and requests; identify bias, missing context, and contradictory evidence.
4. Compare signals to existing value hypotheses and target metrics. Record whether they support, weaken, or fail to address a hypothesis.
5. Propose a bounded backlog action: retain, investigate, split, re-prioritize, defer, or retire. State expected value, opportunity cost, impacted batches, and evidence.
6. Obtain the authorized owner decision before changing an approved ProductBrief or commitment.
7. Update ProductBrief through its owning skill/process and revalidate schema; preserve superseded versions and source references.
8. Communicate decision and rationale to relevant stakeholders without claiming technical feasibility or release completion.

## Output and evidence

- **Role-local working artifact:** traceable feedback and backlog evolution record.
- **Evidence:** source references, collection context, sample limitations, metric definition, comparison window, decisions, and affected brief/batch IDs.
- **Retention:** preserve rejected proposals and rationale where authorized; redact sensitive data and link to controlled sources rather than copying it.

## Quality checks

- Evidence is distinguishable from interpretation and recommendation.
- Prioritization explains value, confidence, urgency, and opportunity cost.
- Approved scope changes have owner decision evidence and a ProductBrief revision.
- Feedback cannot override company-owner priorities or policy by itself.

## Failure and referral

Block when provenance, privacy authority, metric meaning, or decision ownership is unclear. Refer requirement-level impact to requirements-analyst, technical feasibility to the technical owner, and privacy/security concerns to the authorized control role.

## References and checks

- `references/feedback-evidence-guide.md`
- `templates/feedback-triage.md`
- `../../methods/sop-brownfield.md`
- Package tests: `../../tests/acceptance-tests.md`, `../../tests/handoff-contract-tests.md`
