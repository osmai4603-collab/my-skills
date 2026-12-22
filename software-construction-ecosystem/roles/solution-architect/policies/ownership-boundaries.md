# Ownership Boundaries — Solution Architect

## Exclusive ownership

This role exclusively owns system architecture views, architecture decisions, quality-attribute scenarios, coupling constraints, brownfield assessments, technology recommendations, and governance records. The skill index assigns each unique design output to one primary skill. The role may review or consume adjacent designs only through explicit evidence and handoff; review does not transfer ownership.

## Shared context and boundaries

Owns system-level structure and cross-cutting architecture decisions; domain meaning, physical data design, wire contracts, security authority, and executable implementation remain with their respective owners.

| Concern | Owner | This role's boundary |
|---|---|---|
| Requirement meaning and baseline | Requirements Analyst | Consume approved, versioned requirements; return ambiguity to owner. |
| Domain semantics and invariants | Domain Architect | Domain Architect is semantic authority; do not reinterpret business terms. |
| System-level architecture / ADRs / QAS | Solution Architect | Keep system boundary decisions with Solution Architect. |
| Persistence design and migration execution | Data Architect / Backend Engineer / authorized operator | Data Architect designs; Backend implements; production execution is separately authorized. |
| Wire schemas and API behavior | API Contract Architect | API owns wire semantics; endpoint / client implementation belongs downstream. |
| Security architecture and independent gate | Security Engineering / QG-6 | Declare relevant constraints only; do not issue security verdict or approve controls. |
| Independent architecture gate | QG-2 | Produce traceable design evidence; never emit the gate's verdict. |

## Handoff rules

Name the source owner, consumer, output ID/version, scope, profile resolution, evidence, limitations, and decision required. Conflicting ownership, an unapproved change, or missing evidence is `blocked`, not silently resolved. No second role may edit or publish the same authoritative output without explicit co-ownership and change governance.
