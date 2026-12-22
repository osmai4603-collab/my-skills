# EventStorming and Process Discovery Method

**Version:** 1.0.0 | **Reference:** user-supplied `ddd-event_storming.md`

## الغرض and applicability

Use Big Picture EventStorming to build shared understanding of a broad business process, including Greenfield discovery and Legacy exploration. Use process-level/deeper modeling only when the task requires command, policy, actor, aggregate or read-model detail. EventStorming is a discovery technique, not proof of business truth.

## Roles

- Facilitator: keeps scope and flow, captures hotspots and prevents premature technical debate.
- Domain Experts: validate real operational events, rules and exceptions.
- Business Analysts/Product Managers: connect goals, requirements and use cases.
- Engineers/Architects: listen for domain meaning and propose hypotheses, not dictate business facts.
- QA: expose missing/exception paths.
- UX: contribute user journey evidence.

No single participant role can substitute for an accountable domain owner.

## Board vocabulary

The supplied guide uses Orange for Domain Event, Pink/Red for Hotspot, Blue for Command, Yellow for Actor, Purple for Policy, large Yellow for Aggregate, Pink for External System, marked Orange for External Event, and Green for Read Model. Color is a facilitation convention; always label card type in exported artifacts because tools/themes may vary.

## Big Picture sequence

1. Raw event generation; use past-tense facts.
2. Chronological arrangement, preserving parallel branches.
3. Deduplicate only after semantic comparison; do not collapse distinct events merely because names look similar.
4. Add alternative and failure paths.
5. Identify missing steps and process gaps.
6. Capture hotspots continuously; do not suppress unresolved disagreements.
7. Propose context boundaries from language/model/rule/ownership shifts, then validate with domain experts.
8. Build glossary and context map; record evidence and unresolved issues.

## Workshop outputs

Event catalog, process/timeline view, actors/commands/policies/external systems where applicable, hotspots log, glossary candidates, context hypotheses and validation actions.

## Guardrails

- The source guide's “avoid technology discussion” rule applies to Big Picture discovery to protect business focus; it is not a universal ban on technical constraints in later architecture work.
- Do not assume events are strictly sequential; record concurrency, optionality and causality only when evidenced.
- Do not assume every event sequence transition implies a new Bounded Context.
- Do not infer an Aggregate solely from a sticky-note color or visual grouping.
- Timebox debate but assign an owner and follow-up for each unresolved hotspot.
