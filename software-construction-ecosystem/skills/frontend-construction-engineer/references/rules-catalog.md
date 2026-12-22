# Rules Catalog — Frontend Construction Engineer

Skill: `software-construction.frontend-construction-engineer` · Version: `0.1.0` · Source of truth for skill-specific rules.

Each rule carries an ID, version, requirement type, applicability, expected outcome, verification method, evidence expectations, limitations and change policy. The rule set is a project-independent baseline; project-specific policy may add constraints but must not weaken binding legal/security/contractual requirements.

## software-construction.frontend-construction-engineer::design-authority — Design authority

- **rule_id:** `software-construction.frontend-construction-engineer::design-authority`
- **rule_version:** `1.0.0`
- **requirement_type:** `Normative / Project Rule`
- **requirement:** UI implementation MUST trace to approved UX/UI specification or explicitly recorded assumptions; do not silently invent material user journeys.
- **applicability:** Applies when the skill handles this concern; select by project scope and resolved Profiles.
- **verification_method:** Inspect source artifacts and output; compare to relevant upstream contract; run schema/tool checks where applicable; record any unverified layer.
- **evidence_requirements:** Rule ID, affected artifact/location, source refs, decision/requirement refs, method, tool/version if used, outcome and limitations.
- **expected_outcome:** Rule is satisfied, not applicable with reason, or recorded as unresolved/blocked; no silent assumption.
- **limitations:** This rule does not prove system-wide correctness or independent quality-gate acceptance.
- **owner_skill:** `software-construction.frontend-construction-engineer`
- **profile_constraints:** Apply only to supported/explicitly resolved Profiles; conflicting Profiles block automatic resolution.
- **change_policy:** Rule semantics change only through versioned impact analysis and compatibility review.

## software-construction.frontend-construction-engineer::architecture-boundaries — Architecture boundaries

- **rule_id:** `software-construction.frontend-construction-engineer::architecture-boundaries`
- **rule_version:** `1.0.0`
- **requirement_type:** `Normative`
- **requirement:** Components, routes and data flow MUST follow approved frontend architecture and module boundaries.
- **applicability:** Applies when the skill handles this concern; select by project scope and resolved Profiles.
- **verification_method:** Inspect source artifacts and output; compare to relevant upstream contract; run schema/tool checks where applicable; record any unverified layer.
- **evidence_requirements:** Rule ID, affected artifact/location, source refs, decision/requirement refs, method, tool/version if used, outcome and limitations.
- **expected_outcome:** Rule is satisfied, not applicable with reason, or recorded as unresolved/blocked; no silent assumption.
- **limitations:** This rule does not prove system-wide correctness or independent quality-gate acceptance.
- **owner_skill:** `software-construction.frontend-construction-engineer`
- **profile_constraints:** Apply only to supported/explicitly resolved Profiles; conflicting Profiles block automatic resolution.
- **change_policy:** Rule semantics change only through versioned impact analysis and compatibility review.

## software-construction.frontend-construction-engineer::state-ownership — State ownership

- **rule_id:** `software-construction.frontend-construction-engineer::state-ownership`
- **rule_version:** `1.0.0`
- **requirement_type:** `Best Practice`
- **requirement:** Each state item MUST have a clear source of truth; avoid duplicate state and derive values when appropriate.
- **applicability:** Applies when the skill handles this concern; select by project scope and resolved Profiles.
- **verification_method:** Inspect source artifacts and output; compare to relevant upstream contract; run schema/tool checks where applicable; record any unverified layer.
- **evidence_requirements:** Rule ID, affected artifact/location, source refs, decision/requirement refs, method, tool/version if used, outcome and limitations.
- **expected_outcome:** Rule is satisfied, not applicable with reason, or recorded as unresolved/blocked; no silent assumption.
- **limitations:** This rule does not prove system-wide correctness or independent quality-gate acceptance.
- **owner_skill:** `software-construction.frontend-construction-engineer`
- **profile_constraints:** Apply only to supported/explicitly resolved Profiles; conflicting Profiles block automatic resolution.
- **change_policy:** Rule semantics change only through versioned impact analysis and compatibility review.

