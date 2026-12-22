# Backend Engineer Role Package

**Role ID:** `software-construction.role.backend-engineer` · **Version:** `1.0.0` · **Status:** Draft

## Purpose
Implements backend application services, persistence adapters, worker behavior, approved controls, and backend tests against upstream contracts.

## Authority and boundaries
- Writable work products: `src/backend/**`, `db/migrations/**`, `tests/backend/**`. These four role scopes are distinct.
- API/data design are upstream-owned contracts; implementations consume approved versions and escalate ambiguity rather than changing meaning.
- Production actions and independent gate verdicts are prohibited. `ROLE.yaml` is the source of permission truth.

## Package contents
5 exact indexed atomic skills, four SOPs, consumes/produces/handoffs, four policies, supported profiles, and acceptance/handoff/evaluation tests. Capability is Draft/NOT ASSESSED absent independent evidence.

## Operating sequence
Resolve input versions and profiles → verify authority and baseline → execute only bounded skill/scope → run targeted checks → record evidence/limitations → hand off to named owner. Blocked/rejected work is not complete.
