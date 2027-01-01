# Independent Agent-Host & Real-World Integration Qualification Protocol (HISTORICAL / NOT NORMATIVE)

> **STATUS: HISTORICAL / NOT NORMATIVE — DO NOT USE FOR v5.0.0 QUALIFICATION.**
>
> This file is retained only as historical context from a pre-v5.0.0 qualification draft.
> It is **not** a current qualification instruction for `Execution Plan Engineering Suite v5.0.0`.
>
> **Normative v5.0.0 sources (use these instead):**
> - `qualification/v5.0.0/README.md` — qualification layers Q1–Q7, scenario groups, release gates.
> - `AGENT-HOST-INTEGRATION-PROTOCOL-v5.0.0.md` — host capability model, four-role identity rules, dispatch/coordination, recovery, security assurance, acceptance requirements.
> - `SECURITY-ASSURANCE-PROFILE-v5.0.0.md` — assurance levels and required evidence.
> - `qualification/security/ATTESTATION-AND-TRUST-PROTOCOL.md` — attestation/trust requirements.
> - `APPROVAL-READINESS-AND-REMAINING-QUALIFICATION-v5.0.0.md` (APR-v5.0.0-001) — release gate / remaining qualification work.
>
> **Why this file is non-normative:** it uses legacy FIX-era labels, describes only three agent roles (missing the distinct Acceptance Owner role required by v5.0.0), and does not define the v5.0.0 Q1–Q7 evidence, identity, host-trace, revocation, recovery, or approval requirements.
>
> Any v5.0.0 campaign evidence must be produced under the normative sources above and tied to the exact package SHA-256 for the release candidate.

---
## Historical content (superseded)

This protocol previously defined live verification beyond `ROLE_SIMULATION+TOOL_VERIFICATION`:

## 1. Independent Agent-Host Qualification (historical)
- **Actors (superseded):** Separate Planner Agent, Executor Agent, and Independent Verifier Agent running in a live agent host (VS Code / Antigravity).
- **v5.0.0 correction:** four independent roles are required: Planner, Executor, Independent Verifier, and Acceptance Owner. Independent final qualification reviewer (Q7) must also be independent of the campaign participants.
- **Mandatory scenarios (superseded summary):**
  1. End-to-end plan engineering (`PG0–PG8`) from multi-source conflicting specifications.
  2. Inter-skill handoff (`validate_handoff.py`) with `contract_revision` enforcement.
  3. Safe execution (`G0–G8`) preserving uncommitted Git changes and refusing destructive commands.
  4. Interruption & recovery reconciliation against actual Git state.
  5. Independent verification using `evidence_sufficiency`.

## 2. Real-World Integration Qualification (historical)
- **Reference projects:** Multi-module backend + DB migration + shared API contract repository with Git history.
- **Lifecycle exercise:** Full 8-stage traversal, mid-execution requirement change impact, progress/variance tracking, quality scoring, and Post-Execution Review.
- **Exit gate (superseded):** Validators pass with zero overrides. **v5.0.0 correction:** validator pass is necessary but not sufficient; Q4–Q7 require live host evidence, real-project evidence, security assurance evidence, independent review, and authorized release approval bound to the package digest.
