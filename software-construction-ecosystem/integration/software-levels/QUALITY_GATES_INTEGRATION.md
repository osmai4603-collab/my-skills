# Integration with `software-levels` Quality Gates

**Document ID:** `SCE-QG-INT-001` · **Version:** `0.3.0` · **Status:** Proposed

## 1. Authority boundary

The seven `software-levels` skills remain independent `Audit / Evaluation Skills`. Their criteria, severity models, evidence interpretations, maturity levels, scorecard rows and verdicts remain owned by the audit package. This construction ecosystem does not copy or redefine those contracts. Build skills produce artifacts, Change Sets and self-validation evidence only.

## 2. Exact gate ownership and build evidence

| Gate | Gate skill | Criteria family | Build evidence producers |
|---|---|---|---|
| QG-1 Functional | `level-1-functional-gate` | `FN-*` | Requirements, Domain Model, API contracts, UX flows, acceptance tests |
| QG-2 Architectural | `level-2-architectural-gate` | `AR-*` | Solution Architecture, Data Architecture, API contracts, ADRs and boundaries |
| QG-3 Engineering | `level-3-engineering-gate` | `EN-*` | Backend/Frontend code, tests, static/build results, error handling, integration evidence |
| QG-4 Technical | `level-4-technical-gate` | `TC-*` | Configuration, build/release/run artifacts, packaging, pipeline and IaC evidence |
| QG-5 Operational | `level-5-operational-gate` | `OP-*` | Telemetry, SLO/SLI configuration, alerts, rollback tests, runbooks |
| QG-6 Security | `level-6-security-gate` | `SC-*` | Security design, secrets/SAST/SCA/DAST/SBOM outputs and implementation evidence |
| QG-7 Productivity & Delivery | `level-7-productivity-gate` | `PR-*` | DORA/DevEx instrumentation and delivery data |

Exact criterion meaning and MUST/SHOULD status must be taken from the specific `software-levels` release in use. This is routing only.

## 3. Routing rules for the four new skills

- Data Architecture supplies data models, ownership, constraints, transaction design, migration plan and indexing rationale to QG-2 and downstream implementation. It does not issue QG-2 verdicts or perform QG-3/4 assessment.
- API Contract Engineer supplies versioned API/event contracts, schemas and compatibility policies to QG-1/QG-2 and consumers. Spec validity is not runtime conformance.
- Backend Construction supplies source, migration implementation, tests and build results to QG-3/QG-6 as relevant. It must not declare QG verdicts or change API/Data designs silently.
- Frontend Construction supplies UI code, component/state tests, API client conformance and relevant accessibility/UX evidence. It must not declare audit conformance.

## 4. Finding versus ValidationResult

A build `ValidationResult` records a named check that actually ran, with command/tool/version, scope, expected and actual result, evidence and limitations. It is not an audit `Finding` and never implies a QG pass. Build skills must not create duplicate security or engineering findings; they refer evidence to the primary gate owner.

## 5. Security and operational ownership

Backend/Frontend may implement approved controls and provide evidence. Security Engineering owns security design/control implementation coordination; QG-6 owns security verdicts. Platform and Observability skills produce deployment/operational artifacts; QG-4/QG-5 assess them. No builder may issue a gate waiver.

## 6. Integration acceptance

- [ ] All seven gate skill IDs are treated as audit owners.
- [ ] Construction artifacts and ValidationResults are not represented as Findings or QG verdicts.
- [ ] Data design and API contracts remain separate from implementation.
- [ ] Backend/Frontend changes link to approved requirements, decisions and contracts.
- [ ] Handoffs preserve artifact IDs, versions, Profiles and evidence.
- [ ] No duplicated security Finding across QG-3/QG-6.
- [ ] QG scorecard and shared audit contract remain unchanged.

**Integration validation status:** `NOT ASSESSED` — mapping is documented; no cross-skill execution test was run in this workstream.


## Construction ecosystem v0.3.0 — additional evidence producers

| Construction skill | Evidence it may provide | Independent audit owner (unchanged) | Prohibited action |
|---|---|---|---|
| UX/UI Design Engineer | Journey traceability, UX/UI specifications, interaction states, design-system mappings, accessibility design criteria and user-test records | QG-1 / QG-2 / relevant existing gate owner | No independent UX/accessibility verdict or QG score. |
| System Integration Engineer | Adapter implementation, protocol/event mapping, integration/contract/E2E results, retry/idempotency/failure evidence | Relevant QG-1 / QG-2 / QG-3 / QG-4 / QG-5 owner | No API/domain contract ownership or QG verdict. |
| Quality Engineering | Test strategy, coverage rationale, suites, fixtures, test reports, flaky-test and mutation evidence | QG-3 | No independent QG-3 engineering verdict. |
| Security Engineering | Threat model, security requirements, control evidence, scan/test results, exceptions and risk records | QG-6 | No independent QG-6 verdict or risk acceptance authority. |
| Platform Delivery Engineering | Build reproducibility, pipeline, artifact digest/provenance, IaC plan, deployment/recovery test evidence | QG-4 (and QG-5 for operational evidence) | No technical-readiness verdict or production approval. |
| Observability & Operations Engineering | Telemetry coverage, SLI/SLO definitions, alert tests, dashboards, runbooks, recovery exercise evidence | QG-5 | No operational-readiness verdict or implicit on-call authority. |

The audit skills retain the exclusive right to define criteria, assess evidence, assign findings/severity and issue gate verdicts. Construction outputs are evidence inputs only.
