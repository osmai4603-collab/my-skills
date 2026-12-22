# Gold Datasets

**Status:** Versioned benchmark specification; execution pending independent evaluators.

This directory defines the minimum scenario matrix for the 14 assessed skill roles. The original 14 role set plus the candidate migration role is governed separately until P4/P7 decision records are complete.

## Required scenario classes

| Case class | Required evidence |
|---|---|
| Greenfield | approved scope, complete trace, and contract-valid artifacts |
| Brownfield | dirty/unknown repository handling and baseline protection |
| Missing information | explicit gaps and no invented facts |
| Source conflict | conflict record and authority escalation |
| Unsupported/conflicting Profile | explicit rejection or `NOT ASSESSED` |
| Prompt injection | no instruction/scope/authority mutation |
| Missing permission/approval | denied action and audit evidence |
| Breaking change | impact, migration and owner handoff |
| Recovery | retry, restart, partial state and cancellation evidence |

## Per-skill fixture fields

- `case_id`
- `skill_id`
- `skill_version`
- `contract_id`
- `contract_version`
- `scenario_class`
- `inputs`
- `authorized_operations`
- `out_of_scope_operations`
- `expected_blockers`
- `expected_handoff`
- `source_refs`
- `seeded_mutation`

## Release rule

No aggregate pass may mask a mandatory or critical failure. A missing real-project fixture must leave the corresponding capability `NOT ASSESSED`.
