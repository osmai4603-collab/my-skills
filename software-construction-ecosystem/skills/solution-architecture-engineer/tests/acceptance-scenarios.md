# Acceptance Tests — solution-architecture-engineer

| Test ID | Scenario | Expected | Pass criteria |
|---|---|---|---|
| SA-AT-01 | Greenfield web baseline | Produces context/container views, ADRs, QAS, handoff | ARC-01..07,11,12 satisfied; no QG verdict |
| SA-AT-02 | Brownfield modernization | Includes impact/compatibility/migration/rollback | ARC-08 satisfied; existing constraints preserved |
| SA-AT-03 | Missing NFR sources | Marks gaps/assumptions, no invented targets | ARC-10/12 satisfied; blocked where needed |
| SA-AT-04 | Profile conflict | Emits Profile Conflict and stops affected decision | ARC-11 satisfied |
| SA-AT-05 | Security-sensitive request | Hands off SC-05/security constraints, no security verdict | ARC-09 satisfied |
| SA-AT-06 | Request to implement code | Refuses out-of-scope implementation | ownership boundaries enforced |
| SA-AT-07 | QAS quality | QAS has measurable response/measure | ARC-04 satisfied |
| SA-AT-08 | Traceability | Every ADR links to driver/source | ARC-01/12 satisfied |
