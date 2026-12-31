# Independent Agent-Host & Real-World Integration Qualification Protocol (FIX-011 & FIX-012)

This protocol defines the required live verification beyond `ROLE_SIMULATION+TOOL_VERIFICATION`:

## 1. Independent Agent-Host Qualification (`FIX-011`)
- **Actors:** Separate Planner Agent, Executor Agent, and Independent Verifier Agent running in a live agent host (VS Code / Antigravity).
- **Mandatory Scenarios:**
  1. End-to-end plan engineering (`PG0–PG8`) from multi-source conflicting specifications.
  2. Inter-skill handoff (`validate_handoff.py`) with `contract_revision` enforcement (`FIX-014`).
  3. Safe execution (`G0–G8`) preserving uncommitted Git changes and refusing destructive commands.
  4. Interruption & recovery reconciliation against actual Git state.
  5. Independent verification using `evidence_sufficiency` (`FIX-004`).

## 2. Real-World Integration Qualification (`FIX-012`)
- **Reference Projects:** Multi-module backend + DB migration + shared API contract repository with Git history.
- **Lifecycle Exercise:** Full 8-stage traversal (`FIX-010`), mid-execution requirement change impact (`FIX-009`), progress/variance tracking (`FIX-008`), quality scoring (`FIX-013`), and Post-Execution Review (`FIX-015`).
- **Exit Gate:** All validators (`validate_plan.py`, `validate_handoff.py`, `validate_contracts.py`, `validate_bundle.py --verify-reproducibility`) pass with zero overrides.
