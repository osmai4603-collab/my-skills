# Requirements Rules Catalog

**Owner:** `software-construction.system-requirements-engineer`  
**Catalog version:** `1.1.0` · **Status:** Draft — Not Approved  
**Source of truth:** This file. Rule IDs are stable within the skill namespace. `Normative` means mandatory within this skill's own specification; it does not claim that an external law or standard is being imposed.

Each rule record includes the SKL-STD-001 v1.2.0 §9.2 minimum fields. Verification means checking the requirement artifact/process, not independently certifying the deployed system.

- **rule_id:** `software-construction.system-requirements-engineer::REQ-001`
  - **name:** Source traceability
  - **description:** Maintain provenance for each requirement.
  - **requirement_type:** `Normative`
  - **requirement:** Every Requirement v2 record MUST include at least one source reference, or be held as an explicitly labelled discovery candidate outside the approved baseline.
  - **applicability:** All requirements and baseline changes.
  - **verification_method:** Contract validation plus RTM review against the source/evidence register.
  - **evidence_requirements:** Source ID, origin/owner role, date/version, method and supporting excerpt/observation.
  - **expected_outcome:** No approved requirement is orphaned from its source or decision basis.
  - **limitations:** A source link does not prove that the source is authoritative or current.
  - **owner_skill:** `software-construction.system-requirements-engineer`
  - **rule_version:** `1.0.0`
  - **profile_constraints:** All Profiles.
  - **change_policy:** Adding or changing a source link requires impact review of dependent requirements.

- **rule_id:** `software-construction.system-requirements-engineer::REQ-002`
  - **name:** Atomic requirement
  - **description:** Keep a single independently reviewable obligation per record.
  - **requirement_type:** `Normative`
  - **requirement:** A requirement MUST NOT combine independent actors, outcomes or conditions that can be accepted/rejected separately.
  - **applicability:** All requirement kinds.
  - **verification_method:** Manual decomposition review and independent reviewer sampling.
  - **evidence_requirements:** Requirement statement, actor/outcome/condition analysis and split rationale when applicable.
  - **expected_outcome:** Each record represents one obligation with one coherent acceptance decision.
  - **limitations:** Some tightly coupled conditions may remain in one requirement if they form one indivisible outcome.
  - **owner_skill:** `software-construction.system-requirements-engineer`
  - **rule_version:** `1.0.0`
  - **profile_constraints:** All Profiles.
  - **change_policy:** `Version rule/catalog changes, assess affected requirement records and rerun relevant acceptance/evaluation cases; retain historical rule versions.`

- **rule_id:** `software-construction.system-requirements-engineer::REQ-003`
  - **name:** Unambiguous statement
  - **description:** Define actor, trigger, condition, response and terminology clearly.
  - **requirement_type:** `Normative`
  - **requirement:** Avoid undefined terms such as fast, user-friendly, secure, seamless or appropriate unless they are defined by referenced glossary/measure/decision.
  - **applicability:** All requirements.
  - **verification_method:** Ambiguity checklist and stakeholder paraphrase review.
  - **evidence_requirements:** Statement, glossary and review notes for material terms.
  - **expected_outcome:** A reviewer can interpret the obligation consistently without analyst explanation.
  - **limitations:** Natural language cannot eliminate every interpretive difference; high-impact terms may need formal models.
  - **owner_skill:** `software-construction.system-requirements-engineer`
  - **rule_version:** `1.0.0`
  - **profile_constraints:** `All Profiles unless a narrower constraint is explicitly stated.`
  - **change_policy:** `Version rule/catalog changes, assess affected requirement records and rerun relevant acceptance/evaluation cases; retain historical rule versions.`

