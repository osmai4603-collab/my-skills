# Rules Catalog — UX/UI Design Engineer

**Catalog version:** `1.0.0`  
**Rule namespace:** `software-construction.ux-ui-design-engineer::`  
**Decision source of truth:** this catalog plus the pinned project standards/decisions referenced per rule.

Rules are versioned individually. Applicability must be evaluated before enforcement. Where a rule cannot be verified from available evidence, report `NOT VERIFIED` with the missing evidence; never assume compliance.

### Journey traceability

- **rule_id:** `software-construction.ux-ui-design-engineer::journey-traceability`
- **rule_version:** `1.0.0`
- **type:** `Normative`
- **applicability:** Journeys and screen flows.
- **requirement:** Every material journey and interaction must trace to an approved requirement, domain workflow or explicitly labelled design assumption.
- **verification:** Inspect the applicable input/output artifacts and validate against the resolved project Profile; record method, scope and result.
- **expected_outcome:** Journey-to-requirement map and source IDs.
- **evidence:** Journey-to-requirement map and source IDs.
- **limitations:** Traceability does not establish user satisfaction.
- **source:** See `source-register.md`; select and pin the exact source version applicable to the project.
- **change_policy:** Changes require version increment, rationale, impact analysis and review; breaking ownership/rule semantics require a major version.

### Interaction state completeness

- **rule_id:** `software-construction.ux-ui-design-engineer::state-completeness`
- **rule_version:** `1.0.0`
- **type:** `Normative`
- **applicability:** Interactive screens/forms/async operations.
- **requirement:** Every material interactive flow must specify applicable loading, empty, success, error, validation, permission, offline and recovery states.
- **verification:** Inspect the applicable input/output artifacts and validate against the resolved project Profile; record method, scope and result.
- **expected_outcome:** State matrix, transitions and expected outcomes.
- **evidence:** State matrix, transitions and expected outcomes.
- **limitations:** Specification does not prove runtime rendering.
- **source:** See `source-register.md`; select and pin the exact source version applicable to the project.
- **change_policy:** Changes require version increment, rationale, impact analysis and review; breaking ownership/rule semantics require a major version.

### Information architecture coherence

- **rule_id:** `software-construction.ux-ui-design-engineer::ia-coherence`
- **rule_version:** `1.0.0`
- **type:** `Best Practice`
- **applicability:** Navigation and information hierarchy.
- **requirement:** Navigation, labels and content grouping must align with user tasks and approved domain language.
- **verification:** Inspect the applicable input/output artifacts and validate against the resolved project Profile; record method, scope and result.
- **expected_outcome:** Sitemap, navigation model, glossary refs.
- **evidence:** Sitemap, navigation model, glossary refs.
- **limitations:** Usability still needs user validation.
- **source:** See `source-register.md`; select and pin the exact source version applicable to the project.
- **change_policy:** Changes require version increment, rationale, impact analysis and review; breaking ownership/rule semantics require a major version.

### Design-system reuse

- **rule_id:** `software-construction.ux-ui-design-engineer::design-system-governance`
- **rule_version:** `1.0.0`
- **type:** `Normative`
- **applicability:** Existing design system.
- **requirement:** Reuse approved tokens/patterns; document deviations, new patterns, ownership and intended scope.
- **verification:** Inspect the applicable input/output artifacts and validate against the resolved project Profile; record method, scope and result.
- **expected_outcome:** Token/component mapping and deviation log.
- **evidence:** Token/component mapping and deviation log.
- **limitations:** Does not implement UI components.
- **source:** See `source-register.md`; select and pin the exact source version applicable to the project.
- **change_policy:** Changes require version increment, rationale, impact analysis and review; breaking ownership/rule semantics require a major version.

### Accessibility by design

- **rule_id:** `software-construction.ux-ui-design-engineer::accessibility-by-design`
- **rule_version:** `1.0.0`
- **type:** `Normative`
- **applicability:** Accessibility in scope.
- **requirement:** Accessibility needs must be specified as design constraints and testable handoff criteria, not deferred entirely to implementation.
- **verification:** Inspect the applicable input/output artifacts and validate against the resolved project Profile; record method, scope and result.
- **expected_outcome:** Mapped success criteria and keyboard/focus/contrast notes.
- **evidence:** Mapped success criteria and keyboard/focus/contrast notes.
- **limitations:** Design review is not conformance certification.
- **source:** See `source-register.md`; select and pin the exact source version applicable to the project.
- **change_policy:** Changes require version increment, rationale, impact analysis and review; breaking ownership/rule semantics require a major version.