## software-construction.frontend-construction-engineer::api-contract-fidelity — API contract fidelity

- **rule_id:** `software-construction.frontend-construction-engineer::api-contract-fidelity`
- **rule_version:** `1.0.0`
- **requirement_type:** `Normative`
- **requirement:** Client requests, payloads and response handling MUST match the approved API contract; UI code must not alter wire semantics.
- **applicability:** Applies when the skill handles this concern; select by project scope and resolved Profiles.
- **verification_method:** Inspect source artifacts and output; compare to relevant upstream contract; run schema/tool checks where applicable; record any unverified layer.
- **evidence_requirements:** Rule ID, affected artifact/location, source refs, decision/requirement refs, method, tool/version if used, outcome and limitations.
- **expected_outcome:** Rule is satisfied, not applicable with reason, or recorded as unresolved/blocked; no silent assumption.
- **limitations:** This rule does not prove system-wide correctness or independent quality-gate acceptance.
- **owner_skill:** `software-construction.frontend-construction-engineer`
- **profile_constraints:** Apply only to supported/explicitly resolved Profiles; conflicting Profiles block automatic resolution.
- **change_policy:** Rule semantics change only through versioned impact analysis and compatibility review.

## software-construction.frontend-construction-engineer::ui-state-completeness — UI state completeness

- **rule_id:** `software-construction.frontend-construction-engineer::ui-state-completeness`
- **rule_version:** `1.0.0`
- **requirement_type:** `Best Practice`
- **requirement:** Each async interaction MUST define applicable loading, success, empty, error and retry behavior.
- **applicability:** Applies when the skill handles this concern; select by project scope and resolved Profiles.
- **verification_method:** Inspect source artifacts and output; compare to relevant upstream contract; run schema/tool checks where applicable; record any unverified layer.
- **evidence_requirements:** Rule ID, affected artifact/location, source refs, decision/requirement refs, method, tool/version if used, outcome and limitations.
- **expected_outcome:** Rule is satisfied, not applicable with reason, or recorded as unresolved/blocked; no silent assumption.
- **limitations:** This rule does not prove system-wide correctness or independent quality-gate acceptance.
- **owner_skill:** `software-construction.frontend-construction-engineer`
- **profile_constraints:** Apply only to supported/explicitly resolved Profiles; conflicting Profiles block automatic resolution.
- **change_policy:** Rule semantics change only through versioned impact analysis and compatibility review.

## software-construction.frontend-construction-engineer::form-behavior — Form behavior

- **rule_id:** `software-construction.frontend-construction-engineer::form-behavior`
- **rule_version:** `1.0.0`
- **requirement_type:** `Best Practice`
- **requirement:** Forms MUST define input semantics, client feedback, server-error mapping, submit pending state and recovery; client validation does not replace server validation.
- **applicability:** Applies when the skill handles this concern; select by project scope and resolved Profiles.
- **verification_method:** Inspect source artifacts and output; compare to relevant upstream contract; run schema/tool checks where applicable; record any unverified layer.
- **evidence_requirements:** Rule ID, affected artifact/location, source refs, decision/requirement refs, method, tool/version if used, outcome and limitations.
- **expected_outcome:** Rule is satisfied, not applicable with reason, or recorded as unresolved/blocked; no silent assumption.
- **limitations:** This rule does not prove system-wide correctness or independent quality-gate acceptance.
- **owner_skill:** `software-construction.frontend-construction-engineer`
- **profile_constraints:** Apply only to supported/explicitly resolved Profiles; conflicting Profiles block automatic resolution.
- **change_policy:** Rule semantics change only through versioned impact analysis and compatibility review.

## software-construction.frontend-construction-engineer::responsive-adaptive-behavior — Responsive/adaptive behavior

