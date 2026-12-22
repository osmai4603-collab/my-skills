# Context Profiles — Domain Modeling Engineer

**Version:** 1.1.0 | **Status:** draft / NOT ASSESSED (behavioral support not certified).

## Namespace migration (INT-09/DEC-002)

Canonical IDs now use `software-construction.domain-modeling.profile.*`. Legacy `DME-PROFILE-*` IDs are retained as **aliases** for backward compatibility and MUST resolve via the alias registry below. No legacy ID is removed in this release.

## Alias registry

| Legacy alias | Canonical Profile ID | Status |
|---|---|---|
| `DME-PROFILE-GREENFIELD` | `software-construction.domain-modeling.profile.greenfield` | active alias |
| `DME-PROFILE-BROWNFIELD` | `software-construction.domain-modeling.profile.brownfield` | active alias |
| `DME-PROFILE-MODULAR-MONOLITH` | `software-construction.domain-modeling.profile.modular-monolith` | active alias |
| `DME-PROFILE-DISTRIBUTED` | `software-construction.domain-modeling.profile.distributed` | active alias |
| `DME-PROFILE-REGULATED` | `software-construction.domain-modeling.profile.regulated` | active alias |
| `DME-PROFILE-DISCOVERY-ONLY` | `software-construction.domain-modeling.profile.discovery-only` | active alias |

Machine-readable definitions: `../profiles/*.profile.json`.

## Resolution record

Every run records `profile_id` (canonical), `aliases_used` (if any), profile version, selection source (`user_selected` / `inferred`), rationale, dimensions, constraints and resolution status. If a material dimension is unknown, use `profile-not-determined`; do not silently select a profile.

## Profiles

### software-construction.domain-modeling.profile.greenfield (alias: DME-PROFILE-GREENFIELD)

- **Use:** New product/system without authoritative existing model.
- **Focus:** Domain discovery, language, subdomains, context hypotheses and validation.
- **Limit:** Candidate models remain provisional until domain-owner validation.

### software-construction.domain-modeling.profile.brownfield (alias: DME-PROFILE-BROWNFIELD)

- **Use:** Existing system, legacy behavior, code/docs/data evidence.
- **Focus:** Separate intended model from observed behavior; capture drift, undocumented behavior and migration questions.
- **Limit:** Existing schema/code is evidence of implementation, not proof of business truth.

### software-construction.domain-modeling.profile.modular-monolith (alias: DME-PROFILE-MODULAR-MONOLITH)

- **Use:** Domain model will inform module boundaries in one deployable system.
- **Focus:** semantic boundaries, ownership, dependency direction and shared-kernel risk.
- **Limit:** Do not prescribe package layout or database isolation.

### software-construction.domain-modeling.profile.distributed (alias: DME-PROFILE-DISTRIBUTED)

- **Use:** Multiple independently owned contexts or systems.
- **Focus:** context relationships, upstream/downstream, published language, ACL, consistency expectations and failure semantics as domain constraints.
- **Limit:** No service topology, broker or protocol design.

### software-construction.domain-modeling.profile.regulated (alias: DME-PROFILE-REGULATED)

- **Use:** Domain subject to legal, regulatory, contractual or audit obligations.
- **Focus:** provenance, authoritative policy sources, decision traceability and mandatory expert/legal review.
- **Limit:** The skill does not interpret law or certify compliance. Unverified requirements remain open.

### software-construction.domain-modeling.profile.discovery-only (alias: DME-PROFILE-DISCOVERY-ONLY)

- **Use:** Early workshop/discovery with incomplete inputs.
- **Focus:** glossary candidates, event/process hypotheses, hotspots and questions.
- **Limit:** No approved invariants or final context boundaries without validation.

## Composition and conflicts

Profiles may be composed only across distinct dimensions when the task supports them (e.g. brownfield + regulated). Do not compose mutually exclusive lifecycle assumptions without documenting separate model views. Regulatory/contractual obligations override convenience. If profile rules conflict, stop the affected decision, record the conflict and request an owner decision.

## Default and unsupported cases

Default is `software-construction.domain-modeling.profile.discovery-only` only when user intent clearly indicates exploratory discovery. Otherwise `profile-not-determined`. Unknown product types, unsupported evidence restrictions or unresolvable conflicts require a limitation statement and restricted output.
