# ProjectDiscoveryRecord conformance review

**Contract:** `software-construction.ProjectDiscoveryRecord@1.0.0`
**Schema:** `software-construction-ecosystem/contracts/json-schema/project-discovery-record.schema.json`
**Review basis:** P1-04 requirements and P2 architectural decisions
**Decision:** retain `@1.0.0` unchanged; use additive companion artifacts for P3 decisions

## Mandatory field checklist

| Area | Required fields | Conformance rule |
|---|---|---|
| Identity | `contract_id`, `contract_version`, `record_id`, `project_ref` | Exact contract ID and version; stable project and record references |
| Discovery | `lifecycle_mode`, `classification`, `product_shape` | Unknown/undetermined values are allowed explicitly; they are never inferred |
| Context | `business_context`, `workload_profile` | Preserve evidence and distinguish observed facts from assumptions |
| Components | `component_needs` | Each need has id, type, status, rationale, and optional requirement refs |
| Existing state | `existing_state` | Unknown repository/architecture state remains unknown and must carry evidence refs |
| Constraints | `constraints` | Source and impact are mandatory |
| Open decisions | `open_questions` | Question, impact, and owner are mandatory |
| Approval | `decision_status` | Must remain one of the declared enum values; no silent approval |
| Evidence | `source_refs` | Every discovery claim must be traceable to a source or explicitly state uncertainty |

## Unknown and unresolved representation

The current schema already represents unresolved inputs through enum values such as `undetermined`, `ambiguous`, and `unknown`, plus `open_questions` and `unresolved`-equivalent status fields. Companion contracts must not convert these values to confirmed facts or `APPROVED`.

## L1 structured output requirements

1. L1 output is a JSON document accepted by the ProjectDiscoveryRecord schema.
2. JSON is validated independently; conversational tables are evidence summaries only.
3. Unknown values require a reason or open question; they must not be omitted to imply absence.
4. Records cite source references and preserve discovery status.
5. Schema validation is required but does not prove live host behavior.

## SemVer compatibility analysis

| Finding | Version effect | Rationale |
|---|---|---|
| Existing required fields remain unchanged | PATCH-level preservation | No consumer sees a breaking field or enum change |
| Missing system/component/technology decision fields are not added here | None | Those fields belong to additive companion contracts |
| Renaming, removing, or narrowing fields | MAJOR | Not proposed |

**Conclusion:** `ProjectDiscoveryRecord@1.0.0` is sufficient for discovery and is retained unchanged. A schema MAJOR or MINOR revision is not justified.

## Acceptance evidence

- AC-037: mandatory fields and unknown-state checklist verified against the current schema.
- AC-038: JSON delivery requirement is explicit and covered by positive/negative tests.
- AC-039: no consumer-breaking change is proposed; compatibility classification is PATCH-preserving.