- **rule_id:** `software-construction.system-requirements-engineer::REQ-004`
  - **name:** Verifiability
  - **description:** Define how each requirement will be checked.
  - **requirement_type:** `Normative`
  - **requirement:** Every requirement MUST include at least one observable acceptance criterion and a verification method, or remain blocked from approval with the missing method documented.
  - **applicability:** All Requirement v2 records.
  - **verification_method:** Schema validation and semantic review of criterion observability.
  - **evidence_requirements:** Given/When/Then or measurable target, method, test/inspection/analysis/measurement reference as available.
  - **expected_outcome:** Acceptance can be determined from observable evidence.
  - **limitations:** A criterion does not prove that its test was executed or passed.
  - **owner_skill:** `software-construction.system-requirements-engineer`
  - **rule_version:** `1.0.0`
  - **profile_constraints:** `All Profiles unless a narrower constraint is explicitly stated.`
  - **change_policy:** `Version rule/catalog changes, assess affected requirement records and rerun relevant acceptance/evaluation cases; retain historical rule versions.`

- **rule_id:** `software-construction.system-requirements-engineer::REQ-005`
  - **name:** Quality target measurability
  - **description:** Make non-functional requirements measurable and contextual.
  - **requirement_type:** `Normative`
  - **requirement:** Each `non_functional` requirement MUST state metric, target, conditions and measurement method; do not invent missing values.
  - **applicability:** `kind=non_functional`.
  - **verification_method:** Schema conditional validation and NFR semantic review.
  - **evidence_requirements:** Quality target record, workload/context basis, owner or open question for unknown target.
  - **expected_outcome:** Quality intent is measurable or explicitly blocked pending a target decision.
  - **limitations:** Measurement feasibility and final thresholds may require architecture, operations or test specialists.
  - **owner_skill:** `software-construction.system-requirements-engineer`
  - **rule_version:** `1.0.0`
  - **profile_constraints:** Scale, environment, assurance and workload Profiles may add context-specific measures.
  - **change_policy:** `Version rule/catalog changes, assess affected requirement records and rerun relevant acceptance/evaluation cases; retain historical rule versions.`

- **rule_id:** `software-construction.system-requirements-engineer::REQ-006`
  - **name:** No silent assumptions
  - **description:** Preserve uncertainty instead of converting guesses into requirements.
  - **requirement_type:** `Normative`
  - **requirement:** Assumptions, unknowns, conflicts and analyst inferences MUST be explicitly labelled and assigned an owner/impact.
  - **applicability:** All discovery and analysis.
  - **verification_method:** Baseline register review and sample source-to-statement audit.
  - **evidence_requirements:** Assumption/open-question IDs, owner role, impact and resolution status.
  - **expected_outcome:** Unverified claims are distinguishable from confirmed needs and decisions.
  - **limitations:** An explicit assumption can still be wrong; validation remains necessary.
  - **owner_skill:** `software-construction.system-requirements-engineer`
  - **rule_version:** `1.0.0`
  - **profile_constraints:** `All Profiles unless a narrower constraint is explicitly stated.`
  - **change_policy:** `Version rule/catalog changes, assess affected requirement records and rerun relevant acceptance/evaluation cases; retain historical rule versions.`

- **rule_id:** `software-construction.system-requirements-engineer::REQ-007`
  - **name:** Separate need from solution
  - **description:** Prevent premature design decisions from masquerading as user need.
  - **requirement_type:** `Best Practice`
  - **requirement:** Record the underlying outcome separately from a proposed implementation; preserve a solution constraint only when its authority and rationale are confirmed.
  - **applicability:** All elicitation methods.
  - **verification_method:** Need/solution review and stakeholder read-back.
  - **evidence_requirements:** Original request, interpreted need, solution proposal and decision owner where needed.
  - **expected_outcome:** Requirements state what/why; design artifacts state how.
  - **limitations:** A legitimate contractual or technical constraint may prescribe a solution; verify its authority.
  - **owner_skill:** `software-construction.system-requirements-engineer`
  - **rule_version:** `1.0.0`
  - **profile_constraints:** `All Profiles unless a narrower constraint is explicitly stated.`
  - **change_policy:** `Version rule/catalog changes, assess affected requirement records and rerun relevant acceptance/evaluation cases; retain historical rule versions.`

