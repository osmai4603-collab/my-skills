# Separation of Duties Matrix

| Activity | Developer | Governance Owner | Independent Domain | Independent QA | Independent Security | Operations Owner | Release Approver |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Implement skill or runtime | `OSM MOHA` | No | No | No | No | No | No |
| Record governance | `OSM MOHA` may provide inputs | `OSM MOHA` | No | No | No | No | No |
| Domain review | No | No | Required | No | No | No | No |
| QA review | No | No | No | Required | No | No | No |
| Security/privacy review | No | No | No | No | Required | No | No |
| G5 operations evidence | May support | No | No | No | No | `OSM MOHA` | No |
| G6 release approval | No separate duty | No | Evidence only | Evidence only | Evidence only | Evidence only | `OSM MOHA`, disclosed conflict |

## Mandatory Controls

- The Developer must not perform independent Domain, QA, or Security review.
- Domain, QA, and Security reviewers must be distinct real people.
- The Release Approver cannot approve G6 on the absence of independent reviewer reports.
- Operations evidence must be linked to actual commands and outputs.
- Personal role combinations do not create independent evidence.
