# Authority Matrix

| Authority | Owner | Assigned Role | Allowed Scope | Prohibited Claim |
| --- | --- | --- | --- | --- |
| Project governance | `OSM MOHA` | `GOVERNANCE_OWNER` | Charter, exception scope, role declarations | Institutional or external authority |
| Domain review | `PENDING_ASSIGNMENT` | `DOMAIN_REVIEWER` | G1, G2, domain evidence | No real reviewer assigned |
| QA review | `PENDING_ASSIGNMENT` | `QA_REVIEWER` | QA review, G4 | No real reviewer assigned |
| Security/privacy review | `PENDING_ASSIGNMENT` | `SECURITY_PRIVACY_REVIEWER` | Applicable security/privacy review | No real reviewer assigned |
| Operations ownership | `OSM MOHA` | `OPERATIONS_OWNER` | G5 evidence for operations actually performed | Claiming unperformed operations |
| Release approval | `OSM MOHA` | `RELEASE_APPROVER` | G6 decision and release conditions | Independent review or complete compliance |
| Runtime activation | `OSM MOHA` | `RELEASE_APPROVER` | Conditional activation only after G6 | Activation by this declaration alone |

## SoD Personal-Project Controls

| Control | State |
| --- | --- |
| Builder and Release Approver are the same person | `DISCLOSED_CONFLICT` |
| Builder and Operations Owner may be the same person | `DISCLOSED_CONFLICT` |
| Builder and Governance Owner are the same person | `DISCLOSED_CONFLICT` |
| Real and independent Domain, QA, and Security assignees | `PENDING_ASSIGNMENT` |
| Personal release approval can replace independent review | `PROHIBITED` |
| Automated PASS can replace independent review | `PROHIBITED` |

## Escalation

When independent review becomes available, update this matrix with reviewer identity, evidence of independence, effective dates, and supersession history.
