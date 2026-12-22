# Rules Catalog — UX/UI Design Engineer

**Catalog version:** `1.0.0`  
**Rule namespace:** `software-construction.ux-ui-design-engineer::`  
**Decision source of truth:** this catalog plus the pinned project standards/decisions referenced per rule.

Rules are versioned individually. Applicability must be evaluated before enforcement. Where a rule cannot be verified from available evidence, report `NOT VERIFIED` with the missing evidence; never assume compliance.

## Journey traceability

- **rule_id:** `software-construction.ux-ui-design-engineer::journey-traceability`
- **rule_version:** `1.0.0`
- **requirement_type:** `Normative`
- **applicability:** Journeys and screen flows.
- **requirement:** Every material journey and interaction must trace to an approved requirement, domain workflow or explicitly labelled design assumption.
- **verification_method:** Inspect the applicable input/output artifacts and validate against the resolved project Profile; record method, scope and result.
- **expected_outcome:** Journey-to-requirement map and source IDs.
- **evidence_requirements:** Journey-to-requirement map and source IDs.
- **limitations:** Traceability does not establish user satisfaction.
- **source_references:** See `source-register.md`; select and pin the exact source version applicable to the project.
- **change_policy:** Changes require version increment, rationale, impact analysis and review; breaking ownership/rule semantics require a major version.
- **owner_skill:** `ux-ui-design-engineer`
- **profile_constraints:** Apply only to declared/supported profiles; unresolved conflicts block.

### Interaction state completeness

- **rule_id:** `software-construction.ux-ui-design-engineer::state-completeness`
- **rule_version:** `1.0.0`
- **requirement_type:** `Normative`
- **applicability:** Interactive screens/forms/async operations.
- **requirement:** Every material interactive flow must specify applicable loading, empty, success, error, validation, permission, offline and recovery states.
- **verification_method:** Inspect the applicable input/output artifacts and validate against the resolved project Profile; record method, scope and result.
- **expected_outcome:** State matrix, transitions and expected outcomes.
- **evidence_requirements:** State matrix, transitions and expected outcomes.
- **limitations:** Specification does not prove runtime rendering.
- **source_references:** See `source-register.md`; select and pin the exact source version applicable to the project.
- **change_policy:** Changes require version increment, rationale, impact analysis and review; breaking ownership/rule semantics require a major version.
- **owner_skill:** `ux-ui-design-engineer`
- **profile_constraints:** Apply only to declared/supported profiles; unresolved conflicts block.

### Information architecture coherence

- **rule_id:** `software-construction.ux-ui-design-engineer::ia-coherence`
- **rule_version:** `1.0.0`
- **requirement_type:** `Best Practice`
- **applicability:** Navigation and information hierarchy.
- **requirement:** Navigation, labels and content grouping must align with user tasks and approved domain language.
- **verification_method:** Inspect the applicable input/output artifacts and validate against the resolved project Profile; record method, scope and result.
- **expected_outcome:** Sitemap, navigation model, glossary refs.
- **evidence_requirements:** Sitemap, navigation model, glossary refs.
- **limitations:** Usability still needs user validation.
- **source_references:** See `source-register.md`; select and pin the exact source version applicable to the project.
- **change_policy:** Changes require version increment, rationale, impact analysis and review; breaking ownership/rule semantics require a major version.
- **owner_skill:** `ux-ui-design-engineer`
- **profile_constraints:** Apply only to declared/supported profiles; unresolved conflicts block.

### Design-system reuse

- **rule_id:** `software-construction.ux-ui-design-engineer::design-system-governance`
- **rule_version:** `1.0.0`
- **requirement_type:** `Normative`
- **applicability:** Existing design system.
- **requirement:** Reuse approved tokens/patterns; document deviations, new patterns, ownership and intended scope.
- **verification_method:** Inspect the applicable input/output artifacts and validate against the resolved project Profile; record method, scope and result.
- **expected_outcome:** Token/component mapping and deviation log.
- **evidence_requirements:** Token/component mapping and deviation log.
- **limitations:** Does not implement UI components.
- **source_references:** See `source-register.md`; select and pin the exact source version applicable to the project.
- **change_policy:** Changes require version increment, rationale, impact analysis and review; breaking ownership/rule semantics require a major version.
- **owner_skill:** `ux-ui-design-engineer`
- **profile_constraints:** Apply only to declared/supported profiles; unresolved conflicts block.

### Accessibility by design

- **rule_id:** `software-construction.ux-ui-design-engineer::accessibility-by-design`
- **rule_version:** `1.0.0`
- **requirement_type:** `Normative`
- **applicability:** Accessibility in scope.
- **requirement:** Accessibility needs must be specified as design constraints and testable handoff criteria, not deferred entirely to implementation.
- **verification_method:** Inspect the applicable input/output artifacts and validate against the resolved project Profile; record method, scope and result.
- **expected_outcome:** Mapped success criteria and keyboard/focus/contrast notes.
- **evidence_requirements:** Mapped success criteria and keyboard/focus/contrast notes.
- **limitations:** Design review is not conformance certification.
- **source_references:** See `source-register.md`; select and pin the exact source version applicable to the project.
- **change_policy:** Changes require version increment, rationale, impact analysis and review; breaking ownership/rule semantics require a major version.
- **owner_skill:** `ux-ui-design-engineer`
- **profile_constraints:** Apply only to declared/supported profiles; unresolved conflicts block.

