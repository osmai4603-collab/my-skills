# Execution Workflow — UX/UI Design Engineer

## Modes

- **Greenfield:** create scoped artifacts from approved requirements and architecture.
- **Brownfield Evolution:** discover and preserve current state; identify existing user changes before any write.
- **Targeted Change:** execute only an authorized Work Package and its explicit change scope.

## سير العمل

1. Capture project context, mode, authority and existing design-system baseline.
2. Confirm requirements, domain terms, user roles, workflows and API capability; record gaps.
3. Resolve product, technology, environment and assurance Profiles; do not imply tool support from a Profile name.
4. Define affected journeys/screens, exclusions, assumptions and acceptance boundaries.
5. Map user goals, task sequences, roles, permissions, alternate paths and exceptions.
6. Define navigation, information hierarchy, content labels and search/filter/sort patterns.
7. Specify interactions and all applicable asynchronous, validation, access and recovery states.
8. Define layout, component behavior, tokens, breakpoints, responsive/adaptive and platform constraints.
9. Map accessibility, keyboard/focus, contrast, motion, touch, semantic and localization constraints to testable handoff criteria.
10. Produce wireframes/prototypes/specifications; annotate decisions, traceability and unresolved matters.
11. Review against requirements, domain model, API capabilities and existing design system; run walkthroughs where available.
12. Record DesignArtifact, ProfileResolutionRecord, evidence and Handoff; capture ChangeSet if files were modified.

## Mandatory control points

- No workspace mutation before baseline, scope, permissions, plan and recovery are recorded.
- No external side effect without action-specific authorization.
- No destructive or irreversible change unless the user/authorized owner has approved the exact action, target and recovery limitations.
- Reassess downstream artifacts when an upstream contract, decision, requirement or Profile changes.
- Stop on conflicting sources, missing ownership, unknown state or out-of-scope request.
