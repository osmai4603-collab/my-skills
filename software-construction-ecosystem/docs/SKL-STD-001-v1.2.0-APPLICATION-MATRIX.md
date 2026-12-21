# SKL-STD-001 v1.2.0 — Application Matrix for the Four New Skills

**Document ID:** `SCE-STD-MAP-001` · **Version:** `0.1.0` · **Status:** `Draft — Not a Conformance Certificate`

This matrix records where the four new draft skills address the supplied `SKL-STD-001 v1.2.0`. It is a package design traceability aid, not proof of formal adoption or operational conformance. The standard itself remains `Proposed — For Adoption` and is not effective.

| Standard clauses | Requirement area | Package implementation | Evidence status |
|---|---|---|---|
| §2.3–2.4, §25 | Primary/secondary Archetypes and ownership boundaries | Four `SKILL.md` files declare one primary Archetype; API Contract has a bounded secondary Authoring role only for machine-readable contract artifacts. Ownership and handoffs are documented. | Documented; independent review pending |
| §6–7 | Skill proposal, ownership and overlap | Architecture inventory, ADRs and ownership matrix define the four responsibilities and their out-of-scope areas. | Drafted; governance approval pending |
| §8, §34, §40.2 | Context Profiles, composition and namespacing | Each skill has a structured Profile registry; `ContextProfile` and `ProfileResolutionRecord` are separate schemas. Profile IDs are namespaced. | Schema validated; profile compatibility evaluations not run |
| §9 | Rules and decision source of truth | Each skill has a versioned `references/rules-catalog.md` with IDs, rule versions, type, applicability, verification, evidence, expected outcome, limitations, source and change policy. | Files/links validated; semantic domain review pending |
| §10, §37 | Reference loading and lifecycle | Each skill has a loading matrix and lifecycle policy; sources have owner/status/access information. | Documented; scheduled source-monitoring operation not deployed |
| §11, §33 | Execution tools, trust, security and permissions | Each skill has a threat/permission model; read/write/external/destructive scopes and approval boundaries are stated. | Documented; independent security review and adversarial evaluation not run |
| §12, §26 | Evidence and Artifact contracts | Data/API/Implementation artifact schemas include owner, producer version, source context, profile/rule/requirement/decision references, content/location, and validation evidence fields as applicable. | JSON Schema validated; artifact semantics on real projects not evaluated |
| §14–15 | Package structure and `SKILL.md` entry point | Four complete skill folders include identity, workflow, rules, loading, tools, recovery, output, evaluation, limitations and operational signal requirements. | Structural validation passed |
| §16 | Integration contracts | Namespaced Data Architecture, API Contract, Implementation, ContextProfile, ProfileResolutionRecord and ChangeSet v1.1 contracts added; legacy v1.0 ChangeSet retained. | Schema and example validation passed; live handoff tests not run |
| §17 | Quality assurance and test strategy | Each skill has acceptance cases and an evaluation plan; validator checks package, links, schema examples and selected negative cases. | Package QA passed; skill behavior evaluation not run |
| §18 | Acceptance Gates G1–G6 | Gate requirements are mapped to the package and status is listed in `IMPLEMENTATION_STATUS.md`. | Gates not approved; G4 independent evaluation and G5 integration remain not assessed |
| §22 | Definition of Done | Implementation and verification states are distinct; real-project, recovery, security and integration criteria are explicitly pending. | Not complete for approval |
| §27–29 | Workspace baseline, scope, change safety, execution and recovery | Backend and Frontend workflows require baseline capture, bounded Change Scope, authorization and recovery policy. Data/API skills remain design-only and do not mutate the workspace. | Procedures documented; brownfield execution tests not run |
| §30 | Validation and completion semantics | `ImplementationArtifact` and `ChangeSet v1.1.0` enforce separate implementation/verification statuses; verified records require validation/evidence references. | Schema validation passed; execution evidence not supplied |
| §31 | Traceability and Construction QA | Workflows and outputs preserve requirement, decision, artifact, change, test and validation links; acceptance suites include failure, scope and untrusted-input cases. | Documented; test cases not executed against real repositories |
| §32 | Audit independence | QG integration map preserves all seven audit owners; builders provide ValidationResults and artifacts, not QG verdicts. | Boundary documented; cross-skill execution not assessed |
| §35 | Change Set lifecycle | New ChangeSet v1.1 schema records baseline, planned/actual changes, approvals, status, recovery and verification. | Schema/example validation passed; runtime transitions not exercised |
| §36 | Evaluation and calibration | Four skill-specific evaluation plans define capabilities and measures; current evaluation status is `NOT ASSESSED`. | Plans drafted; no evaluation results |
| §38–39 | Orchestration, operations and observability | Existing orchestration documents define handoffs and statuses; skill instructions define operational signals. No Orchestrator runtime is included. | Design only; runtime not implemented |
| §40 | Governance, adoption and conformance | Standard version and Proposed status are preserved; namespace and release decisions are recorded; governance owner and approver remain unassigned. | Adoption and final conformance decision pending |

## 1. Skill-level delivery state

| Skill | Primary Archetype | Skill package | Evaluation | Release state |
|---|---|---|---|---|
| `software-construction.data-architecture-engineer` | Design / Specification | Created | `NOT ASSESSED` | `Draft — Not Approved` |
| `software-construction.api-integration-contract-engineer` | Design / Specification | Created; secondary Authoring limited to contract files | `NOT ASSESSED` | `Draft — Not Approved` |
| `software-construction.backend-construction-engineer` | Construction / Implementation | Created | `NOT ASSESSED` | `Draft — Not Approved` |
| `software-construction.frontend-construction-engineer` | Construction / Implementation | Created | `NOT ASSESSED` | `Draft — Not Approved` |

## 2. Explicit exclusions

- The three foundational pilot skills are preserved and not modified or evaluated in this workstream.
- The seven `software-levels` audit skills and their criteria, verdicts, scorecards and contracts are not changed.
- No database migration, API publication, production deployment, production write or live application modification was performed as part of this package build.
- No skill has been operationally tested on a real application repository in this workstream.