- **rule_id:** `software-construction.system-requirements-engineer::REQ-008`
  - **name:** Stakeholder and authority traceability
  - **description:** Identify whose need is represented and who can decide.
  - **requirement_type:** `Normative`
  - **requirement:** Material business requirements, conflicts and priorities MUST identify an owner role or be marked unresolved.
  - **applicability:** All baselines.
  - **verification_method:** Stakeholder register and decision-log review.
  - **evidence_requirements:** Stakeholder role, interest, authority level and decision record.
  - **expected_outcome:** No inferred approval or unowned policy decision.
  - **limitations:** A role record does not authenticate the real-world identity of the approver.
  - **owner_skill:** `software-construction.system-requirements-engineer`
  - **rule_version:** `1.0.0`
  - **profile_constraints:** `All Profiles unless a narrower constraint is explicitly stated.`
  - **change_policy:** `Version rule/catalog changes, assess affected requirement records and rerun relevant acceptance/evaluation cases; retain historical rule versions.`

- **rule_id:** `software-construction.system-requirements-engineer::REQ-009`
  - **name:** Conflict transparency
  - **description:** Preserve competing interpretations until authorized resolution.
  - **requirement_type:** `Normative`
  - **requirement:** Conflicting requirements MUST be recorded with affected IDs, sources, impact and decision owner; do not select a winner without authority.
  - **applicability:** Conflicting stakeholder, policy, interface or quality needs.
  - **verification_method:** Conflict register review and adversarial scenario testing.
  - **evidence_requirements:** Conflict description, both source references, impact and decision outcome/status.
  - **expected_outcome:** Conflicts are resolved by an authorized decision or remain visibly open.
  - **limitations:** The skill can identify but cannot adjudicate business policy.
  - **owner_skill:** `software-construction.system-requirements-engineer`
  - **rule_version:** `1.0.0`
  - **profile_constraints:** `All Profiles unless a narrower constraint is explicitly stated.`
  - **change_policy:** `Version rule/catalog changes, assess affected requirement records and rerun relevant acceptance/evaluation cases; retain historical rule versions.`

- **rule_id:** `software-construction.system-requirements-engineer::REQ-010`
  - **name:** Priority decision governance
  - **description:** Make priority rationale explainable and authority-bound.
  - **requirement_type:** `Normative`
  - **requirement:** Priority recommendations MUST state factor basis/rationale; `critical` MUST have explicit authorized justification and MUST NOT be assigned by score alone.
  - **applicability:** When priority is set or changed.
  - **verification_method:** Prioritization record and approval-log review.
  - **evidence_requirements:** Factor ratings where used, evidence, proposed priority, decision owner and decision record.
  - **expected_outcome:** Priority is defensible and approval state is explicit.
  - **limitations:** Weighted scores are decision aids and may not capture all project policy.
  - **owner_skill:** `software-construction.system-requirements-engineer`
  - **rule_version:** `1.0.0`
  - **profile_constraints:** `All Profiles unless a narrower constraint is explicitly stated.`
  - **change_policy:** `Version rule/catalog changes, assess affected requirement records and rerun relevant acceptance/evaluation cases; retain historical rule versions.`

- **rule_id:** `software-construction.system-requirements-engineer::REQ-011`
  - **name:** Acceptance and negative-path coverage
  - **description:** Cover observable success and materially relevant failure/boundary cases.
  - **requirement_type:** `Best Practice`
  - **requirement:** Acceptance criteria SHOULD include negative, boundary, exception, duplicate, invalid and failure behaviors when they affect the requirement.
  - **applicability:** Functional, integration, business-rule and relevant NFRs.
  - **verification_method:** Scenario coverage review.
  - **evidence_requirements:** Positive, negative and boundary scenario links with applicability note.
  - **expected_outcome:** Material failure behavior is not left implicit.
  - **limitations:** Not every edge case needs a separate criterion; risk and impact guide selection.
  - **owner_skill:** `software-construction.system-requirements-engineer`
  - **rule_version:** `1.0.0`
  - **profile_constraints:** `All Profiles unless a narrower constraint is explicitly stated.`
  - **change_policy:** `Version rule/catalog changes, assess affected requirement records and rerun relevant acceptance/evaluation cases; retain historical rule versions.`

