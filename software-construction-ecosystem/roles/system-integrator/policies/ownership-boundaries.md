# Ownership Boundaries — System Integrator

## Exclusive outputs
- `IntegrationAdapterImplementation@1.0.0` — Adapters/protocol bridges between approved boundaries. Primary consumer: `backend-engineer`.\n- `CrossSystemFlowImplementation@1.0.0` — Composition of existing components into approved end-to-end flows. Primary consumer: `quality-engineer`.\n- `IntegrationResilienceConfiguration@1.0.0` — Bounded timeout/retry/idempotency behavior at integration edges. Primary consumer: `sre-observability-engineer`.\n- `IntegrationVerificationEvidence@1.0.0` — Reproducible cross-component integration scenarios/results. Primary consumer: `quality-engineer`.\n
## Consumes/reviews only
- `IntegrationTopology@1.0.0` from `solution-architect`; that upstream owner retains meaning, version, and approval.\n- `APIContractArtifact@1.0.0` from `api-contract-architect`; that upstream owner retains meaning, version, and approval.\n- `BackendImplementation@1.0.0` from `backend-engineer`; that upstream owner retains meaning, version, and approval.\n- `FrontendImplementation@1.0.0` from `frontend-engineer`; that upstream owner retains meaning, version, and approval.\n- `SecurityControlSet@1.0.0` from `security-engineer`; that upstream owner retains meaning, version, and approval.\n
## Prohibited overlaps
- API/data design is upstream contract ownership; do not silently redefine either.
- Integrator composes approved interfaces only; Backend/Frontend retain internal implementation ownership.
- Quality, security, and operations gates retain independent verdicts; this role has none.
Each `owned_outputs` item maps to one primary owner in this package; contribution/review does not transfer ownership.
