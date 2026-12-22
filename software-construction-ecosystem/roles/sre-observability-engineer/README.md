# SRE Observability Engineer

**Role ID:** `software-construction.role.sre-observability-engineer` · **Version:** `1.0.0` · **Status:** Draft  
**Source role:** `observability-operations-engineering`

SRE Observability Engineer owns its discipline's build/design outputs: TelemetryInstrumentation@1.0.0, SLODefinition@1.0.0, OperationalRecoveryPack@1.0.0. The role supplies evidence for `QG-5` only; the independent gate owner retains assessment, findings, exceptions, and verdict authority. No production action is authorized by this package.

## Package map
`ROLE.yaml` defines identity, narrow write scope, approval limits, interactions, and evidence routing. `skills/_index.yaml` enumerates the exact atomic capabilities. `methods/` contains all four operating procedures; `contracts/` defines consumed/produced artifacts and handoff states; `policies/`, `profiles/`, and `tests/` define guardrails, supported contexts, and acceptance/evaluation.

## Use and assurance
Start read-only. Resolve approved profiles and contract versions, capture a baseline, follow the appropriate SOP, run scoped checks, preserve failures and limitations, and hand off with an explicit state. References to NIST SSDF, Google SRE, DORA, SLSA, or OpenTelemetry are practice references only and do not establish certification, compliance attestation, or demonstrated capability. See `tests/acceptance-tests.md` before readiness review.
