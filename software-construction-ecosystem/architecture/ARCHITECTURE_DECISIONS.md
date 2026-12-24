# Architecture Decision Records — Construction Ecosystem

**Document ID:** `SCE-ADR-LOG-001` · **Version:** `0.3.0` · **Status:** Proposed

## ADR-SCE-001 — Separate construction and auditing ecosystems

- **Status:** Accepted for this draft baseline
- **Decision:** Keep construction skills and `software-levels` audit skills as separate ecosystems with explicit evidence handoffs.
- **Reason:** Different primary outputs, responsibilities and authority boundaries.
- **Consequence:** Build validation results cannot be presented as audit findings or gate verdicts.

## ADR-SCE-002 — Use primary archetype plus explicit secondary archetypes

- **Status:** Accepted for this draft baseline
- **Decision:** Every skill declares one primary archetype; secondary archetypes are declared only for explicitly owned outputs.
- **Reference:** `SKL-STD-001 v1.2.0` sections 2.3–2.4 and 25.

## ADR-SCE-003 — Separate data design from data implementation

- **Status:** Accepted for this draft baseline
- **Decision:** Data Architecture owns schema/persistence design and migration plan; Backend owns migration code and repository implementations. Production migration execution remains approval-gated.
- **Consequence:** No silent schema drift and no direct production mutation by the Data Architecture skill.

## ADR-SCE-004 — Separate API contracts from endpoint/client implementation

- **Status:** Accepted for this draft baseline
- **Decision:** API Contract Engineer owns protocol-visible semantics and contract documents. Backend/Frontend implement against approved versioned contracts.
- **Consequence:** Breaking contract changes require impact analysis and a versioned contract revision.

## ADR-SCE-005 — Add specialized artifact envelopes

- **Status:** Proposed
- **Decision:** Add DataArchitectureArtifact, APIContractArtifact and ImplementationArtifact contracts, plus ProfileResolutionRecord and ChangeSet v1.1.0.
- **Reason:** New skills need machine-checkable ownership, traceability and separate implementation/verification states.
- **Compatibility:** Keep previous contracts and ChangeSet v1.0.0 for existing pilot consumers.

## ADR-SCE-006 — Profile composition is explicit and restrictive

- **Status:** Accepted for this draft baseline
- **Decision:** Resolve product/workload, technology, architecture, environment, assurance and scale as dimensions. Conflicts block automatic execution; no profile may weaken mandatory constraints.

## ADR-SCE-007 — Defer Orchestrator runtime

- **Status:** Accepted
- **Decision:** Keep orchestration as specification/manual handoff until specialist skills and contracts are validated in real project trials.
- **Reason:** Avoid automating unstable contracts and ambiguous authority.

## ADR-SCE-008 — Skill ID migration is deferred

- **Status:** Accepted for this draft baseline
- **Decision:** New skills use `software-construction.<skill-slug>`; the initial three pilot slugs retain legacy IDs to avoid silent identity and consumer breakage.
- **Consequence:** A future migration requires explicit impact analysis and alias/deprecation policy.

## ADR-SCE-009 — Namespaced profile and contract identifiers

- **Status:** Accepted for this draft baseline
- **Decision:** New contract IDs and Profile IDs use the `software-construction.<slug>` namespace; the three original pilot Skill IDs and legacy contract IDs are retained until a separately approved compatibility migration.
- **Reason:** Align new assets with `SKL-STD-001 v1.2.0` §40.2 without silently changing existing consumer identifiers.
- **Consequence:** New artifacts and Profile Resolution records must reference namespaced IDs; aliases are not implicit.

## ADR-SCE-010 — Separate ContextProfile definition from ProfileResolutionRecord

- **Status:** Accepted for this draft baseline
- **Decision:** `ContextProfile` defines a versioned composable profile, while `ProfileResolutionRecord` captures a concrete selection and conflict-resolution outcome.
- **Reason:** A reusable Profile definition and a particular runtime resolution are different artifacts with different owners and lifecycles.
- **Consequence:** Both contracts have independent schemas and must be validated at handoff boundaries.

## ADR-SCE-011 — Canonical Observability Skill Identity

- **Status:** Accepted for ecosystem draft v0.3.0; pending governance approval.
- **Decision:** Use `software-construction.observability-operations-engineering` as the canonical skill ID.
- **Context:** Earlier target inventory used `observability-reliability-engineering`, while the approved group decomposition referred to Observability & Operations Engineering.
- **Rationale:** The scope includes telemetry, operational signals, runbooks and recovery evidence, while avoiding a misleading implication that the skill owns system-wide reliability outcomes or production operations authority.
- **Consequences:** All package paths and references use the canonical slug. The former slug is retained only as a historical alias in this decision record; no duplicate skill is created.

## ADR-SCE-012 — Use native Antigravity orchestration guidance

- **Status:** Accepted for this draft baseline
- **Decision:** Remove the standalone Go `orchestrator-runtime`; use the existing Delivery Orchestrator role, shared contracts and validation suites, with workspace guidance in `.agent/rules/multi-step-delivery.md` and `.agent/workflows/multi-step-delivery.md`.
- **Reason:** Antigravity supplies agent and workflow interaction directly; this repository does not need a parallel HTTP service, worker pool or adapter runtime.
- **Consequences:** Native guidance coordinates planning and handoffs but does not itself guarantee DAG execution, write isolation, durable run state or adapter dispatch. Use platform-supported branch/workspace isolation where available, validate each handoff, and retain explicit authorization gates for deployment, deletion and publication. Registry snapshots remain under `registry/`; the former adapter contract is retained under `contracts/legacy/`.