- **rule_id:** `software-construction.frontend-construction-engineer::responsive-adaptive-behavior`
- **rule_version:** `1.0.0`
- **requirement_type:** `Project-Specific Rule`
- **requirement:** Layouts MUST be checked against declared viewport/platform profiles and must not rely on a single fixed viewport unless explicitly required.
- **applicability:** Applies when the skill handles this concern; select by project scope and resolved Profiles.
- **verification_method:** Inspect source artifacts and output; compare to relevant upstream contract; run schema/tool checks where applicable; record any unverified layer.
- **evidence_requirements:** Rule ID, affected artifact/location, source refs, decision/requirement refs, method, tool/version if used, outcome and limitations.
- **expected_outcome:** Rule is satisfied, not applicable with reason, or recorded as unresolved/blocked; no silent assumption.
- **limitations:** This rule does not prove system-wide correctness or independent quality-gate acceptance.
- **owner_skill:** `software-construction.frontend-construction-engineer`
- **profile_constraints:** Apply only to supported/explicitly resolved Profiles; conflicting Profiles block automatic resolution.
- **change_policy:** Rule semantics change only through versioned impact analysis and compatibility review.

## software-construction.frontend-construction-engineer::accessibility-semantics — Accessibility semantics

- **rule_id:** `software-construction.frontend-construction-engineer::accessibility-semantics`
- **rule_version:** `1.0.0`
- **requirement_type:** `Normative / Project Rule`
- **requirement:** Interactive controls MUST expose appropriate names, roles, states, focus and keyboard/touch behavior for the target platform.
- **applicability:** Applies when the skill handles this concern; select by project scope and resolved Profiles.
- **verification_method:** Inspect source artifacts and output; compare to relevant upstream contract; run schema/tool checks where applicable; record any unverified layer.
- **evidence_requirements:** Rule ID, affected artifact/location, source refs, decision/requirement refs, method, tool/version if used, outcome and limitations.
- **expected_outcome:** Rule is satisfied, not applicable with reason, or recorded as unresolved/blocked; no silent assumption.
- **limitations:** This rule does not prove system-wide correctness or independent quality-gate acceptance.
- **owner_skill:** `software-construction.frontend-construction-engineer`
- **profile_constraints:** Apply only to supported/explicitly resolved Profiles; conflicting Profiles block automatic resolution.
- **change_policy:** Rule semantics change only through versioned impact analysis and compatibility review.

## software-construction.frontend-construction-engineer::localization-and-rtl — Localization and RTL

- **rule_id:** `software-construction.frontend-construction-engineer::localization-and-rtl`
- **rule_version:** `1.0.0`
- **requirement_type:** `Project-Specific Rule`
- **requirement:** When localization is in scope, text, layout direction, date/number/currency formatting and pluralization MUST use locale-aware mechanisms.
- **applicability:** Applies when the skill handles this concern; select by project scope and resolved Profiles.
- **verification_method:** Inspect source artifacts and output; compare to relevant upstream contract; run schema/tool checks where applicable; record any unverified layer.
- **evidence_requirements:** Rule ID, affected artifact/location, source refs, decision/requirement refs, method, tool/version if used, outcome and limitations.
- **expected_outcome:** Rule is satisfied, not applicable with reason, or recorded as unresolved/blocked; no silent assumption.
- **limitations:** This rule does not prove system-wide correctness or independent quality-gate acceptance.
- **owner_skill:** `software-construction.frontend-construction-engineer`
- **profile_constraints:** Apply only to supported/explicitly resolved Profiles; conflicting Profiles block automatic resolution.
- **change_policy:** Rule semantics change only through versioned impact analysis and compatibility review.

## software-construction.frontend-construction-engineer::visual-consistency — Visual consistency

- **rule_id:** `software-construction.frontend-construction-engineer::visual-consistency`
- **rule_version:** `1.0.0`
- **requirement_type:** `Best Practice`
- **requirement:** Use approved design tokens/components; local hard-coded styles require reason and must not fork design-system tokens silently.
- **applicability:** Applies when the skill handles this concern; select by project scope and resolved Profiles.
- **verification_method:** Inspect source artifacts and output; compare to relevant upstream contract; run schema/tool checks where applicable; record any unverified layer.
- **evidence_requirements:** Rule ID, affected artifact/location, source refs, decision/requirement refs, method, tool/version if used, outcome and limitations.
- **expected_outcome:** Rule is satisfied, not applicable with reason, or recorded as unresolved/blocked; no silent assumption.
- **limitations:** This rule does not prove system-wide correctness or independent quality-gate acceptance.
- **owner_skill:** `software-construction.frontend-construction-engineer`
- **profile_constraints:** Apply only to supported/explicitly resolved Profiles; conflicting Profiles block automatic resolution.
- **change_policy:** Rule semantics change only through versioned impact analysis and compatibility review.

