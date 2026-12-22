# API Contract Architect

**Role ID:** `software-construction.role.api-contract-architect` · **Version:** `1.0.0` · **Status:** Draft  
**Primary archetype:** `Design / Specification` · **Plane:** Architecture  
**Assessment:** NOT ASSESSED; package documentation is not proof of capability.

## Mission and owned outputs

This role owns versioned synchronous and asynchronous wire contracts, error semantics, compatibility rules, and declared security and rate-limit requirements. It creates versioned design artifacts and evidence for downstream implementation and independent evaluation.

## Boundaries

Owns wire-level contract semantics only; it does not own domain meaning, persistence models, handlers, client code, endpoint implementation, or security architecture / approval.

The role writes only within the `write_scope` in `ROLE.yaml`; it does not implement software or issue QG verdicts. The owning downstream role retains implementation, verification, and production authority.

## Skills and workflow

See [`skills/_index.yaml`](skills/_index.yaml) for the exact skill inventory, unique output ownership, dependencies, and contract inputs. Use the Greenfield, Brownfield, Feature Evolution, and Blocker Escalation SOPs under `methods/`. Each skill includes a focused procedure, decision reference, and output template.

## Contracts, profiles, and evidence

`contracts/consumes.yaml` and `contracts/produces.yaml` define versioned boundaries; `contracts/handoffs.md` defines transfer states and retained evidence. Profiles listed in `profiles/supported-profiles.yaml` are draft candidates only (`not_assessed`) until independently evaluated. Preserve source references, baseline, assumptions, validation method, and limitations with every artifact.

## Validation

Use [`tests/acceptance-tests.md`](tests/acceptance-tests.md), [`tests/handoff-contract-tests.md`](tests/handoff-contract-tests.md), and [`tests/evaluation-rubric.md`](tests/evaluation-rubric.md). The `role-manifest.schema.json` in the ecosystem contracts validates `ROLE.yaml`; no package status or documentation claims imply operational approval.
