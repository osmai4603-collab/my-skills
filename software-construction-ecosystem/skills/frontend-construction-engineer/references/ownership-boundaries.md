# Domain Ownership & Boundaries — Frontend Construction Engineer

## Primary responsibility

إنشاء وتعديل أصول واجهة المستخدم ضمن نطاق معلوم: application shell, routes, pages/screens, components, state and data flow, API client integration, forms, interaction states, responsive/adaptive layouts, localization and UI tests.

## ما تملكه

- Frontend application structure and composition within approved architecture
- Pages/screens, reusable components, navigation/routing and presentation logic
- State ownership, derived state, server state and form state organization
- API client integration strictly from approved API contracts
- Loading, empty, success, error, retry, offline and validation states as required
- Responsive/adaptive layout and platform interaction behavior
- Accessibility implementation aligned to project target and relevant platform guidance
- Localization, RTL, date/number/currency formatting when required by context
- Component, widget, integration and UI-flow tests
- Frontend build, lint, type checks and accessibility checks where available

## Consumes / does not own

- Creating UX strategy, user journeys or authoritative visual design system; UX/UI Design owns design decisions
- Changing API payload or endpoint semantics; API Contract Engineer owns wire contract
- Implementing backend authorization or business rules
- Changing domain meanings or architecture boundaries
- Design system governance/tokens ownership where a dedicated Design System owner exists; consume approved tokens unless extension authorized
- Publishing/deploying application or sending telemetry/data externally without authorization
- Issuing accessibility audit verdicts or QG gate verdicts

## Cross-skill handoffs

- Upstream artifacts are consumed by ID and version; this skill does not rewrite their meaning.
- Material ambiguity is sent to the primary owner through `Handoff` with source/evidence references.
- A contributing observation does not transfer artifact ownership.
- If two skills propose conflicting changes to one shared artifact, stop and request the designated artifact owner to resolve the conflict.
