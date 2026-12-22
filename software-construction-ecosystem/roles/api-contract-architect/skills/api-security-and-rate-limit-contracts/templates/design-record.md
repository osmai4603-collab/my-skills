# API Security and Rate-Limit Contracts — Design Record Template

Copy this template into the authorized output location. Remove instructional placeholders only after providing evidence or explicitly marking the item not applicable.

## Identity and lifecycle
- Artifact ID / contract ID and version: `<stable-id@version>`
- Artifact version and status: `<SemVer>` / `draft | proposed | accepted | superseded`
- Owner / decision authority: `<role or named accountable owner>`
- Scope and output location: `contracts/api/policies/security-rate-limits/<file>`
- Applicable profile IDs / versions and resolution record: `<references or blocked>`

## Context and provenance
- Purpose and bounded scope: `<what is and is not decided>`
- Source requirements / inputs: `<IDs@versions, exact references>`
- Evidence and observation date: `<references, method, confidence>`
- Assumptions, unknowns, and unresolved decisions: `<explicit list>`

## Design content
- Operation / channel, consumer, identity, and trust boundary: `<specific, reviewable content>`
- Scheme, permissions, data classification, and authorization expectation: `<specific, reviewable content>`
- Rate limit key, quota, window, burst, response, retry guidance: `<specific, reviewable content>`
- Security owner, exceptions, assumptions, and validation evidence: `<specific, reviewable content>`

## Decision and consequences
- Alternatives considered: `<option, evidence, trade-off>`
- Selected proposal and rationale: `<decision or pending owner decision>`
- Consequences / risks / dependencies: `<positive, negative, and uncertain impacts>`
- Changes to existing behavior / contracts: `<none or versioned change with owners>`

## Validation and handoff
- Acceptance checks and results: `<criterion, method, result, evidence>`
- Validation status and limitations: `not_assessed` unless actually tested
- Downstream implementation / approval owner: `<role>`
- Handoff status and next action: `<requested | accepted | rejected | blocked | completed>`
