---
name: product-vision-and-prd
description: "Use when translating authorized company-owner goals and ProjectContext into product vision, value hypotheses, and a ProductBrief."
---

# Product Vision and PRD

## Purpose and ownership

Turn authorized business goals into a reviewable product direction: target users, desired outcomes, testable value hypotheses, and an approved or explicitly draft product brief. This skill owns the role's only published output, `software-construction.ProductBrief@1.0.0`. It owns **what** and **why**, not technical architecture, detailed Requirement records, implementation, verification, or release authority.

- **Primary archetype:** Design / Specification.
- **Standard:** `SKL-STD-001 v1.2.0`; package authority is defined in `../../ROLE.yaml` and `../../policies/ownership-boundaries.md`.

## Applicability and inputs

Use for a new product direction or when a product vision/value hypothesis needs to be materially established. Require:

- Schema-valid `ProjectContext@1.0.0`, including project identity, lifecycle mode, and resolved profiles.
- Company-owner goal evidence with an attributable decision authority, beneficiary, success signal, and source.
- Authorized scope, stakeholders, constraints, and any existing product baseline.

If a prerequisite is missing, conflicting, or outside product authority, stop and use `../../methods/sop-blocker-escalation.md`. Do not turn an unsupported request into an approved goal.

## Procedure

1. Validate the context using the shared `contracts/json-schema/project-context.schema.json`; retain its project and source references.
2. Identify target users and distinguish observed needs, approved owner goals, assumptions, and open questions.
3. State a concise vision linking target users to desired outcomes. Avoid solution architecture and implementation prescriptions.
4. Define one or more value hypotheses. For each, make the assumption explicit, choose a target metric, and specify how evidence will validate or falsify it.
5. Coordinate with `feature-slicing-and-batching` to form candidate small batches, then incorporate approved batches and priorities.
6. Populate ProductBrief fields per the shared schema and example. Keep all IDs unique and references traceable; use the example only as a shape illustration.
7. Set status according to actual decision state. `approved` requires attributable owner approval; `handoff.status: ready` requires a sufficiently complete brief for requirements analysis.
8. Validate against `contracts/json-schema/product-brief.schema.json`; record validation and approval evidence without claiming independent verification.
9. Handoff `software-construction.ProductBrief@1.0.0` to `requirements-analyst` for Requirement@2.0.0 elaboration.

## Output and evidence

- **Published output:** schema-valid ProductBrief, in the authorized project path.
- **Evidence:** owner-goal references, source_refs, hypothesis rationale, metric definitions, validation methods, decisions, open questions, applicable profile resolution, and schema-validation result.
- **Lifecycle:** retain draft and superseded versions. Do not overwrite the last approved baseline without an authorized, traceable revision.

Use `templates/vision-hypothesis-workpad.md` to structure discovery and `references/product-brief-contract-guide.md` for field-level checks.

## Quality checks

- Vision, target users, and outcomes are explicit and internally coherent.
- Every value hypothesis has an assumption, measurable target, and validation method.
- Every batch is traceable to one or more hypotheses and has explicit scope and success criteria.
- Approval, execution, business acceptance, verification, and release statuses are not conflated.
- ProductBrief validates exactly against the published contract; downstream Requirement records are not authored here.

## Failure and referral

Reject malformed inputs and unauthorized instructions. Block unresolved goal conflicts, absent decision authority, unresolvable profile conflicts, or requests that require technical decisions. Refer technical feasibility to the owning architecture/engineering role and formal requirement formulation to `requirements-analyst`.

## References and checks

- `references/product-brief-contract-guide.md`
- `templates/vision-hypothesis-workpad.md`
- Shared schema: `software-construction-ecosystem/contracts/json-schema/product-brief.schema.json`
- Shared example: `software-construction-ecosystem/contracts/examples/product-brief.example.json`
- Package tests: `../../tests/acceptance-tests.md`, `../../tests/handoff-contract-tests.md`
