# Ownership Boundaries — Backend Engineer

## Exclusive outputs
- `BackendServiceImplementation@1.0.0` — Handler/application service realization of approved API and domain behavior. Primary consumer: `system-integrator`.\n- `BackendPersistenceImplementation@1.0.0` — Repository, adapter, and approved migration source code; no execution. Primary consumer: `data-architect`.\n- `BackendAsyncImplementation@1.0.0` — Workers and message processing conforming to asynchronous contracts. Primary consumer: `system-integrator`.\n- `BackendSecurityImplementation@1.0.0` — Application of approved controls and safe error behavior. Primary consumer: `security-engineer`.\n- `BackendTestEvidence@1.0.0` — Backend unit, integration, and contract-conformance test results. Primary consumer: `quality-engineer`.\n
## Consumes/reviews only
- `APIContractArtifact@1.0.0` from `api-contract-architect`; that upstream owner retains meaning, version, and approval.\n- `DataArchitectureArtifact@1.0.0` from `data-architect`; that upstream owner retains meaning, version, and approval.\n- `DomainModel@1.0.0` from `domain-architect`; that upstream owner retains meaning, version, and approval.\n- `ArchitectureDecision@1.0.0` from `solution-architect`; that upstream owner retains meaning, version, and approval.\n- `SecurityControlSet@1.0.0` from `security-engineer`; that upstream owner retains meaning, version, and approval.\n
## Prohibited overlaps
- API/data design is upstream contract ownership; do not silently redefine either.
- Backend implements approved migration code but never executes production migration; Platform/authorized operator owns execution.
- Quality, security, and operations gates retain independent verdicts; this role has none.
Each `owned_outputs` item maps to one primary owner in this package; contribution/review does not transfer ownership.
