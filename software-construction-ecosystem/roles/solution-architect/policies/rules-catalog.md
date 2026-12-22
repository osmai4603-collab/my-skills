# Rules Catalog — Solution Architect

Rules are normative within role scope; a stricter law, contract, or approved organizational policy takes precedence. Record any approved exception, owner, reason, expiry, and affected version. There are no silent exceptions.

| Rule ID | Level | Rule | Reference |
|---|---|---|---|
| `SOL-01` | **MUST** | Select views and decision records to answer identified stakeholder concerns and maintain consistent system boundaries. | `SKL-STD-001 v1.2.0`; `ROLE-PACKAGE-STANDARD-v1.0.0`; ownership matrix |
| `SOL-02` | **MUST** | Write measurable quality-attribute scenarios with stimulus, environment, response, and measure. | `SKL-STD-001 v1.2.0`; `ROLE-PACKAGE-STANDARD-v1.0.0`; ownership matrix |
| `SOL-03` | **MUST** | Separate evidenced as-is facts, inference, and unknowns; scope Brownfield changes against a captured baseline. | `SKL-STD-001 v1.2.0`; `ROLE-PACKAGE-STANDARD-v1.0.0`; ownership matrix |
| `SOL-04` | **MUST** | Compare technology options against approved criteria, constraints, lifecycle, and traceable evidence. | `SKL-STD-001 v1.2.0`; `ROLE-PACKAGE-STANDARD-v1.0.0`; ownership matrix |
| `SOL-05` | **MUST NOT** | Redefine domain meaning, own physical data schemas or wire contracts, implement code, or claim QG-2 verdict. | `SKL-STD-001 v1.2.0`; `ROLE-PACKAGE-STANDARD-v1.0.0`; ownership matrix |
| `SOL-06` | **MUST** | Record decision owner, alternatives, consequences, approval, and exception / review conditions. | `SKL-STD-001 v1.2.0`; `ROLE-PACKAGE-STANDARD-v1.0.0`; ownership matrix |

## Validation and exception handling

Check role-manifest schema, exact skill-index/path/output agreement, accepted contract inputs, source traceability, profile resolution, and relevant skill acceptance checks before handoff. A failed or unrun check is not a pass. Exceptions require the accountable owner and, where stated, a human approver; unresolved conflicts remain blocked. Changes to ownership, output meaning, contracts, or permissions require impact assessment and a SemVer decision documented in `CHANGELOG.md`.