## software-construction.frontend-construction-engineer::security-boundary — Security boundary

- **rule_id:** `software-construction.frontend-construction-engineer::security-boundary`
- **rule_version:** `1.0.0`
- **requirement_type:** `Normative`
- **requirement:** Frontend route guards and hidden controls are UX aids only; backend remains authoritative for authentication and authorization.
- **applicability:** Applies when the skill handles this concern; select by project scope and resolved Profiles.
- **verification_method:** Inspect source artifacts and output; compare to relevant upstream contract; run schema/tool checks where applicable; record any unverified layer.
- **evidence_requirements:** Rule ID, affected artifact/location, source refs, decision/requirement refs, method, tool/version if used, outcome and limitations.
- **expected_outcome:** Rule is satisfied, not applicable with reason, or recorded as unresolved/blocked; no silent assumption.
- **limitations:** This rule does not prove system-wide correctness or independent quality-gate acceptance.
- **owner_skill:** `software-construction.frontend-construction-engineer`
- **profile_constraints:** Apply only to supported/explicitly resolved Profiles; conflicting Profiles block automatic resolution.
- **change_policy:** Rule semantics change only through versioned impact analysis and compatibility review.

## software-construction.frontend-construction-engineer::privacy — Privacy

- **rule_id:** `software-construction.frontend-construction-engineer::privacy`
- **rule_version:** `1.0.0`
- **requirement_type:** `Normative / Project Rule`
- **requirement:** Sensitive data MUST NOT be persisted in browser/app storage or telemetry without approved purpose and controls.
- **applicability:** Applies when the skill handles this concern; select by project scope and resolved Profiles.
- **verification_method:** Inspect source artifacts and output; compare to relevant upstream contract; run schema/tool checks where applicable; record any unverified layer.
- **evidence_requirements:** Rule ID, affected artifact/location, source refs, decision/requirement refs, method, tool/version if used, outcome and limitations.
- **expected_outcome:** Rule is satisfied, not applicable with reason, or recorded as unresolved/blocked; no silent assumption.
- **limitations:** This rule does not prove system-wide correctness or independent quality-gate acceptance.
- **owner_skill:** `software-construction.frontend-construction-engineer`
- **profile_constraints:** Apply only to supported/explicitly resolved Profiles; conflicting Profiles block automatic resolution.
- **change_policy:** Rule semantics change only through versioned impact analysis and compatibility review.

## software-construction.frontend-construction-engineer::performance-discipline — Performance discipline

- **rule_id:** `software-construction.frontend-construction-engineer::performance-discipline`
- **rule_version:** `1.0.0`
- **requirement_type:** `Best Practice`
- **requirement:** Optimize based on measured or evidenced bottlenecks; avoid speculative dependencies and premature global state.
- **applicability:** Applies when the skill handles this concern; select by project scope and resolved Profiles.
- **verification_method:** Inspect source artifacts and output; compare to relevant upstream contract; run schema/tool checks where applicable; record any unverified layer.
- **evidence_requirements:** Rule ID, affected artifact/location, source refs, decision/requirement refs, method, tool/version if used, outcome and limitations.
- **expected_outcome:** Rule is satisfied, not applicable with reason, or recorded as unresolved/blocked; no silent assumption.
- **limitations:** This rule does not prove system-wide correctness or independent quality-gate acceptance.
- **owner_skill:** `software-construction.frontend-construction-engineer`
- **profile_constraints:** Apply only to supported/explicitly resolved Profiles; conflicting Profiles block automatic resolution.
- **change_policy:** Rule semantics change only through versioned impact analysis and compatibility review.

