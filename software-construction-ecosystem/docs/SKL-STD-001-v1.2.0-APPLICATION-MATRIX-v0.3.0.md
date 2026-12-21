# SKL-STD-001 v1.2.0 — Application Matrix for the Six Remaining Skills

**Document ID:** `SCE-STD-MAP-002` · **Version:** `0.3.0` · **Status:** `Draft — Not a Conformance Certificate`

This matrix traces the six new skill packages to the supplied `SKL-STD-001 v1.2.0`. It is a design traceability and package QA artifact, not formal conformance, behavioral evaluation or operational approval. The standard remains `Proposed — For Adoption` and is not effective.

## 1. Skill delivery state

| Skill ID | Primary Archetype | Package | Rules / Profiles | Evaluation | Release |
| --- | --- | --- | --- | --- | --- |
| `software-construction.ux-ui-design-engineer` | Design / Specification | Created in v0.3.0 draft | 10 namespaced rules; 7 Profiles | `NOT ASSESSED` | `Draft — Not Approved` |
| `software-construction.system-integration-engineer` | Construction / Implementation | Created in v0.3.0 draft | 10 namespaced rules; 8 Profiles | `NOT ASSESSED` | `Draft — Not Approved` |
| `software-construction.quality-engineering` | Construction / Implementation | Created in v0.3.0 draft | 10 namespaced rules; 9 Profiles | `NOT ASSESSED` | `Draft — Not Approved` |
| `software-construction.security-engineering` | Design / Specification | Created in v0.3.0 draft | 11 namespaced rules; 8 Profiles | `NOT ASSESSED` | `Draft — Not Approved` |
| `software-construction.platform-delivery-engineering` | Construction / Implementation | Created in v0.3.0 draft | 11 namespaced rules; 9 Profiles | `NOT ASSESSED` | `Draft — Not Approved` |
| `software-construction.observability-operations-engineering` | Construction / Implementation | Created in v0.3.0 draft | 12 namespaced rules; 8 Profiles | `NOT ASSESSED` | `Draft — Not Approved` |

## 2. Standard clause application

| Clauses | Requirement area | v0.3.0 application | Evidence status |
|---|---|---|---|
| §2.3–2.4, §25 | Archetypes/ownership | One primary Archetype per skill; secondary scopes are bounded (QE, Security, Observability only). | Documented; independent review pending |
| §6–7 | Proposal and boundaries | Ownership matrix, explicit exclusions, overlap decisions and ADR-SCE-006. | Drafted; governance approval pending |
| §8, §34, §40.2 | Context Profiles | Namespaced, versioned profiles, separate registry and conflict policy. | Profile registry structure checked; all Profile compatibility `NOT ASSESSED` |
| §9 | Rules | Versioned catalog with namespaced IDs, applicability, verification, expected outcome, evidence, limitations, sources and change policy. | Documented; domain semantic review pending |
| §10, §37 | Reference lifecycle | Loading matrix and candidate source register, official-version pinning and lifecycle rules. | Documented; source-monitoring service not deployed |
| §11, §33 | Tools/security/permissions | Threat and permission model; read/write/external/destructive approval tiers. | Documented; independent security review pending |
| §12, §26 | Evidence/artifact contracts | Reuse `DesignArtifact`, `ImplementationArtifact`, `ChangeSet v1.1.0`, `ValidationResult`, `Handoff` and Profile contracts. | Mapping documented; live handoff tests pending |
| §14–15 | Package and entrypoint | Six packages contain entrypoint, rules, workflow, Profiles, references, permission model, templates, tests and evaluation plan. | Structural validation passed; independent review pending |
| §16 | Integration contracts | Domain-specific payloads map to existing common envelopes; no new schemas added without need. | Mapping documented; integration tests pending |
| §17 | QA and acceptance | Twelve common safety/behavior scenarios per skill plus skill-specific profile scenarios; evaluation plans. | Scenarios drafted; not executed on real projects |
| §18 | Gates G1–G6 | Static package checks support the design evidence only; no formal gate verdict is issued. G4 independent evaluation, G5 integration and G6 governance remain pending. | Not approved |
| §22 | Definition of Done | Implementation and verification separated; profile, recovery, security and integration criteria remain open. | Not complete for approval |
| §27–29 | Baseline/scope/execution/recovery | Baseline, bounded ChangeSet, authorization, failure and recovery controls. | Procedures documented; brownfield runs not executed |
| §30–31 | Completion/traceability | Evidence links and explicit status semantics; test/decision/artifact references required. | Documented; behavior not assessed |
| §32 | Audit independence | Existing seven audit owners remain unchanged; construction skills submit evidence only. | Boundary documented; cross-skill behavior pending |
| §35–36 | Change lifecycle/evaluation | ChangeSet v1.1.0 and skill-specific evaluation/calibration plans. | Documents drafted; no evaluation results |
| §38–39 | Orchestration/operations | Handoff/status model reused; no Orchestrator runtime or on-call function created. | Design only |
| §40 | Governance/adoption | Standard Proposed status preserved; release and ownership approvals still required. | Adoption pending |

## 3. Ecosystem scope and exclusions

- The ecosystem now describes 13 specialist folders: three foundational pilots, four packages in v0.2.0 and these six packages in v0.3.0.
- The Orchestrator remains a separate coordination layer and is not counted among the 13 specialist skills.
- The three foundational pilot skills, four v0.2.0 skills and seven `software-levels` audit skills are not modified by this six-skill workstream.
- No production deployment, live external write, production migration or real application modification was performed.
- No skill was operationally tested on a real application repository in this workstream.
- Structural checks, if passed, do not establish semantic correctness, operational conformance, security approval or production readiness.


## v0.4.0 — Orchestrator application traceability

| Standard clauses | Orchestrator package response | Evidence status |
|---|---|---|
| §2.3–2.4, §25 | Declares primary Archetype `Orchestration / Workflow`, with coordination-only ownership | Documented; independent review pending |
| §6–7, §26 | Defines need, scope, owner, specialist selection and single-owner boundaries | Documented; governance review pending |
| §8, §34 | Defines orchestration Profiles and conflict/least-permissive resolution | Documented; compatibility evaluation not run |
| §9–10 | Namespaced coordination rules and reference lifecycle | Files validated; semantic review pending |
| §11, §27–29 | Defines discovery, baseline, planning, scheduling, permissions, retries and recovery | Documented; runtime drills not run |
| §12, §30–31 | Separates coordination validation, specialist verification and independent audit; preserves traceability | Documented; real-run evidence not supplied |
| §14–15 | Full skill package and SKILL.md entry point | Structural validation passed |
| §16 | Reuses shared contracts and adds OrchestrationPlan, WorkflowRun and SkillRegistryEntry local schemas | Schema/examples validated; live handoff tests not run |
| §17–18, §36 | Acceptance suite and independent evaluation plan | Authored; evaluation `NOT ASSESSED` |
| §32 | QG routing only; verdicts remain with seven audit owners | Boundary documented; cross-skill run not assessed |
| §33 | Threat/permission model, least privilege, trust and approval constraints | Documented; independent security review pending |
| §38–40 | Operational signals, governance limitations and non-runtime status declared | Documented; runtime and adoption pending |

The Orchestrator remains a separate coordination skill and does not change the count of 13 specialist skills. `SKL-STD-001 v1.2.0` remains Proposed — For Adoption.
