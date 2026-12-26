# Reference Loading Policy — v2.1.0

Load before auditing:

| Reference | Required use | Failure behavior |
|---|---|---|
| `profiles/profile-policy.json` | Canonical profile and mandatory-criteria policy | Stop positive verdict; record package-integrity failure |
| `references/criteria-catalog.json` | Canonical criterion definitions | Stop report generation if unreadable or malformed |
| `references/criteria-catalog.md` | Human-readable parity check | Record drift; canonical JSON remains the machine source |
| `references/gate-criteria-map.json` | Link PG gates to audit criteria | Stop baseline readiness if missing or invalid |
| `references/evidence-and-verdict-model.md` | Evidence and verdict semantics | Do not issue a readiness claim |
| `references/audit-procedure.md` | Mandatory procedure | Record deviation; no silent omission |
| `references/plan-v3.2.0-compatibility.md` | Upstream version compatibility | Mark compatibility NOT_ASSESSED/BLOCKED |
| `profiles/profile-registry.yaml` | Human-readable registry | Compare against JSON policy |
| `security/threat-and-permission-model.md` | Allowed operations and trust boundaries | Stop unsafe operation |
| `references/ambiguity-taxonomy.md` | Semantic ambiguity review | Record unavailable reference |
| `contracts/plan-audit-report.schema.json` | Report contract | Do not publish invalid JSON report |

The machine-readable catalog, profile policy, gate map and JSON Schema are normative within this skill package. Human-readable counterparts must remain consistent. Any policy or contract drift requires package tests and release evidence.
