# Functional Audit Checklist

Use this checklist as a working record. Mark each item `Done`, `Gap`, `Not assessed`, `Blocked`, or `Not applicable` and
add evidence/decision IDs. Do not mark an item done merely because an artifact exists.

## Scope and preparation

- [ ] Audit mode (full/focused), role, scope, exclusions, audit unit, and product boundary stated.
- [ ] Project Type Profile model reviewed and primary profile selected, or `Custom / no matching profile` recorded.
- [ ] Profile ID/version, selection rationale, confidence, component profiles, and exclusions recorded.
- [ ] Architecture/deployment topology recorded separately from project type where known.
- [ ] Material profile dimensions assigned `Applicable`, `Not Applicable`, `Not Assessed`, or `Blocked` with rationale.
- [ ] User-authorized scope and project sources take precedence over profile prompts; no profile default is treated as a
  requirement.
- [ ] Required assessment references and selected profiles loaded for the audit depth.
- [ ] Applicable domain extension loaded independently and version recorded, if one exists.
- [ ] Business purpose, user groups, and authoritative sources identified.
- [ ] Requirements, UI, implementation, tests, and integration evidence inventoried.
- [ ] Inaccessible sources, environment limits, uninspected profile surfaces, and inspection limits recorded.

## Functional map and identifiers

- [ ] Business capabilities assigned stable `CAP-*` IDs and decomposed where needed.
- [ ] Actors, responsibilities, access scopes, and goals identified.
- [ ] Use cases and journeys assigned `UC-*` IDs where useful.
- [ ] Workflows, handoffs, decision points, and process ownership mapped.
- [ ] Key entities, states, transitions, and outputs identified.
- [ ] External systems and functional contracts identified.

## Requirements, rules, and decisions

- [ ] Requirements and acceptance criteria assigned `FR-*` / `AC-*` IDs where applicable.
- [ ] Requirements checked for ambiguity, atomicity, consistency, and testability.
- [ ] Business rules/invariants assigned `BR-*` IDs and linked to authoritative sources.
- [ ] Calculations, limits, dates, and domain-specific policies verified against approved sources.
- [ ] Missing or conflicting policies recorded as `DEC-*` open decisions.
- [ ] Missing features are not called defects without evidence that they are required.

## Traceability and evidence

- [ ] Requirement → capability → implementation → test traceability assessed.
- [ ] Implemented behavior → approved requirement/decision traceability assessed.
- [ ] Evidence items assigned `EV-*` IDs with source, observation, class, authority, and claim boundary.
- [ ] Test existence, inspection, execution, result, environment, and scenario coverage distinguished.
- [ ] Skipped/not-run tests are not represented as passed.
- [ ] Source conflicts are preserved and routed to the proper decision owner.

## Scenario and behavior coverage

- [ ] Main and alternate journeys reviewed.
- [ ] Validation, negative, and boundary scenarios reviewed where applicable.
- [ ] Actor/permission and data-scope enforcement reviewed at the correct boundary.
- [ ] Lifecycle, state transitions, terminal, correction, cancellation, or reversal paths reviewed where applicable.
- [ ] Duplicate, concurrency, partial-completion, failure, retry, and recovery behavior reviewed where applicable.
- [ ] Reports, exports, notifications, and status visibility reviewed.
- [ ] End-to-end integration outcomes and reconciliation reviewed where applicable.
- [ ] Usability observations separated from business-rule defects.

## Sampling, status, and readiness

- [ ] Review population and sample selection rationale recorded.
- [ ] Critical mandatory paths were not sampled away.
- [ ] Unexamined items and sample limitations disclosed.
- [ ] Canonical capability statuses applied using the completeness verification gates.
- [ ] Capability roll-up does not hide critical child gaps.
- [ ] Component profiles do not duplicate capabilities, findings, or scores.
- [ ] `Not Applicable` profile states are supported by scope/design rationale, not merely missing code or evidence.
- [ ] Confidence and severity are assessed independently.
- [ ] Numeric scoring, if used, discloses dimensions, denominator, weights, and limits.
- [ ] Functional readiness verdict is bounded to inspected functional scope.
- [ ] Production readiness is not inferred from functional evidence alone.

## Findings and closeout

- [ ] Findings assigned `FND-*` IDs and linked to source/evidence and affected capability/requirement/scenario.
- [ ] Expected and actual behavior are separated.
- [ ] Business impact, severity, confidence, priority, and uncertainty are stated.
- [ ] Recommendations include testable acceptance criteria.
- [ ] Open decisions identify the required decision owner and impact.
- [ ] Remediation is not performed without explicit authorization.
- [ ] Final report includes coverage counts, limitations, blockers, and residual risks.
