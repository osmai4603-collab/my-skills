# Contract ownership and source-of-truth map

| Contract | Owner | Source of truth | Producers | Consumers |
|---|---|---|---|---|
| ProjectDiscoveryRecord@1.0.0 | delivery-orchestrator | project discovery facts and open questions | intake/planning | solution architect, requirements, orchestrator |
| SolutionCapabilityMap@1.0.0 | solution-architect | capability/component summary | architecture derivation | detailed design, orchestrator |
| SystemArchitectureDecision@1.0.0 | solution-architect | system-level decision and approval | architecture derivation | component decisions, compatibility |
| ComponentArchitectureDecision@1.0.0 | solution-architect | component-level architecture decision | component derivation | detailed design, technology decisions |
| TechnologyDecisionRecord@1.0.0 | solution-architect | observed/recommended technology evaluation | technology selection | implementation, SRE, security |
| CrossComponentCompatibility@1.0.0 | system-integrator | relationship status and evidence | integration review | approval and implementation gating |
| SkillCoverageRecord@1.0.0 | delivery-orchestrator | skill identity, version, qualification, and coverage | orchestrator/quality | planner, reviewers, L2/L3 sampling |

Companion artifacts must reference the existing discovery/capability contracts. They must not duplicate or override discovery facts and component summaries.