## software-construction.frontend-construction-engineer::testing — Testing

- **rule_id:** `software-construction.frontend-construction-engineer::testing`
- **rule_version:** `1.0.0`
- **requirement_type:** `Best Practice`
- **requirement:** Critical interactions and state transitions MUST have tests appropriate to platform and risk; snapshot-only testing is insufficient for behavior.
- **applicability:** Applies when the skill handles this concern; select by project scope and resolved Profiles.
- **verification_method:** Inspect source artifacts and output; compare to relevant upstream contract; run schema/tool checks where applicable; record any unverified layer.
- **evidence_requirements:** Rule ID, affected artifact/location, source refs, decision/requirement refs, method, tool/version if used, outcome and limitations.
- **expected_outcome:** Rule is satisfied, not applicable with reason, or recorded as unresolved/blocked; no silent assumption.
- **limitations:** This rule does not prove system-wide correctness or independent quality-gate acceptance.
- **owner_skill:** `software-construction.frontend-construction-engineer`
- **profile_constraints:** Apply only to supported/explicitly resolved Profiles; conflicting Profiles block automatic resolution.
- **change_policy:** Rule semantics change only through versioned impact analysis and compatibility review.

## software-construction.frontend-construction-engineer::baseline-and-scope — Baseline and scope

- **rule_id:** `software-construction.frontend-construction-engineer::baseline-and-scope`
- **rule_version:** `1.0.0`
- **requirement_type:** `Normative`
- **requirement:** Existing routes/components/tokens and uncommitted work MUST be preserved unless explicitly inside authorized Change Scope.
- **applicability:** Applies when the skill handles this concern; select by project scope and resolved Profiles.
- **verification_method:** Inspect source artifacts and output; compare to relevant upstream contract; run schema/tool checks where applicable; record any unverified layer.
- **evidence_requirements:** Rule ID, affected artifact/location, source refs, decision/requirement refs, method, tool/version if used, outcome and limitations.
- **expected_outcome:** Rule is satisfied, not applicable with reason, or recorded as unresolved/blocked; no silent assumption.
- **limitations:** This rule does not prove system-wide correctness or independent quality-gate acceptance.
- **owner_skill:** `software-construction.frontend-construction-engineer`
- **profile_constraints:** Apply only to supported/explicitly resolved Profiles; conflicting Profiles block automatic resolution.
- **change_policy:** Rule semantics change only through versioned impact analysis and compatibility review.

## software-construction.frontend-construction-engineer::verification-honesty — Verification honesty

- **rule_id:** `software-construction.frontend-construction-engineer::verification-honesty`
- **rule_version:** `1.0.0`
- **requirement_type:** `Normative`
- **requirement:** Implementation and verification statuses MUST be separate; a successful compile does not prove UX, accessibility or end-to-end correctness.
- **applicability:** Applies when the skill handles this concern; select by project scope and resolved Profiles.
- **verification_method:** Inspect source artifacts and output; compare to relevant upstream contract; run schema/tool checks where applicable; record any unverified layer.
- **evidence_requirements:** Rule ID, affected artifact/location, source refs, decision/requirement refs, method, tool/version if used, outcome and limitations.
- **expected_outcome:** Rule is satisfied, not applicable with reason, or recorded as unresolved/blocked; no silent assumption.
- **limitations:** This rule does not prove system-wide correctness or independent quality-gate acceptance.
- **owner_skill:** `software-construction.frontend-construction-engineer`
- **profile_constraints:** Apply only to supported/explicitly resolved Profiles; conflicting Profiles block automatic resolution.
- **change_policy:** Rule semantics change only through versioned impact analysis and compatibility review.

## P1-03 Normalization Footer

- Canonical required rule fields (v1.2.0): rule_id, rule_version, requirement_type, requirement, applicability, verification_method, evidence_requirements, expected_outcome, limitations, owner_skill, profile_constraints, change_policy.
- Legacy field names may remain for readability but MUST map to the canonical fields above.
- Source of truth: this catalog + referenced standards/contracts. No rule may weaken binding security/legal/contractual constraints.