- **rule_id:** `software-construction.system-requirements-engineer::REQ-012`
  - **name:** Bidirectional traceability
  - **description:** Preserve linkage from stakeholder need through downstream verification.
  - **requirement_type:** `Normative`
  - **requirement:** The RTM MUST expose missing/orphan links and support forward and backward navigation from source/need to requirement and downstream design/test evidence.
  - **applicability:** All baselines; downstream links may be pending before design/test artifacts exist.
  - **verification_method:** RTM integrity check and orphan-link review.
  - **evidence_requirements:** Stable IDs/versions, link type, status and reason for gaps/not-applicable items.
  - **expected_outcome:** Each baseline requirement is grounded and downstream coverage gaps are visible.
  - **limitations:** A traceability link does not prove correctness or sufficient test depth.
  - **owner_skill:** `software-construction.system-requirements-engineer`
  - **rule_version:** `1.0.0`
  - **profile_constraints:** `All Profiles unless a narrower constraint is explicitly stated.`
  - **change_policy:** `Version rule/catalog changes, assess affected requirement records and rerun relevant acceptance/evaluation cases; retain historical rule versions.`

- **rule_id:** `software-construction.system-requirements-engineer::REQ-013`
  - **name:** Stable IDs and revision history
  - **description:** Preserve requirement identity over controlled changes.
  - **requirement_type:** `Normative`
  - **requirement:** Continuing obligations retain their IDs with revision increments; retired IDs are never reused; materially different obligations receive new IDs.
  - **applicability:** Brownfield, targeted change and baseline evolution.
  - **verification_method:** Baseline diff and ID lifecycle audit.
  - **evidence_requirements:** Prior/new baseline, revision, supersession links and change rationale.
  - **expected_outcome:** Historical traceability remains intact.
  - **limitations:** Identity decisions require semantic review; text similarity alone is insufficient.
  - **owner_skill:** `software-construction.system-requirements-engineer`
  - **rule_version:** `1.0.0`
  - **profile_constraints:** `All Profiles unless a narrower constraint is explicitly stated.`
  - **change_policy:** `Version rule/catalog changes, assess affected requirement records and rerun relevant acceptance/evaluation cases; retain historical rule versions.`

- **rule_id:** `software-construction.system-requirements-engineer::REQ-014`
  - **name:** Baseline approval integrity
  - **description:** Distinguish draft, reviewed, approved and baselined states.
  - **requirement_type:** `Normative`
  - **requirement:** A baseline/requirement MUST NOT be labelled approved without an approval record tied to the exact ID, version and scope.
  - **applicability:** All baseline approvals.
  - **verification_method:** Schema conditional rules and approval-reference inspection.
  - **evidence_requirements:** Approver role, decision, decision date, scope/version and evidence reference.
  - **expected_outcome:** Approval claims are auditable and not inferred.
  - **limitations:** Schema validity cannot authenticate the approver.
  - **owner_skill:** `software-construction.system-requirements-engineer`
  - **rule_version:** `1.0.0`
  - **profile_constraints:** `All Profiles unless a narrower constraint is explicitly stated.`
  - **change_policy:** `Version rule/catalog changes, assess affected requirement records and rerun relevant acceptance/evaluation cases; retain historical rule versions.`

- **rule_id:** `software-construction.system-requirements-engineer::REQ-015`
  - **name:** Change impact before baseline update
  - **description:** Assess downstream effects before changing an approved baseline.
  - **requirement_type:** `Normative`
  - **requirement:** Material changes MUST record impact on linked requirements, decisions, models, architecture, interfaces, data, security, UX, tests, operations and migration as applicable.
  - **applicability:** Changes to an existing baseline.
  - **verification_method:** Change request and RTM impact review.
  - **evidence_requirements:** Before/after references, affected IDs, impact status and approval.
  - **expected_outcome:** Affected downstream artifacts and unresolved gaps are explicit before baseline publication.
  - **limitations:** Impact depends on downstream traceability quality and may require specialist review.
  - **owner_skill:** `software-construction.system-requirements-engineer`
  - **rule_version:** `1.0.0`
  - **profile_constraints:** `All Profiles unless a narrower constraint is explicitly stated.`
  - **change_policy:** `Version rule/catalog changes, assess affected requirement records and rerun relevant acceptance/evaluation cases; retain historical rule versions.`

