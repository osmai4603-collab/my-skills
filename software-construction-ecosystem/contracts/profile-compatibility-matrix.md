# Context Profile Compatibility and Resolution Policy

**Status:** Normative registry policy for this ecosystem; operational Profile support remains `NOT ASSESSED` until each Profile is independently evaluated.

## 1. Canonical dimensions

The registry uses exactly these dimension identifiers:

| Canonical dimension | Purpose |
|---|---|
| `product_workload` | Product type, workload and user-facing/business capability context |
| `lifecycle` | Greenfield, brownfield, discovery, modernization, cutover and migration context |
| `architecture_style` | Architectural organization and interaction style |
| `technology` | Runtime, framework, protocol, database and tooling constraints |
| `assurance_regulation` | Security, privacy, accessibility and regulatory assurance constraints |
| `scale_constraints` | Workload, availability, performance, growth and resource limits |
| `environment` | Local, CI, staging, production-read-only and isolated environments |

Legacy labels such as `product-workload`, `architecture`, `assurance`, `scale` and `scale-constraint` are normalized when importing records. They are not valid values in a new Profile contract.

## 2. Pairwise composition rules

1. A selected Profile MUST exist exactly once in the registry for the requested `profile_id` and version. Unknown or ambiguous identity returns `profile-not-determined`.
2. A Profile is operationally selectable only when `status=active` and `validation_status=supported`, with independent evidence references. Draft, not-assessed, conditional and unsupported Profiles return `profile-not-determined`.
3. If either selected Profile declares the other in `incompatible_with`, resolution returns `conflict-blocked`. The central registry stores this relation symmetrically.
4. Profiles from different dimensions compose by intersection: all mandatory constraints apply; a less restrictive Profile cannot weaken a more restrictive one.
5. More than one Profile in the same dimension is allowed only when explicit pairwise compatibility is recorded. Otherwise, the resolver MUST return `profile-not-determined`; it MUST NOT infer precedence from array order.
6. A Profile cannot override system policy, approved project decisions, permissions, source evidence or user-authorized scope. Unresolved precedence conflicts block affected work.
7. Duplicate selection of the same Profile identity in one resolution record is invalid and returns `conflict-blocked`.

## 3. Resolution outcomes

| Outcome | Meaning | Execution effect |
|---|---|---|
| `resolved` | All selected Profiles exist, are active and supported, with no explicit incompatibility | Proceed under the intersection of constraints |
| `profile-not-determined` | Profile missing, ambiguous, draft, unassessed, conditional, unsupported, or compatibility cannot be established | Do not dispatch work whose correctness depends on the unresolved Profile |
| `conflict-blocked` | Explicit incompatibility or duplicate selection exists | Block the affected resolution; require a revised selection or an authorized decision |

## 4. Current registry state

`contracts/context-profile-registry.json` is the machine-readable source of truth. Shared Profile records are deduplicated by `(profile_id, profile_version)`; all consuming skill IDs and source paths remain recorded. The current registry is `draft / NOT_ASSESSED`; therefore no Profile is claimed as operationally supported.

The deterministic resolver in `validation/profile_resolution.py` is a reference implementation for the rules above. It is not a production authorization service and does not replace skill-level or human approval decisions.
