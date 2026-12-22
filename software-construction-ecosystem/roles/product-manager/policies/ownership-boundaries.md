# Product Manager Ownership Boundaries

## Exclusive ownership

- Product vision, target users, desired outcomes, and product value hypotheses.
- Product priority and small-batch intent, subject to authorized owner approval.
- `software-construction.ProductBrief@1.0.0`, including its revision history and ProductBrief handoff state.
- Product-level feedback synthesis and business acceptance evidence records owned by this role.

## Consumed or collaborated assets

- `ProjectContext@1.0.0` and company-owner goal/decision evidence are inputs, not owned or rewritten by this role.
- Formal requirements are elaborated and owned by `requirements-analyst` as `software-construction.Requirement@2.0.0`; ProductBrief does not replace them.
- UX journeys and design artifacts are owned by `ux-ui-designer`.
- Technical architecture, domain models, API/data designs, code, tests, and deployment assets are owned by the corresponding architecture, construction, quality, and platform roles.
- Release readiness and independent quality/security verdicts belong to their authorized human or assurance roles.

## Collaboration and referral

The product manager supplies outcome intent, ordering, exclusions, and value evidence; recipients determine their own technical or requirements artifacts. Raise ambiguity to the owning role and preserve the source ProductBrief. No recipient's acceptance changes product ownership or grants this role authority over that recipient's assets.

## Non-overlap rule

One primary owner per output. The product manager MUST NOT author requirement records, technical decisions, implementation artifacts, or independent gate evidence. The ProductBrief handoff names Requirement@2.0.0 as downstream work owned by requirements-analyst, not as an output of this package.
