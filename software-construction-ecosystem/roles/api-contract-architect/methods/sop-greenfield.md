# Greenfield SOP — API Contract Architect

## Purpose and inputs
Use for a new approved system or bounded design scope; do not require a Brownfield baseline that does not exist. Inputs: approved brief / requirements, decision authority, applicable profile references, constraints, write authorization, acceptance criteria, and relevant upstream artifacts.

## Procedure
1. Confirm approval, system boundary, output owners, applicable profiles, and this role's `write_scope`.
2. Record assumptions and source evidence; establish a baseline of intended views, decisions, or design artifacts and owners before drafting.
3. Decompose design work into ordered decisions; identify dependencies on domain, data, API, security, and delivery owners as applicable.
4. Create only the artifacts within this role's exclusive ownership; state unresolved questions instead of filling gaps with invented facts.
5. Validate internal consistency, contract versions, traceability, and acceptance evidence; mark untested behavior as not assessed.

## Quality, recovery, and handoff
Acceptance requires a bounded, reviewable design; each output has a stable ID/version, single owner, provenance, profile resolution, limitations, and downstream implementation owner. If a decision fails review, preserve the draft and rationale, revise within scope, or return it as blocked. Transfer via `contracts/handoffs.md`; never imply implementation or a gate verdict.
