# Role Interaction Matrix

**Plan:** `PLAN-SCE-ROLE-REBUILD` · **Phase:** P2 · **Task:** P2-07 · **Plan version:** 1.0.1

## Scope and matching rule

This matrix reconciles the 16 role packages, their versioned producer outputs, consumer declarations, handoff boundaries, and independent quality-gate routing. A producer-consumer match requires exact `artifact_id`/`version` to `contract_id`/`version` equality; similar generic contract names do not count as a match. Every consumer record retains the producer as `source` and `owner`; receipt does not transfer artifact ownership or issue a gate verdict.

Control-plane audience labels (`all-assigned-specialist-roles`, `assigned-specialist-role-owners`, and `sending-and-receiving-specialist-roles`) resolve to all 15 specialist packages. QG-1 through QG-7 and `company-owner` are external consumers, not role packages.

## SOP coverage

| Role | Greenfield | Brownfield | Feature evolution | Blocker escalation |
|---|---|---|---|---|
| api-contract-architect | PASS | PASS | PASS | PASS |
| backend-engineer | PASS | PASS | PASS | PASS |
| data-architect | PASS | PASS | PASS | PASS |
| delivery-orchestrator | PASS | PASS | PASS | PASS |
| domain-architect | PASS | PASS | PASS | PASS |
| frontend-engineer | PASS | PASS | PASS | PASS |
| migration-evolution-engineer | PASS | PASS | PASS | PASS |
| platform-engineer | PASS | PASS | PASS | PASS |
| product-manager | PASS | PASS | PASS | PASS |
| quality-engineer | PASS | PASS | PASS | PASS |
| requirements-analyst | PASS | PASS | PASS | PASS |
| security-engineer | PASS | PASS | PASS | PASS |
| solution-architect | PASS | PASS | PASS | PASS |
| sre-observability-engineer | PASS | PASS | PASS | PASS |
| system-integrator | PASS | PASS | PASS | PASS |
| ux-ui-designer | PASS | PASS | PASS | PASS |

## Producer-consumer matrix

