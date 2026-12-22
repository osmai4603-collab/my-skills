# Ownership Boundaries — Frontend Engineer

## Exclusive outputs
- `FrontendAppShellImplementation@1.0.0` — App shell, route structure, and navigation. Primary consumer: `system-integrator`.\n- `FrontendComponentImplementation@1.0.0` — Reusable components implementing approved design tokens and states. Primary consumer: `ux-ui-designer`.\n- `FrontendApiIntegration@1.0.0` — Client-side state/API integration against wire contract. Primary consumer: `backend-engineer`.\n- `AccessibleResponsiveUI@1.0.0` — Responsive/accessibility implementation evidence. Primary consumer: `quality-engineer`.\n- `FrontendTestEvidence@1.0.0` — Component and UI-flow test results. Primary consumer: `quality-engineer`.\n
## Consumes/reviews only
- `DesignArtifact@1.0.0` from `ux-ui-designer`; that upstream owner retains meaning, version, and approval.\n- `APIContractArtifact@1.0.0` from `api-contract-architect`; that upstream owner retains meaning, version, and approval.\n- `ArchitectureDecision@1.0.0` from `solution-architect`; that upstream owner retains meaning, version, and approval.\n- `Requirement@2.0.0` from `system-requirements-engineer`; that upstream owner retains meaning, version, and approval.\n- `SecurityControlSet@1.0.0` from `security-engineer`; that upstream owner retains meaning, version, and approval.\n
## Prohibited overlaps
- API/data design is upstream contract ownership; do not silently redefine either.
- Frontend realizes approved UX and API usage; UX owns experience decisions and API Contract owns wire semantics.
- Quality, security, and operations gates retain independent verdicts; this role has none.
Each `owned_outputs` item maps to one primary owner in this package; contribution/review does not transfer ownership.
