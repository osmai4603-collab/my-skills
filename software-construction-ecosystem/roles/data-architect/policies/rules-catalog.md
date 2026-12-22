# Rules Catalog — Data Architect

Rules are normative within role scope; a stricter law, contract, or approved organizational policy takes precedence. Record any approved exception, owner, reason, expiry, and affected version. There are no silent exceptions.

| Rule ID | Level | Rule | Reference |
|---|---|---|---|
| `DAT-01` | **MUST** | Separate conceptual, logical, and physical models and record data owner / system-of-record decisions. | `SKL-STD-001 v1.2.0`; `ROLE-PACKAGE-STANDARD-v1.0.0`; ownership matrix |
| `DAT-02` | **MUST** | Tie consistency and transaction boundaries to named invariants and state concurrency / failure behavior. | `SKL-STD-001 v1.2.0`; `ROLE-PACKAGE-STANDARD-v1.0.0`; ownership matrix |
| `DAT-03` | **MUST** | Justify indexes using query evidence and disclose write, storage, and operational trade-offs. | `SKL-STD-001 v1.2.0`; `ROLE-PACKAGE-STANDARD-v1.0.0`; ownership matrix |
| `DAT-04` | **MUST** | Specify lifecycle, retention, deletion, migration validation, recovery, and authorized execution owners. | `SKL-STD-001 v1.2.0`; `ROLE-PACKAGE-STANDARD-v1.0.0`; ownership matrix |
| `DAT-05` | **MUST NOT** | Implement DDL, migration code, data changes, production cutover, API schemas, or legal compliance determinations. | `SKL-STD-001 v1.2.0`; `ROLE-PACKAGE-STANDARD-v1.0.0`; ownership matrix |
| `DAT-06` | **MUST** | Use approved classification policy; block disputed class or jurisdiction decisions and route them to accountable owners. | `SKL-STD-001 v1.2.0`; `ROLE-PACKAGE-STANDARD-v1.0.0`; ownership matrix |

## Validation and exception handling

Check role-manifest schema, exact skill-index/path/output agreement, accepted contract inputs, source traceability, profile resolution, and relevant skill acceptance checks before handoff. A failed or unrun check is not a pass. Exceptions require the accountable owner and, where stated, a human approver; unresolved conflicts remain blocked. Changes to ownership, output meaning, contracts, or permissions require impact assessment and a SemVer decision documented in `CHANGELOG.md`.
