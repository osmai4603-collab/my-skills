# Compatibility Profile — execution-plan-engineering v3.2.0

## Pinned upstream baseline

| Contract | Pinned version |
|---|---:|
| Planner skill | `execution-plan-engineering@3.2.0` |
| Plan Manifest Schema | `1.1.0` |
| Inter-Skill Handoff Contract | `2.1.0` |
| Risk Assessment Matrix | `1.0.0` |

## Expected planner responsibilities

The planner owns source capture, requirement decomposition and traceability, task breakdown, dependency DAG, parallelism assessment, acceptance criteria, risk assessment and planning gates PG0–PG8. The auditor assesses these outputs independently.

## Planning gate mapping

| Gate | Meaning | Auditor criterion map |
|---|---|---|
| PG0 | Source Sufficiency | EPA-001–008 |
| PG1 | Requirement Integrity | EPA-018–030 |
| PG2 | Current-State & Gap | EPA-009–017, EPA-044–052 |
| PG3 | Work Decomposition | EPA-031–043 |
| PG4 | Dependency Integrity | EPA-033, EPA-043, EPA-053–056 |
| PG5 | Parallelism Assessment | EPA-057–060 |
| PG6 | Acceptance Traceability | EPA-025, EPA-026, EPA-061–067 |
| PG7 | Risk & Feasibility | EPA-044, EPA-048–052, EPA-068–073 |
| PG8 | Baseline Integrity | EPA-001, EPA-002, EPA-006, EPA-007, EPA-012, EPA-014, EPA-016, EPA-029, EPA-052, EPA-074, EPA-075 |

The exact machine-readable mapping is `gate-criteria-map.json`.

## Compatibility rules

- Do not silently accept a different manifest dialect or planner version as v3.2.0-compatible.
- Compatibility is assessed from the exact manifest/schema/contract artifacts and package identity; a self-declared version string is insufficient.
- Use only validators included in the verified v3.2.0 package. Do not discover and execute arbitrary scripts in the project.
- A schema pass is structural evidence, not semantic proof or implementation evidence.
- A planner gate marked PASS is a claim to be independently tested against evidence.
- Any upstream contract change requires a new compatibility review, gate-map impact analysis and regression campaign.

## Unsupported states

If exact upstream validators or contracts are unavailable, mark the relevant checks NOT_ASSESSED/BLOCKED. Do not claim full compatibility or baseline readiness.
