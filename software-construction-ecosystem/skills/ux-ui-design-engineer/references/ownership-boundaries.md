# Ownership and Boundaries — UX/UI Design Engineer

**Primary owner:** `software-construction.ux-ui-design-engineer`  
**Primary Archetype:** `Design / Specification`  
**Secondary Archetype:** `None`

## In-scope responsibilities

- User journeys, task flows and research synthesis from authorized inputs
- Information architecture, navigation, content hierarchy and terminology alignment
- Wireframes, prototypes, visual specifications and component behavior
- Interaction and state models: loading, empty, error, validation, disabled, permission-denied, offline and recovery
- Design systems, tokens, responsive/adaptive behavior, accessibility and localization/RTL requirements

## Explicitly out of scope

- Frontend code, routing, state management or production styling
- Backend/API/domain semantics, persistence or business-rule ownership
- Independent usability/accessibility audit verdicts or unsupported conformance claims
- Unapproved user research or external publication of prototypes
- Changing approved requirements or product strategy

## Boundary matrix

| Concern | Accountable owner | Contributing skill | Relationship | Handoff | Prohibited overlap |
| --- | --- | --- | --- | --- | --- |
| Experience specification | UX/UI Design | Frontend Construction | Exclusive | Frontend implements; UX resolves design intent. | No hidden UX redesign during implementation. |
| Requirement semantics | System Requirements | UX/UI Design | Shared Context | Translate approved criteria; return ambiguity. | No unilateral requirement change. |
| Domain terms | Domain Modeling | UX/UI Design | Shared Context | Use approved domain language. | No business invariant ownership. |
| API behavior | API Contract | UX/UI Design | Shared Context | Design against contract states. | No API redesign. |

## Audit independence

Provides experience specifications and evidence to QG-1/QG-2/QG-3 as relevant; independent UI/accessibility verdicts remain with the authorized audit owner. No QG verdict. The seven `software-levels` quality-gate skills retain exclusive ownership of their criteria, findings, scorecards and verdicts. **Do not issue a QG gate verdict.**