### Responsive/adaptive behavior

- **rule_id:** `software-construction.ux-ui-design-engineer::responsive-behavior`
- **rule_version:** `1.0.0`
- **requirement_type:** `Best Practice`
- **applicability:** Multi-device or adaptive products.
- **requirement:** Define layout and interaction behavior across declared device/viewport classes.
- **verification_method:** Inspect the applicable input/output artifacts and validate against the resolved project Profile; record method, scope and result.
- **expected_outcome:** Viewport matrix and component behavior notes.
- **evidence_requirements:** Viewport matrix and component behavior notes.
- **limitations:** No actual device validation unless executed.
- **source_references:** See `source-register.md`; select and pin the exact source version applicable to the project.
- **change_policy:** Changes require version increment, rationale, impact analysis and review; breaking ownership/rule semantics require a major version.
- **owner_skill:** `ux-ui-design-engineer`
- **profile_constraints:** Apply only to declared/supported profiles; unresolved conflicts block.

### Localization and bidirectional layout

- **rule_id:** `software-construction.ux-ui-design-engineer::localization-rtl`
- **rule_version:** `1.0.0`
- **requirement_type:** `Normative`
- **applicability:** Multilingual/RTL scope.
- **requirement:** Account for text expansion, locale formats, bidirectional content and RTL/LTR without hard-coded language assumptions.
- **verification_method:** Inspect the applicable input/output artifacts and validate against the resolved project Profile; record method, scope and result.
- **expected_outcome:** Locale matrix and RTL cases.
- **evidence_requirements:** Locale matrix and RTL cases.
- **limitations:** Translation quality needs qualified review.
- **source_references:** See `source-register.md`; select and pin the exact source version applicable to the project.
- **change_policy:** Changes require version increment, rationale, impact analysis and review; breaking ownership/rule semantics require a major version.
- **owner_skill:** `ux-ui-design-engineer`
- **profile_constraints:** Apply only to declared/supported profiles; unresolved conflicts block.

### Research provenance and privacy

- **rule_id:** `software-construction.ux-ui-design-engineer::research-provenance`
- **rule_version:** `1.0.0`
- **requirement_type:** `Normative`
- **applicability:** User research/analytics inputs.
- **requirement:** Research synthesis must preserve source provenance, authorization and data minimization.
- **verification_method:** Inspect the applicable input/output artifacts and validate against the resolved project Profile; record method, scope and result.
- **expected_outcome:** Source register and redaction/consent status.
- **evidence_requirements:** Source register and redaction/consent status.
- **limitations:** No ethics approval implied.
- **source_references:** See `source-register.md`; select and pin the exact source version applicable to the project.
- **change_policy:** Changes require version increment, rationale, impact analysis and review; breaking ownership/rule semantics require a major version.
- **owner_skill:** `ux-ui-design-engineer`
- **profile_constraints:** Apply only to declared/supported profiles; unresolved conflicts block.

### Frontend handoff completeness

- **rule_id:** `software-construction.ux-ui-design-engineer::handoff-completeness`
- **rule_version:** `1.0.0`
- **requirement_type:** `Normative`
- **applicability:** Frontend transfer.
- **requirement:** Handoff must describe component intent, states, tokens, responsive rules, accessibility, assets and unresolved decisions.
- **verification_method:** Inspect the applicable input/output artifacts and validate against the resolved project Profile; record method, scope and result.
- **expected_outcome:** Handoff checklist and artifact refs.
- **evidence_requirements:** Handoff checklist and artifact refs.
- **limitations:** Does not prove implementation fidelity.
- **source_references:** See `source-register.md`; select and pin the exact source version applicable to the project.
- **change_policy:** Changes require version increment, rationale, impact analysis and review; breaking ownership/rule semantics require a major version.
- **owner_skill:** `ux-ui-design-engineer`
- **profile_constraints:** Apply only to declared/supported profiles; unresolved conflicts block.

### Design verification honesty

- **rule_id:** `software-construction.ux-ui-design-engineer::verification-honesty`
- **rule_version:** `1.0.0`
- **requirement_type:** `Normative`
- **applicability:** Always.
- **requirement:** Separate designed, reviewed, prototyped, user-tested and implementation-verified states.
- **verification_method:** Inspect the applicable input/output artifacts and validate against the resolved project Profile; record method, scope and result.
- **expected_outcome:** Review/test records and limitations.
- **evidence_requirements:** Review/test records and limitations.
- **limitations:** No user test means usability is unassessed.
- **source_references:** See `source-register.md`; select and pin the exact source version applicable to the project.
- **change_policy:** Changes require version increment, rationale, impact analysis and review; breaking ownership/rule semantics require a major version.
- **owner_skill:** `ux-ui-design-engineer`
- **profile_constraints:** Apply only to declared/supported profiles; unresolved conflicts block.

## P1-03 Normalization Footer

- Canonical required rule fields (v1.2.0): rule_id, rule_version, requirement_type, requirement, applicability, verification_method, evidence_requirements, expected_outcome, limitations, owner_skill, profile_constraints, change_policy.
- Legacy field names may remain for readability but MUST map to the canonical fields above.
- Source of truth: this catalog + referenced standards/contracts. No rule may weaken binding security/legal/contractual constraints.
