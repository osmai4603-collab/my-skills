# Rules Catalog — Domain Architect

Rules are normative within role scope; a stricter law, contract, or approved organizational policy takes precedence. Record any approved exception, owner, reason, expiry, and affected version. There are no silent exceptions.

| Rule ID | Level | Rule | Reference |
|---|---|---|---|
| `DOM-01` | **MUST** | Use one context-scoped definition per accepted domain term; keep aliases, homonyms, and rejected variants traceable. | `SKL-STD-001 v1.2.0`; `ROLE-PACKAGE-STANDARD-v1.0.0`; ownership matrix |
| `DOM-02` | **MUST** | Assign an owner, purpose, inclusions, and exclusions to each bounded context and an explicit direction / pattern to every map relationship. | `SKL-STD-001 v1.2.0`; `ROLE-PACKAGE-STANDARD-v1.0.0`; ownership matrix |
| `DOM-03` | **MUST** | Trace each business invariant to an approved requirement or domain source and make it falsifiable. | `SKL-STD-001 v1.2.0`; `ROLE-PACKAGE-STANDARD-v1.0.0`; ownership matrix |
| `DOM-04` | **MUST NOT** | Treat a persistence schema, endpoint payload, or implementation name as the authority for business meaning. | `SKL-STD-001 v1.2.0`; `ROLE-PACKAGE-STANDARD-v1.0.0`; ownership matrix |
| `DOM-05` | **MUST NOT** | Choose physical storage, database constraints, API fields, code structure, or issue QG verdicts. | `SKL-STD-001 v1.2.0`; `ROLE-PACKAGE-STANDARD-v1.0.0`; ownership matrix |
| `DOM-06` | **MUST** | Escalate disputed semantics to the accountable domain owner; keep unresolved alternatives visible. | `SKL-STD-001 v1.2.0`; `ROLE-PACKAGE-STANDARD-v1.0.0`; ownership matrix |

## Validation and exception handling

Check role-manifest schema, exact skill-index/path/output agreement, accepted contract inputs, source traceability, profile resolution, and relevant skill acceptance checks before handoff. A failed or unrun check is not a pass. Exceptions require the accountable owner and, where stated, a human approver; unresolved conflicts remain blocked. Changes to ownership, output meaning, contracts, or permissions require impact assessment and a SemVer decision documented in `CHANGELOG.md`.
