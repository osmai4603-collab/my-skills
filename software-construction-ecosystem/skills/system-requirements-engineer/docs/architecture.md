# System Requirements Engineer — Architecture & Design Brief

**Version:** `1.0.0` · **Status:** Draft

## Need and independence

The skill owns the system requirements knowledge product: Requirement records, Requirements Baseline, acceptance criteria, decision/assumption/open-question logs and traceability. This is distinct from domain modeling, architecture, UX, API/data design, security-control design and testing. Its independent value is the cross-domain translation of stakeholder intent into verifiable system obligations and controlled baseline evolution.

## النمط الأساسي (Archetype)

`Design / Specification`. No secondary archetype is declared. Machine-readable JSON is a representation of a specification artifact, not executable construction.

## Core flow

`Stakeholder Need / Source → Requirement Candidate → Quality Analysis → Acceptance / Verification → Authorized Decision → Requirements Baseline → Specialist Handoffs → Change / Traceability Maintenance`.

## Artifact ownership

- Primary: Requirement v2 and RequirementsBaseline v1.
- Consumes: ProjectContext, WorkPackage, policy/source records, prior baseline, specialist design artifacts.
- Handoffs: stable requirement/baseline IDs, versions, decision refs, acceptance criteria, constraints and open items.
- The skill does not own QG verdicts, implementation artifacts or specialist design decisions.

## Contract decision

`Requirement@1.0.0` remains immutable for historical consumers. `Requirement@2.0.0` is a breaking contract revision because previously optional source, rule, acceptance and approval semantics are strengthened. `RequirementsBaseline@1.0.0` is a new additive artifact contract.

## Non-goals

No autonomous stakeholder contact, legal interpretation, policy approval, architecture selection, code creation, production access or external publication by default.
