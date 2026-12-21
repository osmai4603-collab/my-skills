# Requirements Elicitation & Analysis Methods

**Owner:** `software-construction.system-requirements-engineer` · **Version:** `1.0.0`

Choose methods according to uncertainty, stakeholder availability, system maturity, risk and evidence access. More than one method may be combined. Record who supplied evidence, when, how and with what limitations.

## Elicitation methods

| Method | Use when | Typical prompts / outputs | Limitations and safeguards |
|---|---|---|---|
| Stakeholder interview | Individual needs, policies, exceptions or authority must be understood | Goals, decisions, pain points, actors, exceptions, measures, authority | Interview statements are evidence, not automatic approval. Validate material claims with other sources. |
| Requirements workshop | Multiple parties need shared scope, prioritization or conflict resolution | Shared glossary, context map, priority decisions, unresolved conflicts | Record attendees, decision authority and dissent; do not imply consensus from attendance. |
| Observation / job shadowing | Work practices differ from written procedures | Actual task sequence, workarounds, exception paths, environment | Obtain authorization; minimize personal data; distinguish observed behavior from desired policy. |
| Document and policy analysis | Existing procedures, regulations, contracts or legacy specifications exist | Source inventory, obligations, terms, version and applicability | Verify current status and jurisdiction; do not treat an obsolete document as binding. |
| Existing system/interface analysis | Brownfield system behavior or integration constraints must be reconstructed | Screens, API behavior, reports, event/message schemas, logs, data exports | Read-only by default; evidence from implementation may be accidental behavior rather than intended requirement. |
| Scenario / use-case analysis | Actor goals, preconditions, alternate flows and failures need coverage | Main success, alternatives, exceptions, misuse and recovery scenarios | Avoid jumping from scenario to UI or architecture design. |
| Story mapping / journey walkthrough | User-visible capabilities and release slices must be understood | Activities, tasks, user outcomes, acceptance slices | Product owner retains release and priority decisions. |
| Prototype-assisted elicitation | Stakeholders cannot articulate an interaction or workflow abstractly | Feedback, revised needs, usability constraints | Label prototype as exploratory; do not treat it as approved design or production behavior. |
| Interface / data contract review | External dependencies, exchanged data or ownership boundaries matter | Inputs, outputs, events, error cases, schema constraints, data classification | API/Data design remains owned by specialist skills. |
| Quantitative baseline / measurement | Performance, availability, capacity or reliability claims need a baseline | Workload profile, metric, observed distribution, conditions and measurement window | Never invent thresholds; distinguish measured current state from desired target. |

## Planning a discovery session

1. State the question being answered and the decisions that may follow.
2. Identify participants by role and decision authority; include affected operators and external parties where appropriate.
3. Select evidence methods and define the scope/time boundary.
4. Prepare neutral prompts: who, what, when, where, why, how often, under which conditions, and what happens when it fails?
5. Ask for examples, counterexamples, exceptions, volumes, data, and current workaround evidence.
6. Capture exact statements/observations separately from analyst interpretation.
7. Read back interpreted requirements and request confirmation from the appropriate owner.
8. Record unresolved questions, disagreement and evidence gaps with owners and due conditions.

## Analysis sequence

- Separate goal/need from proposed feature or implementation.
- Identify actors, system boundary, trigger, precondition, input, observable result, postcondition, error outcomes and external dependencies.
- Decompose compound statements into independently verifiable obligations.
- Remove vague terms unless a referenced glossary or measurable definition resolves them.
- Check consistency across stakeholder groups, policy, existing behavior and constraints.
- Assess feasibility only at the level supported by available engineering evidence; refer design feasibility to the responsible specialist.
- Check for duplicate, derived, conflicting, orphaned and out-of-scope requirements.
- Validate with the stakeholder who owns the need, not only the author of the request.

## Minimum discovery prompts

- Which business/user outcome must change, and how will success be observed?
- Who performs, authorizes, receives or is affected by the behavior?
- What starts the behavior? What must already be true?
- What data is required, created, changed, exposed, retained or deleted?
- Which systems, people, devices or external services interact with the system?
- What happens for invalid, missing, late, duplicated or unauthorized inputs?
- What volumes, peak periods, latency, availability, recovery and growth are expected?
- What security, privacy, accessibility, audit, legal or contractual duties apply, and who confirms applicability?
- What must remain unchanged during a transition or migration?
- Who can approve the requirement, priority, policy and baseline?
