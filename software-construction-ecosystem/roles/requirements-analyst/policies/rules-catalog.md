# Rules Catalog — Requirements Analyst

| Rule ID | Requirement | Verification | Source |
|---|---|---|---|
| `REQUIREMENTS-ANALYST-OWN-01` | One primary owner per output; refer adjacent-owner decisions. | Compare output registry, index, and ownership policy. | ROLE-PACKAGE-STANDARD §2, §8; SCE ownership matrix. |
| `REQUIREMENTS-ANALYST-EVD-02` | Every material claim links to evidence or is labeled unknown/assumption. | Inspect provenance and unresolved-question registers. | ROLE-PACKAGE-STANDARD §2; SKL-STD-001 v1.2.0. |
| `REQUIREMENTS-ANALYST-CON-03` | Validate exact contract versions and do not silently substitute majors. | Validate at consume/produce boundary. | CONTRACTS_OVERVIEW §1–3. |
| `REQUIREMENTS-ANALYST-AUTH-04` | No QG verdict; gate evidence is not a verdict. | Check outputs and communications for verdict claims. | ADR-SCE-001; ownership matrix §3. |
| `REQUIREMENTS-ANALYST-PROF-05` | Resolve profile conflicts before affected decisions; role profile cannot increase authority. | Review resolution record and role scope. | ROLE-PACKAGE-STANDARD §9. |

Exceptions require explicit human authority, scope, rationale, duration, and evidence; otherwise stop and escalate.
