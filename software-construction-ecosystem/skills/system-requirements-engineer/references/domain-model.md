# Requirements Domain Model

**Owner:** `software-construction.system-requirements-engineer` · **Version:** `1.0.0`

## Core concepts

| Concept | Meaning | Key distinction |
|---|---|---|
| Business goal | Outcome an organization intends to achieve | Not a feature or implementation choice. |
| Stakeholder need | Capability, outcome or constraint expected by a stakeholder | Must be attributed to a role/source. |
| System boundary | What is inside the system and what interacts from outside | Not the detailed architecture decomposition. |
| Requirement | A documented obligation, capability or constraint that can be reviewed and verified | Must be atomic, sourced, owned and testable or explicitly blocked. |
| Acceptance criterion | Observable condition for accepting a requirement | Not a test case implementation or a test-suite verdict. |
| Business rule candidate | A policy or decision rule evidenced or proposed by a stakeholder | Remains a candidate until an authorized owner confirms it. |
| Quality target | Measurable quality outcome with metric, conditions, target and measurement method | Does not prescribe the architecture or control implementation. |
| Assumption | An unverified proposition temporarily used to progress analysis | Must include impact and validation owner. |
| Open question | A missing decision or fact required to proceed confidently | Must have an owner and impact. |
| Decision | An authorized resolution of a question, conflict or trade-off | Must record authority and rationale. |
| Baseline | Versioned, reviewed set of requirement records and associated governance metadata | Approval is distinct from draft or review. |
| Traceability link | Explicit relationship between a source/need, requirement and downstream artifact | Link presence does not prove semantic correctness. |

## Requirement taxonomy

The contract `Requirement@2.0.0` uses stable top-level `kind` values and a refining `subtype`.

- `business`: business outcome, policy outcome or capability objective.
- `functional`: system behavior, actor interaction, use case, workflow or response.
- `non_functional`: measurable quality attribute or operational characteristic.
- `constraint`: mandatory limit or boundary on acceptable solutions.
- `business_rule`: rule governing business decisions, eligibility, calculations or state transitions.
- `integration`: behavior or obligation at a system boundary, external interface or event exchange.

Suggested subtypes include `stakeholder`, `user`, `workflow`, `data`, `interface`, `integration`, `performance`, `availability`, `reliability`, `resilience`, `security`, `privacy`, `accessibility`, `usability`, `compatibility`, `scalability`, `auditability`, `maintainability`, `supportability`, `portability`, `retention`, `migration`, `operability`, `compliance` and `transition`. A subtype must not create a new domain ownership claim.

## Requirements vs design

A requirement states an externally meaningful obligation or outcome. A design describes a proposed means of satisfying it. When a request specifies a solution, preserve its source wording as a proposal/constraint only when the authorized stakeholder confirms it is mandatory; otherwise record it as a candidate solution and elicit the underlying need.

## Quality dimensions

Use the taxonomy in `evidence-standard.md`. Select only attributes relevant to the system and its context; do not create a checklist requirement for every possible attribute.
