# Reference Loading & Lifecycle

## Loading

- Load only references relevant to the active domain-modeling task and declared profile.
- Record each loaded reference: id, title, version/date, authority, location, and why it was loaded.
- Load `references/ownership-boundaries.md`, `references/rules-catalog.md`, and `references/source-register.md` before analysis or handoff decisions.
- Load `references/context-profiles.md` and `profiles/*.json` before declaring profile applicability or resolving profile conflicts.
- Load `templates/` only when producing the corresponding owned artifact.

## Precedence

1. Approved requirements/baseline and authoritative constraints (legal/regulatory/contractual/business policy).
2. Approved domain decisions and existing domain/context-map baselines owned by this skill.
3. ProjectContext and validated domain evidence (workshops, SME confirmations, event logs, source artifacts).
4. External/domain best-practice sources (guidance only; never a substitute for confirmed domain facts).

## Conflict handling

- Higher-authority or more directly confirmed source wins; record the conflict and evidence.
- Unresolved material conflict affecting meaning, invariant, boundary, or lifecycle => stop the affected decision and record `BLOCKED` / `Needs Domain Review`.
- Never silently merge conflicting terms, invariants, or ownership claims.

## Lifecycle

- Inputs are immutable snapshots by reference; changes create a new ChangeSet or a superseding domain decision record.
- No silent overwrite of approved baselines or historical decisions.
- When a source is revised, superseded, withdrawn, or unavailable, mark the affected claim as review-required and revalidate before relying on it.
