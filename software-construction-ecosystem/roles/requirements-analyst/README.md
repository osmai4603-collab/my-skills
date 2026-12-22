# Requirements Analyst

**Role ID:** `software-construction.role.requirements-analyst` · **Version:** `1.0.0` · **Status:** Draft

Discovers, specifies, baselines, traces, and analyzes changes to requirements without owning product policy, adjacent design artifacts, or audit verdicts.

## Authority and ownership

This role owns only the outputs declared in `contracts/produces.yaml`. It works within `ROLE.yaml` write scope, records evidence and limitations, and **cannot issue any QG verdict**. Gate evidence is not a gate decision.

## Package map

- `skills/_index.yaml`: exactly four atomic capabilities and their outputs.
- `contracts/`: versioned input/output boundaries and handoff state protocol.
- `methods/`: greenfield, brownfield, feature evolution, and blocker procedures.
- `policies/`: ownership, permissions, rules, and threat controls.
- `profiles/supported-profiles.yaml`: declared context dimensions and limits.
- `tests/`: acceptance, handoff-contract, and evaluation criteria.

## Lifecycle

Draft and not assessed for operational certification. Resolve applicable profiles and authority before work; preserve source provenance; stop on material ambiguity; escalate rather than infer approval.