### Responsive/adaptive behavior

- **rule_id:** `software-construction.ux-ui-design-engineer::responsive-behavior`
- **rule_version:** `1.0.0`
- **type:** `Best Practice`
- **applicability:** Multi-device or adaptive products.
- **requirement:** Define layout and interaction behavior across declared device/viewport classes.
- **verification:** Inspect the applicable input/output artifacts and validate against the resolved project Profile; record method, scope and result.
- **expected_outcome:** Viewport matrix and component behavior notes.
- **evidence:** Viewport matrix and component behavior notes.
- **limitations:** No actual device validation unless executed.
- **source:** See `source-register.md`; select and pin the exact source version applicable to the project.
- **change_policy:** Changes require version increment, rationale, impact analysis and review; breaking ownership/rule semantics require a major version.

### Localization and bidirectional layout

- **rule_id:** `software-construction.ux-ui-design-engineer::localization-rtl`
- **rule_version:** `1.0.0`
- **type:** `Normative`
- **applicability:** Multilingual/RTL scope.
- **requirement:** Account for text expansion, locale formats, bidirectional content and RTL/LTR without hard-coded language assumptions.
- **verification:** Inspect the applicable input/output artifacts and validate against the resolved project Profile; record method, scope and result.
- **expected_outcome:** Locale matrix and RTL cases.
- **evidence:** Locale matrix and RTL cases.
- **limitations:** Translation quality needs qualified review.
- **source:** See `source-register.md`; select and pin the exact source version applicable to the project.
- **change_policy:** Changes require version increment, rationale, impact analysis and review; breaking ownership/rule semantics require a major version.

### Research provenance and privacy

- **rule_id:** `software-construction.ux-ui-design-engineer::research-provenance`
- **rule_version:** `1.0.0`
- **type:** `Normative`
- **applicability:** User research/analytics inputs.
- **requirement:** Research synthesis must preserve source provenance, authorization and data minimization.
- **verification:** Inspect the applicable input/output artifacts and validate against the resolved project Profile; record method, scope and result.
- **expected_outcome:** Source register and redaction/consent status.
- **evidence:** Source register and redaction/consent status.
- **limitations:** No ethics approval implied.
- **source:** See `source-register.md`; select and pin the exact source version applicable to the project.
- **change_policy:** Changes require version increment, rationale, impact analysis and review; breaking ownership/rule semantics require a major version.

### Frontend handoff completeness

- **rule_id:** `software-construction.ux-ui-design-engineer::handoff-completeness`
- **rule_version:** `1.0.0`
- **type:** `Normative`
- **applicability:** Frontend transfer.
- **requirement:** Handoff must describe component intent, states, tokens, responsive rules, accessibility, assets and unresolved decisions.
- **verification:** Inspect the applicable input/output artifacts and validate against the resolved project Profile; record method, scope and result.
- **expected_outcome:** Handoff checklist and artifact refs.
- **evidence:** Handoff checklist and artifact refs.
- **limitations:** Does not prove implementation fidelity.
- **source:** See `source-register.md`; select and pin the exact source version applicable to the project.
- **change_policy:** Changes require version increment, rationale, impact analysis and review; breaking ownership/rule semantics require a major version.

### Design verification honesty

- **rule_id:** `software-construction.ux-ui-design-engineer::verification-honesty`
- **rule_version:** `1.0.0`
- **type:** `Normative`
- **applicability:** Always.
- **requirement:** Separate designed, reviewed, prototyped, user-tested and implementation-verified states.
- **verification:** Inspect the applicable input/output artifacts and validate against the resolved project Profile; record method, scope and result.
- **expected_outcome:** Review/test records and limitations.
- **evidence:** Review/test records and limitations.
- **limitations:** No user test means usability is unassessed.
- **source:** See `source-register.md`; select and pin the exact source version applicable to the project.
- **change_policy:** Changes require version increment, rationale, impact analysis and review; breaking ownership/rule semantics require a major version.
