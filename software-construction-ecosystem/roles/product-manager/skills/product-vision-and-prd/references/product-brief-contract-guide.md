# ProductBrief Contract Guide

The shared source of truth is `software-construction-ecosystem/contracts/json-schema/product-brief.schema.json` at v1.0.0. This guide explains product use; it does not replace the schema or create a second contract.

| Contract field | Product meaning and control |
|---|---|
| `contract_id`, `contract_version`, `producer_role` | Fixed values: `software-construction.ProductBrief`, `1.0.0`, `product-manager`. |
| `brief_id`, `project_id` | Stable unique brief ID and ProjectContext project ID; do not derive a new project identity. |
| `status` | `draft`, `in_review`, `approved`, `superseded`, or `retired`; only use `approved` with owner approval evidence. |
| `vision` | One meaningful statement, at least one target user, and at least one desired outcome. |
| `value_hypotheses` | Unique hypothesis ID, statement, assumption, target metric, and validation method. Avoid claims that evidence does not support. |
| `small_batches` | Each batch has a goal, linked hypotheses, explicit in/out scope, success criteria, priority, and status. |
| `handoff` | Recipient is `requirements-analyst`; names ProductBrief@1.0.0 and downstream Requirement@2.0.0; `ready` means ready for elaboration, not approval of requirements. |
| `source_refs`, timestamps | Preserve traceable provenance and valid RFC 3339 date-time values. |

Validate using the published schema and date-time format checker. The shared example demonstrates a valid artifact but is not project evidence and confers no authority.

## Change discipline

Never add undeclared fields or locally modify the shared schema. If new product information does not fit, retain it as a separate authorized source reference or request a governed contract revision. A consumer must not interpret ProductBrief as `Requirement@1.0.0` or as Requirement@2.0.0 records.