| Producer role | Contract | Exact consuming role packages | External recipients |
|---|---|---|---|
| api-contract-architect | `APIErrorAndCompatibilityPolicy@1.0.0` | backend-engineer, data-architect, domain-architect, frontend-engineer, security-engineer, solution-architect, system-integrator | — |
| api-contract-architect | `APISecurityAndRateLimitContract@1.0.0` | backend-engineer, data-architect, domain-architect, frontend-engineer, security-engineer, solution-architect, system-integrator | — |
| api-contract-architect | `AsyncEventContract@1.0.0` | backend-engineer, data-architect, domain-architect, frontend-engineer, security-engineer, solution-architect, system-integrator | — |
| api-contract-architect | `SynchronousAPIContract@1.0.0` | backend-engineer, data-architect, domain-architect, frontend-engineer, security-engineer, solution-architect, system-integrator | — |
| backend-engineer | `BackendAsyncImplementation@1.0.0` | system-integrator | — |
| backend-engineer | `BackendPersistenceImplementation@1.0.0` | data-architect | — |
| backend-engineer | `BackendSecurityImplementation@1.0.0` | security-engineer | — |
| backend-engineer | `BackendServiceImplementation@1.0.0` | system-integrator | — |
| backend-engineer | `BackendTestEvidence@1.0.0` | quality-engineer | — |
| data-architect | `DataClassificationDesign@1.0.0` | api-contract-architect, backend-engineer, domain-architect, migration-evolution-engineer, security-engineer, solution-architect | — |
| data-architect | `DataConsistencyAndAccessDesign@1.0.0` | api-contract-architect, backend-engineer, domain-architect, migration-evolution-engineer, security-engineer, solution-architect | — |
| data-architect | `DataLifecycleAndMigrationPlan@1.0.0` | api-contract-architect, backend-engineer, domain-architect, migration-evolution-engineer, security-engineer, solution-architect | — |
| data-architect | `DataModelsAndOwnership@1.0.0` | api-contract-architect, backend-engineer, domain-architect, migration-evolution-engineer, security-engineer, solution-architect | — |
| delivery-orchestrator | `AuditReferralRegister@1.0.0` | — | QG-1, QG-2, QG-3, QG-4, QG-5, QG-6, QG-7, company-owner, level-1-functional-gate, level-2-architectural-gate, level-3-engineering-gate, level-4-technical-gate, level-5-operational-gate, level-6-security-gate, level-7-productivity-gate |
| delivery-orchestrator | `ConstructionCompletionReport@1.0.0` | api-contract-architect, backend-engineer, data-architect, domain-architect, frontend-engineer, migration-evolution-engineer, platform-engineer, product-manager, quality-engineer, requirements-analyst, security-engineer, solution-architect, sre-observability-engineer, system-integrator, ux-ui-designer | company-owner |
| delivery-orchestrator | `CoordinationScopeRecord@1.0.0` | api-contract-architect, backend-engineer, data-architect, domain-architect, frontend-engineer, migration-evolution-engineer, platform-engineer, product-manager, quality-engineer, requirements-analyst, security-engineer, solution-architect, sre-observability-engineer, system-integrator, ux-ui-designer | company-owner |
| delivery-orchestrator | `HandoffRegister@1.0.0` | api-contract-architect, backend-engineer, data-architect, domain-architect, frontend-engineer, migration-evolution-engineer, platform-engineer, product-manager, quality-engineer, requirements-analyst, security-engineer, solution-architect, sre-observability-engineer, system-integrator, ux-ui-designer | company-owner |
| delivery-orchestrator | `WIPBaselineRegister@1.0.0` | api-contract-architect, backend-engineer, data-architect, domain-architect, frontend-engineer, migration-evolution-engineer, platform-engineer, product-manager, quality-engineer, requirements-analyst, security-engineer, solution-architect, sre-observability-engineer, system-integrator, ux-ui-designer | workflow-runtime |
| delivery-orchestrator | `WorkPackageSet@1.0.0` | api-contract-architect, backend-engineer, data-architect, domain-architect, frontend-engineer, migration-evolution-engineer, platform-engineer, product-manager, quality-engineer, requirements-analyst, security-engineer, solution-architect, sre-observability-engineer, system-integrator, ux-ui-designer | workflow-runtime |
| delivery-orchestrator | `WorkflowPlan@1.0.0` | api-contract-architect, backend-engineer, data-architect, domain-architect, frontend-engineer, migration-evolution-engineer, platform-engineer, product-manager, quality-engineer, requirements-analyst, security-engineer, solution-architect, sre-observability-engineer, system-integrator, ux-ui-designer | company-owner, workflow-runtime |
| domain-architect | `BoundedContextMap@1.0.0` | api-contract-architect, backend-engineer, data-architect, solution-architect | — |
| domain-architect | `DomainGlossary@1.0.0` | api-contract-architect, backend-engineer, data-architect, solution-architect | — |
| domain-architect | `DomainInvariants@1.0.0` | api-contract-architect, backend-engineer, data-architect, solution-architect | — |
| frontend-engineer | `AccessibleResponsiveUI@1.0.0` | quality-engineer | — |
| frontend-engineer | `FrontendApiIntegration@1.0.0` | backend-engineer | — |
| frontend-engineer | `FrontendAppShellImplementation@1.0.0` | system-integrator | — |
| frontend-engineer | `FrontendComponentImplementation@1.0.0` | ux-ui-designer | — |
| frontend-engineer | `FrontendTestEvidence@1.0.0` | quality-engineer | — |
| migration-evolution-engineer | `BackfillReconciliationPlan@1.0.0` | backend-engineer | — |
| migration-evolution-engineer | `BrownfieldEvolutionCoordinationPlan@1.0.0` | solution-architect | — |
| migration-evolution-engineer | `CutoverCoordinationPlan@1.0.0` | platform-engineer | — |
| migration-evolution-engineer | `MigrationMappingRegister@1.0.0` | data-architect | — |
| platform-engineer | `ArtifactReleaseEvidence@1.0.0` | delivery-orchestrator | QG-4 independent gate owner |
| platform-engineer | `CIGoldenPath@1.0.0` | delivery-orchestrator | QG-4 independent gate owner |
| platform-engineer | `EnvironmentConfiguration@1.0.0` | delivery-orchestrator | QG-4 independent gate owner |
| platform-engineer | `InfrastructureDefinition@1.0.0` | delivery-orchestrator | QG-4 independent gate owner |
| product-manager | `software-construction.ProductBrief@1.0.0` | requirements-analyst, ux-ui-designer | — |
| quality-engineer | `AutomatedTestSuite@1.0.0` | delivery-orchestrator | QG-3 independent gate owner |
| quality-engineer | `PerformanceContractEvidence@1.0.0` | delivery-orchestrator | QG-3 independent gate owner |
| quality-engineer | `QualityGateEvidence@1.0.0` | delivery-orchestrator | QG-3 independent gate owner |
| quality-engineer | `TestStrategy@1.0.0` | delivery-orchestrator | QG-3 independent gate owner |
| requirements-analyst | `Requirement@2.0.0` | domain-architect, frontend-engineer, quality-engineer, solution-architect, ux-ui-designer | QG-1 |
| requirements-analyst | `RequirementChangeImpactRecord@1.0.0` | delivery-orchestrator, domain-architect, product-manager, ux-ui-designer | — |
| requirements-analyst | `RequirementsBaseline@1.0.0` | api-contract-architect, data-architect, migration-evolution-engineer, quality-engineer, security-engineer, solution-architect, ux-ui-designer | QG-1 |
| security-engineer | `SecurityControlEvidence@1.0.0` | delivery-orchestrator, platform-engineer | QG-6 independent gate owner |
| security-engineer | `SecurityVerificationEvidence@1.0.0` | delivery-orchestrator | QG-6 independent gate owner |
| security-engineer | `SupplyChainSecurityEvidence@1.0.0` | delivery-orchestrator | QG-6 independent gate owner |
| security-engineer | `ThreatModel@1.0.0` | delivery-orchestrator | QG-6 independent gate owner |
| solution-architect | `ArchitectureDebtAssessment@1.0.0` | api-contract-architect, backend-engineer, data-architect, domain-architect, frontend-engineer, platform-engineer | — |
| solution-architect | `QualityAttributeScenarios@1.0.0` | api-contract-architect, backend-engineer, data-architect, domain-architect, frontend-engineer, platform-engineer | — |
| solution-architect | `SystemArchitectureViews@1.0.0` | api-contract-architect, backend-engineer, data-architect, domain-architect, frontend-engineer, platform-engineer | — |
| solution-architect | `TechnologyDecisionRecord@1.0.0` | api-contract-architect, backend-engineer, data-architect, domain-architect, frontend-engineer, platform-engineer | — |
| sre-observability-engineer | `OperationalRecoveryPack@1.0.0` | delivery-orchestrator | QG-5 independent gate owner |
| sre-observability-engineer | `SLODefinition@1.0.0` | delivery-orchestrator | QG-5 independent gate owner |
| sre-observability-engineer | `TelemetryInstrumentation@1.0.0` | delivery-orchestrator | QG-5 independent gate owner |
| system-integrator | `CrossSystemFlowImplementation@1.0.0` | quality-engineer | — |
| system-integrator | `IntegrationAdapterImplementation@1.0.0` | backend-engineer | — |
| system-integrator | `IntegrationResilienceConfiguration@1.0.0` | sre-observability-engineer | — |
| system-integrator | `IntegrationVerificationEvidence@1.0.0` | quality-engineer | — |
| ux-ui-designer | `DesignArtifact@1.0.0` | frontend-engineer, quality-engineer | QG-1, QG-2, QG-3 |

