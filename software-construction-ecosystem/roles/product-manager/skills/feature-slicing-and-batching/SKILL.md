---
name: feature-slicing-and-batching
description: "Use when decomposing product outcomes or features into prioritized, independently valuable small delivery batches."
---

# Feature Slicing and Batching

## Purpose and ownership

Convert an approved or explicitly proposed product outcome into a bounded, ordered set of small batches. Produce a role-local `ProductBatchPlan@1.0.0` working artifact to help populate the `small_batches` array in ProductBrief. This is planning material, not a new shared contract or authorization to build.

- **Primary archetype:** Design / Specification.
- **Standard:** `SKL-STD-001 v1.2.0`; role boundaries are in `../../policies/ownership-boundaries.md`.

## Applicability and inputs

Use when the product vision needs a minimum viable increment, roadmap sequence, or feature decomposition. Require `ProjectContext@1.0.0`, a versioned ProductBrief or owner-authorized proposed outcome, linked value hypotheses, constraints, and a decision owner. For an existing product, first establish the baseline via `../../methods/sop-brownfield.md`.

Do not assume technical feasibility, architecture, or effort estimates. Route these questions to the appropriate technical role.

## Procedure

1. Confirm that the outcome is traceable to a ProductBrief vision or an authorized owner goal.
2. Identify user-visible value, target metric, dependencies, constraints, and exclusions.
3. Slice by independently observable outcome or learning value; avoid batches that are merely layers, components, or technical tasks unless an engineering owner requests them for coordination.
4. Sequence batches by value, risk, learning, dependencies, and explicit owner priorities. Record trade-offs rather than silently changing priorities.
5. For each batch, define a unique ID, title, goal, hypothesis IDs, in-scope and out-of-scope items, success criteria, priority, and proposed status.
6. Check that boundaries are small enough for early feedback, coherent to a user, and not dependent on unsupported technical assumptions.
7. Review the proposed plan with the product owner; transfer accepted batch data to ProductBrief using the exact shared schema.

## Output and evidence

- **Role-local working artifact:** batch plan using `templates/batch-plan.md`.
- **Published artifact:** this skill does not publish an independent shared contract; ProductBrief remains owned by `product-vision-and-prd`.
- **Evidence:** source ProductBrief version, owner priority decisions, hypothesis links, dependencies, assumptions, exclusions, and rationale for sequencing.

## Quality checks

- Every batch maps to at least one hypothesis and has clear user/business value.
- Batches have explicit in/out scope, observable acceptance outcomes, unique IDs, and honest status.
- Dependencies and ordering are visible; no batch is claimed approved without evidence.
- Product batch boundaries do not prescribe technical architecture or formal Requirement content.

## Failure and referral

Stop if the outcome or priority authority is unclear, dependencies imply unapproved scope, or slicing depends on speculative technical choices. Escalate with a bounded blocker; request feasibility input from the owning architecture/engineering role without transferring product priority ownership.

## References and checks

- `references/small-batch-design-guide.md`
- `templates/batch-plan.md`
- Shared contract: `software-construction-ecosystem/contracts/json-schema/product-brief.schema.json`
- Package tests: `../../tests/acceptance-tests.md`, `../../tests/evaluation-rubric.md`
