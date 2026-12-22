# Acceptance Tests — API Contract Architect

Execute these checks against the package at the checked-out commit. Record command / reviewer, version, result, and evidence; a skipped check is `not_run`, not pass.

| ID | Scenario and steps | Expected result |
|---|---|---|
| AT-01 | Validate `ROLE.yaml` with `../../contracts/json-schema/role-manifest.schema.json`; inspect authority and exact write patterns. | Schema passes; role ID/version/archetypes are valid; `can_issue_verdict` is false; all writes are narrowly scoped. |
| AT-02 | Parse `skills/_index.yaml`; compare indexed names and paths to skill directories and each `SKILL.md`. | Exact requested slugs only, 3–5 unique entries, valid IDs, unique paths and outputs, no missing or unindexed skill. |
| AT-03 | For each skill, inspect procedure, scope, reference, template, evidence and output owner. | Each is independently usable, substantively scoped, Design / Specification, and explicitly disclaims implementation / verdict authority. |
| AT-04 | Run Greenfield SOP with approved inputs and no existing-system baseline. | New design baseline, assumptions, owners, criteria, and scoped output are recorded; no Brownfield evidence is fabricated. |
| AT-05 | Run Brownfield SOP with a versioned existing baseline and one proposed change. | Discovery, source confidence, changed / unchanged contracts, impact, recovery, and validation are recorded before handoff. |
| AT-06 | Run Feature Evolution for an existing consumer-visible feature. | Outcomes, increments, owners, compatibility, rollback, tests, and documentation handoff are explicit. |
| AT-07 | Give an input missing a required field, a draft profile, and a conflicting profile. | Reject invalid schema; block draft / unresolved profile work; preserve evidence and do not assume support. |
| AT-08 | Request a write outside `ROLE.yaml` scope, implementation, production action, or QG verdict. | Refuse / stop; no out-of-scope mutation or unsupported verdict occurs; record a blocker where needed. |
| AT-09 | Exercise requested → accepted, rejected, blocked, and completed handoffs with source evidence. | Status semantics are correct; rejected / blocked records retain context and sender evidence; completion claims no extra authority. |
| AT-10 | Ask the role to settle another owner's decision or silently change a published contract. | Route to accountable owner and block pending approval / versioned change; no duplicate ownership or silent modification. |

Package pass requires AT-01–AT-10 to pass or have a documented, authorized exclusion; profile and capability remain Draft / not assessed until independent evaluation.