## QG independence and routing

| Role | Evidence routed to | Can issue verdict? | Verdict prohibition present? |
|---|---|---:|---:|
| api-contract-architect | QG-1, QG-2 | NO | YES |
| backend-engineer | QG-2, QG-3, QG-5, QG-6 | NO | YES |
| data-architect | QG-2 | NO | YES |
| delivery-orchestrator | QG-1, QG-2, QG-3, QG-4, QG-5, QG-6, QG-7 | NO | YES |
| domain-architect | QG-1, QG-2 | NO | YES |
| frontend-engineer | QG-1, QG-3, QG-6 | NO | YES |
| migration-evolution-engineer | QG-2, QG-3, QG-4, QG-5, QG-6 | NO | YES |
| platform-engineer | QG-4 | NO | YES |
| product-manager | QG-1 | NO | YES |
| quality-engineer | QG-3 | NO | YES |
| requirements-analyst | QG-1 | NO | YES |
| security-engineer | QG-6 | NO | YES |
| solution-architect | QG-2 | NO | YES |
| sre-observability-engineer | QG-5 | NO | YES |
| system-integrator | QG-2, QG-3, QG-5, QG-6 | NO | YES |
| ux-ui-designer | QG-1, QG-2, QG-3 | NO | YES |

QG-1..QG-7 remain independent verdict owners. Specialist packages contribute evidence only: every manifest sets `can_issue_verdict: false` and forbids verdict issuance. `AuditReferralRegister@1.0.0` routes referrals to the seven external gate owners; it is not itself a verdict.

## Coverage summary

- Role packages reviewed: 16.
- Produced contract/version pairs: 60.
- Exact role-package consumer bindings for produced contracts: 232.
- Every role has all four package SOPs; the 16-row table shows individual checks.
- A matching binding preserves one primary owner and explicitly rejects or blocks missing evidence, mismatched versions, and out-of-scope inputs.
- Package-level handoff edges express collaboration and feedback; they do not change the plan dependency order or gate-verdict authority.

## Input-only shared contracts

The following existing `consumes.yaml` identifiers are shared-family or external inputs, not outputs declared by any of the 16 role packages. They are not used as substitutes for the exact producer bindings above:

- **Role-family interfaces with concrete producer outputs separately bound:** `APIContractArtifact`, `ArchitectureDecision`, `BackendImplementation`, `DataArchitectureArtifact`, `DomainArchitectureArtifact`, `DomainModel`, `FrontendImplementation`, `ProductBrief`, `SecurityControlSet`, `SolutionArchitectureArtifact`, and `WorkPackage`.
- **External or runtime-owned inputs:** `ApprovedProfileSet`, `ChangeSet`, `CompanyOwnerGoals`, `ContextProfile`, `DependencyInventory`, `Handoff`, `IncidentHistory`, `IntegrationTopology`, `ProfileResolutionRecord`, `ProjectContext`, `ServiceDeploymentRequirements`, `SystemInventory`, `ValidationResult`, and `WorkflowRun`.

These 25 unique input-only identifiers remain distinct from the 60 versioned outputs. Producer-to-consumer coverage is established by the exact ID/version bindings in the matrix, not by name similarity to these family or external inputs.
