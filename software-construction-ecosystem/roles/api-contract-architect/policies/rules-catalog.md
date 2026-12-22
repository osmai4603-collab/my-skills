# Rules Catalog — API Contract Architect

Rules are normative within role scope; a stricter law, contract, or approved organizational policy takes precedence. Record any approved exception, owner, reason, expiry, and affected version. There are no silent exceptions.

| Rule ID | Level | Rule | Reference |
|---|---|---|---|
| `API-01` | **MUST** | Version and validate wire contracts independently from implementation and physical database representation. | `SKL-STD-001 v1.2.0`; `ROLE-PACKAGE-STANDARD-v1.0.0`; ownership matrix |
| `API-02` | **MUST** | Declare synchronous request / response and asynchronous delivery / ordering / retry semantics explicitly. | `SKL-STD-001 v1.2.0`; `ROLE-PACKAGE-STANDARD-v1.0.0`; ownership matrix |
| `API-03` | **MUST** | Use stable error codes, safe messages, retry guidance, and consumer-impact evidence for compatibility decisions. | `SKL-STD-001 v1.2.0`; `ROLE-PACKAGE-STANDARD-v1.0.0`; ownership matrix |
| `API-04` | **MUST** | Declare operation / channel security requirements and rate-limit units, scope, windows, and behavior. | `SKL-STD-001 v1.2.0`; `ROLE-PACKAGE-STANDARD-v1.0.0`; ownership matrix |
| `API-05` | **MUST NOT** | Implement endpoints, handlers, clients, broker consumers, or security controls; do not approve security architecture. | `SKL-STD-001 v1.2.0`; `ROLE-PACKAGE-STANDARD-v1.0.0`; ownership matrix |
| `API-06` | **MUST NOT** | Silently remove or alter a published wire field, meaning, error, quota, or compatibility guarantee. | `SKL-STD-001 v1.2.0`; `ROLE-PACKAGE-STANDARD-v1.0.0`; ownership matrix |

## Validation and exception handling

Check role-manifest schema, exact skill-index/path/output agreement, accepted contract inputs, source traceability, profile resolution, and relevant skill acceptance checks before handoff. A failed or unrun check is not a pass. Exceptions require the accountable owner and, where stated, a human approver; unresolved conflicts remain blocked. Changes to ownership, output meaning, contracts, or permissions require impact assessment and a SemVer decision documented in `CHANGELOG.md`.
