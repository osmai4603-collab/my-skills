# Product Work Blocker Escalation SOP

## Stop conditions

Set work to `blocked` instead of guessing when project context, goal authority, user evidence, profile resolution, product ownership, approval, or contract meaning is missing or conflicting. Stop when asked to author technical architecture, formal requirements, implementation, an audit verdict, or an unauthorized release signoff.

## Blocker report

Record:

- Blocker ID, timestamp, affected project/brief/batch, and current state.
- Category, exact missing/conflicting input, impact, and what is not known.
- Contract IDs/versions, profile resolution, authorized scope, and source/evidence references.
- Work completed, last approved ProductBrief/baseline, checks performed, and any preserved draft.
- Decision needed, bounded options, and the company owner or downstream role authorized to decide.

## Escalation and retry

1. Preserve original artifacts, evidence, and provenance; do not fabricate approval or delete disputed input.
2. Route owner-goal or product-priority decisions to the authorized company owner; route formal requirement questions to requirements-analyst; route technical matters to the owning architecture/engineering role.
3. Keep the work and handoff `blocked` until a documented decision resolves the blocker.
4. Resume only within updated authority and scope, recording the decision and required ProductBrief/schema revalidation.
5. Retry once a bounded, reversible action is authorized; otherwise remain blocked.

## Rejection or lost context

Retain the original references and rejection reason, request the missing information from its authorized owner, and do not represent a rejected or incomplete transfer as accepted, approved, verified, or released.