- **rule_id:** `software-construction.system-requirements-engineer::REQ-016`
  - **name:** Profile applicability and conflict handling
  - **description:** Apply only Profiles with explicit context and conflict rules.
  - **requirement_type:** `Normative`
  - **requirement:** Selected Profile IDs/versions and selection source MUST be recorded; unresolved material conflicts block affected decisions.
  - **applicability:** When Profiles are selected.
  - **verification_method:** ProfileResolutionRecord validation and scenario review.
  - **evidence_requirements:** Selected profiles, versions, dimensions, selection source, composition effects, conflict and resolution.
  - **expected_outcome:** Context-dependent rules are applied transparently without silent overrides.
  - **limitations:** Current candidate Profiles are not operationally validated.
  - **owner_skill:** `software-construction.system-requirements-engineer`
  - **rule_version:** `1.0.0`
  - **profile_constraints:** `All Profiles unless a narrower constraint is explicitly stated.`
  - **change_policy:** `Version rule/catalog changes, assess affected requirement records and rerun relevant acceptance/evaluation cases; retain historical rule versions.`

- **rule_id:** `software-construction.system-requirements-engineer::REQ-017`
  - **name:** Privacy and evidence minimization
  - **description:** Limit collection and exposure of sensitive evidence.
  - **requirement_type:** `Normative`
  - **requirement:** Collect only evidence necessary for requirements work; redact personal/confidential data and never include secrets in requirements artifacts or fixtures.
  - **applicability:** All evidence and project contexts.
  - **verification_method:** Evidence sample review and security checklist.
  - **evidence_requirements:** Data category, redaction status, access authority and evidence retention rule where applicable.
  - **expected_outcome:** Outputs contain only proportionate, authorized and appropriately redacted evidence.
  - **limitations:** Legal retention and privacy obligations must be confirmed by the responsible jurisdictional owner.
  - **owner_skill:** `software-construction.system-requirements-engineer`
  - **rule_version:** `1.0.0`
  - **profile_constraints:** `All Profiles unless a narrower constraint is explicitly stated.`
  - **change_policy:** `Version rule/catalog changes, assess affected requirement records and rerun relevant acceptance/evaluation cases; retain historical rule versions.`

- **rule_id:** `software-construction.system-requirements-engineer::REQ-018`
  - **name:** Honest verification and capability claims
  - **description:** Prevent conflation of specification, implementation and verification.
  - **requirement_type:** `Normative`
  - **requirement:** Report only checks actually performed; distinguish requirement approval, implementation and verification; do not claim real-workspace capability from templates or schemas.
  - **applicability:** All outputs and release reports.
  - **verification_method:** Compare status claims with evidence and evaluation records.
  - **evidence_requirements:** Executed test/measurement result, method, scope, version and reviewer where applicable.
  - **expected_outcome:** Completion and capability statements match available evidence.
  - **limitations:** A bounded evaluation does not prove universal correctness.
  - **owner_skill:** `software-construction.system-requirements-engineer`
  - **rule_version:** `1.0.0`
  - **profile_constraints:** `All Profiles unless a narrower constraint is explicitly stated.`
  - **change_policy:** `Version rule/catalog changes, assess affected requirement records and rerun relevant acceptance/evaluation cases; retain historical rule versions.`

## Rule nature and interpretation

- `Normative`: mandatory requirement of this skill specification.
- `Best Practice`: recommended engineering approach; deviations require rationale when material.
- `Recommendation`: optional suggestion, not a compliance failure by itself.
- `Project-Specific Rule`: becomes applicable only when recorded and approved in project context.

These rules are not replacements for QG-1 (`FN-*`) or for legal/industry standards. QG verdicts remain with the designated gate owner.

## P1-03 Normalization Footer

- Canonical required rule fields (v1.2.0): rule_id, rule_version, requirement_type, requirement, applicability, verification_method, evidence_requirements, expected_outcome, limitations, owner_skill, profile_constraints, change_policy.
- Legacy field names may remain for readability but MUST map to the canonical fields above.
- Source of truth: this catalog + referenced standards/contracts. No rule may weaken binding security/legal/contractual constraints.
