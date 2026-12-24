# SKL-STD-001 v1.2.0 — Application Matrix

**Skill:** `software-construction.system-requirements-engineer`  
**Skill version:** `0.2.0` · **Matrix version:** `1.0.0`  
**Status:** `Design traceability — not a conformance certificate`  
**Standard status:** `Proposed — For Adoption`; not formally approved/effective.

This matrix maps the upgraded skill package to relevant clauses of the supplied standard. A documented control is not evidence that the corresponding runtime capability has passed independent evaluation.

| Standard clauses | Requirement area | Package evidence | Evidence / gate status |
|---|---|---|---|
| §2.3–2.4, §4, §25–26 | Primary Archetype, domain ownership, one owner per artifact | `SKILL.md`, `docs/architecture.md`, `references/ownership-boundaries.md`, ecosystem ownership matrix | Documented; independent G1 review pending |
| §6–7 | Proposal need and overlap analysis | Architecture brief documents distinct ownership over Requirement/RequirementsBaseline; cross-skill boundaries and referrals defined | Documented; governance approval pending |
| §8, §34, §40.2 | Context Profiles, composition and namespacing | Eight machine-readable Profile definitions, registry, composition rules and shared ProfileResolutionRecord contract | Schema validated; compatibility/composition evaluations NOT ASSESSED |
| §9 | Rules and decision source of truth | `references/rules-catalog.md` v1.1.0 with 18 namespaced rules and §9.2 metadata | Structure/IDs checked; independent domain review pending |
| §10, §37 | Reference loading and lifecycle | Explicit load matrix, source register, review/supersession lifecycle | Documented; no scheduled source-monitoring service |
| §11 | Execution methodology | Elicitation methods and full execution workflow, preconditions, stop conditions and outputs | Documented; behavioral execution NOT ASSESSED |
| §12, §26 | Evidence and artifact governance | Evidence standard, RequirementsBaseline and Requirement v2 source/rule/acceptance references | Contract validation performed; evidence quality on real projects NOT ASSESSED |
| §13 | Priority, impact, confidence and scoring | Factor-based decision support, MoSCoW mapping, `not_assessed` state, critical override restriction | Documented; score calibration NOT ASSESSED |
| §14–15 | Package structure and SKILL.md entry point | Entry point, references, Profiles, security, templates, tests, evaluations and docs | Structural checks PASS |
| §16 | Integration contracts | Requirement v2.0.0, RequirementsBaseline v1.0.0, existing ContextProfile/ProfileResolutionRecord and Handoff contracts; v1.0.0 Requirement preserved | Positive examples and JSON Schema validation PASS; live handoff NOT ASSESSED |
| §17 | QA and test strategy | 26 acceptance scenarios, expected-output assertions, negative and adversarial case groups | Test design documented; skill scenarios NOT RUN |
| §18 | Acceptance Gates G1–G6 | Gate status explicitly disclosed in evaluation plan and this matrix | G1/G2/G3 pending independent review; G4/G5 NOT ASSESSED; G6 NOT APPROVED |
| §19–20 | Documentation, versioning and change control | Skill SemVer 0.2.0, changelog; Requirement contract v2 MAJOR; baseline change lifecycle; v1 compatibility retained | Versioning documented; formal release authority pending |
| §22 | Definition of Done | Package QA, independent review, evaluation, Profile validation and gate evidence tracked separately | Not complete for approval |
| §27–30 | Workspace baseline, scope, authorization and validation semantics | Specification-only scope; read-only default; authorized baseline editing; separate lifecycle/verification states; safe stop on stale baseline | Procedures documented; no real workspace change/recovery test |
| §31 | Traceability and Construction QA | Need/source → requirement → decision/design/interface/data → test/validation traceability matrix | Schema/structure validated; end-to-end trace test NOT ASSESSED |
| §32 | Audit independence | Explicit no-QG-verdict boundary; requirements evidence only for QG-1 owner | Boundary documented; integrated gate consumption not tested |
| §33 | Security, trust and permissions | Threat/permission model for prompt injection, privacy, least privilege, external action and approval | Documented; independent security review NOT ASSESSED |
| §35 | Change Set lifecycle | Baseline-specific change request and impact lifecycle; ChangeSet v1.1 applies only if actual implementation assets are modified under another owner | Applicability documented; no implementation ChangeSet executed by this skill |
| §36 | Evaluation and calibration | Evaluation plan, scoring rubric, expected assertions and results placeholder | Plan authored; evaluation NOT RUN |
| §38–39 | Orchestration and observability | Handoff contract and optional operational signal schema guidance | Design only; no live runtime integration |
| §40 | Governance, adoption and conformance | Standard status accurately preserved as Proposed; skill is Draft/NOT ASSESSED/disabled | Formal conformance and release approval pending |

## Three implementation phases

1. **Phase 1 — Requirements intelligence:** discovery methods, stakeholder/authority mapping, need-vs-solution separation, taxonomy, NFR measurement and priority decision support. Delivered in `references/workflow-details.md`, `references/domain-model.md`, `references/evidence-standard.md` and `references/prioritization-model.md`.
2. **Phase 2 — Governance and contracts:** Profile registry, ownership/handoff, baseline/approval/change lifecycle, security and evidence governance; add Requirement v2 and RequirementsBaseline contracts while retaining Requirement v1. Delivered in `profiles/`, `references/`, `security/`, `contracts/` and templates.
3. **Phase 3 — Proof and calibration:** acceptance scenarios, expected output assertions, scoring rubric and evaluation plan. Test design delivered; actual skill behavior evaluation remains NOT RUN.

## Explicitly unclaimed

- No formal approval or effective date for SKL-STD-001 v1.2.0.
- No operational support claim for any candidate Profile.
- No behavioral performance, stakeholder workshop or real-project trial has been completed.
- No legal, regulatory, security or QG compliance verdict has been issued.
- No registry activation; the skill remains disabled.
