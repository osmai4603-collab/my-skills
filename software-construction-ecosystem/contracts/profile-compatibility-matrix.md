# Profile Compatibility Matrix (P1-05)

Status: Draft / NOT ASSESSED.

| Dimension | Rule |
|---|---|
| lifecycle | greenfield and brownfield-modernization/discovery-only are mutually exclusive unless explicitly split into separate resolution records. |
| architecture-style | modular-monolith vs service-based may conflict; resolve explicitly. |
| assurance-regulation | regulated/sensitive profiles add constraints; never weaken. |
| scale | high-availability/high-volume require explicit QAS/evidence; missing evidence => conditional/blocked. |

Machine-readable source of truth: `contracts/context-profile-registry.json`. Conflicts produce `ProfileResolutionRecord.resolution_status=conflict-blocked`.
