# Greenfield Product Discovery SOP

## Purpose and applicability

Use when the product or initiative has no approved product baseline. Do not require an existing backlog or imply technical design decisions.

## Inputs

- `ProjectContext@1.0.0`, including lifecycle mode and resolved project/environment profiles.
- Traceable company-owner goals with decision authority, beneficiaries, and success signals.
- Work-package scope, approval constraints, stakeholders, and requested decision date.

## Procedure

1. Validate context and owner-goal provenance; mark missing or conflicting authority as blocked.
2. State the target users, unmet need, product vision, desired outcomes, and explicit assumptions.
3. Convert the most important assumptions into falsifiable value hypotheses with target metrics and validation methods.
4. Propose a prioritized sequence of small outcome batches; define goal, hypothesis links, in/out scope, and observable success criteria.
5. Review trade-offs with the authorized owner. Keep draft, in-review, and approved states distinct; record approval evidence rather than inferring it.
6. Validate the complete ProductBrief against the shared schema and hand it to requirements-analyst as described in `contracts/handoffs.md`.

## Quality and acceptance checks

- Vision answers what user outcome is sought and why it matters.
- Hypotheses are testable; batches are small, ordered, and traceable to hypotheses.
- Technical implementation, architecture, and formal Requirement records are not asserted as product decisions.
- Every material goal, assumption, approval, and open question has a source or an explicit unresolved state.

## Completion, recovery, and handoff

- **Completion:** schema-valid ProductBrief and traceable owner disposition; set `handoff.status` to `ready` only when the requirements analyst has a usable brief.
- **Recovery:** preserve drafts and decision history; revise through a new versioned change after authorized direction.
- **Handoff:** use the ProductBrief@1.0.0 handoff record. Record accepted, rejected, or blocked explicitly.
- Stop and escalate missing authority, conflicting goals, or requests outside the product boundary.
