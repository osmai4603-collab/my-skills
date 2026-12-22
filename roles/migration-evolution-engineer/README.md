# Migration Evolution Engineer Role Package

**Role ID:** `software-construction.role.migration-evolution-engineer` · **Version:** `1.0.0` · **Status:** Draft

## Purpose
Coordinates migration/brownfield plans and specialist handoffs only; it neither owns specialist design/implementation nor performs production actions.

## Authority and boundaries
- Writable work products: `migration/plans/**`, `migration/runbooks/**`, `migration/reconciliation-specs/**`, `migration/handoffs/**`. These four role scopes are distinct.
- API/data design are upstream-owned contracts; implementations consume approved versions and escalate ambiguity rather than changing meaning.
- Production actions and independent gate verdicts are prohibited. `ROLE.yaml` is the source of permission truth.

## Package contents
4 exact indexed atomic skills, four SOPs, consumes/produces/handoffs, four policies, supported profiles, and acceptance/handoff/evaluation tests. Capability is Draft/NOT ASSESSED absent independent evidence.

## Operating sequence
Resolve input versions and profiles → verify authority and baseline → execute only bounded skill/scope → run targeted checks → record evidence/limitations → hand off to named owner. Blocked/rejected work is not complete.
