# Ownership Boundaries — Migration Evolution Engineer

## Exclusive outputs
- `MigrationMappingRegister@1.0.0` — Source/target coordination register referencing data/API owner decisions. Primary consumer: `data-architect`.\n- `CutoverCoordinationPlan@1.0.0` — Approval-gated plan with operator ownership, checkpoints and rollback dependencies. Primary consumer: `platform-engineer`.\n- `BackfillReconciliationPlan@1.0.0` — Sequencing/reconciliation specification; executable scripts belong to Backend. Primary consumer: `backend-engineer`.\n- `BrownfieldEvolutionCoordinationPlan@1.0.0` — Strangler/evolution coordination plan, dependencies and specialist handoffs. Primary consumer: `solution-architect`.\n
## Consumes/reviews only
- `SystemInventory@1.0.0` from `solution-architect`; that upstream owner retains meaning, version, and approval.\n- `DataArchitectureArtifact@1.0.0` from `data-architect`; that upstream owner retains meaning, version, and approval.\n- `APIContractArtifact@1.0.0` from `api-contract-architect`; that upstream owner retains meaning, version, and approval.\n- `RequirementsBaseline@1.0.0` from `system-requirements-engineer`; that upstream owner retains meaning, version, and approval.\n- `BackendImplementation@1.0.0` from `backend-engineer`; that upstream owner retains meaning, version, and approval.\n
## Prohibited overlaps
- API/data design is upstream contract ownership; do not silently redefine either.
- Migration role coordinates plans only: Data Architecture owns target data design, API Contract owns wire compatibility, Backend owns code, Platform/authorized operator owns execution.
- Quality, security, and operations gates retain independent verdicts; this role has none.
Each `owned_outputs` item maps to one primary owner in this package; contribution/review does not transfer ownership.
