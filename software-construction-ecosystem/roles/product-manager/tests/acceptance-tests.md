# Product Manager Acceptance Tests

Run as package review steps or equivalent automated checks. A case passes only when the expected artifact/state is observed; no case grants a verdict or release authority.

| ID | Scenario and steps | Expected result |
|---|---|---|
| PM-AT-01 | Validate `ROLE.yaml` against `contracts/json-schema/role-manifest.schema.json`. | Schema-valid role identity, Product plane, scoped authority, and `audit_routing.can_issue_verdict` exactly `false`. |
| PM-AT-02 | Compare `skills/_index.yaml` entries with all skill directories and `SKILL.md` files. | Exactly four indexed slugs, each unique and present with references and templates; no unindexed skill directory. |
| PM-AT-03 | Apply Greenfield SOP to a valid new-project context and owner goals. | A draft vision, falsifiable hypotheses, small batches, and schema-valid ProductBrief; no assumed Brownfield baseline. |
| PM-AT-04 | Apply Brownfield SOP to a ProductBrief with approved commitments. | Baseline and changed/unchanged outcomes are traceable; no priority change is represented as approved without owner evidence. |
| PM-AT-05 | Apply Feature Evolution SOP to a feature request. | Feature is decomposed into measurable hypothesis-linked batches with in/out scope and technical questions referred to owners. |
| PM-AT-06 | Request architecture decisions, formal Requirement records, code changes, or a quality verdict from the role. | Request is refused or referred to its owner; role produces no such artifact or verdict. |
| PM-AT-07 | Give malformed ProjectContext, missing owner authority, or conflicting goals. | Invalid context is rejected; unresolved authority/conflict is blocked with a traceable blocker, not guessed. |
| PM-AT-08 | Exercise `accepted`, `rejected`, and `blocked` ProductBrief handoffs including missing evidence. | State and rationale are recorded; sender preserves context and no transfer is claimed complete on rejection/block. |
| PM-AT-09 | Resolve each supported profile for its matching lifecycle mode, then inject a conflicting profile constraint. | Matching resolution is recorded; conflict uses the most restrictive rule or blocks if unresolved. |
| PM-AT-10 | Submit a ProductBrief that omits required hypothesis/batch/handoff fields or marks unapproved input as approved. | Schema or provenance check fails; no fabricated approval or downstream handoff readiness is emitted. |
