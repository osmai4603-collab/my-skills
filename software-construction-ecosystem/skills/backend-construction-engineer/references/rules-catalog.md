# Rules Catalog — Backend Construction Engineer

Skill: `software-construction.backend-construction-engineer` · Version: `0.1.0` · Source of truth for skill-specific rules.

Each rule carries an ID, version, requirement type, applicability, expected outcome, verification method, evidence expectations, limitations and change policy. The rule set is a project-independent baseline; project-specific policy may add constraints but must not weaken binding legal/security/contractual requirements.

## software-construction.backend-construction-engineer::baseline-before-change — Baseline before change

- **rule_id:** `software-construction.backend-construction-engineer::baseline-before-change`
- **rule_version:** `1.0.0`
- **requirement_type:** `Normative`
- **requirement:** A Brownfield task MUST inventory the workspace and preserve pre-existing changes before writing.
- **applicability:** Applies when the skill handles this concern; select by project scope and resolved Profiles.
- **verification_method:** Inspect source artifacts and output; compare to relevant upstream contract; run schema/tool checks where applicable; record any unverified layer.
- **evidence_requirements:** Rule ID, affected artifact/location, source refs, decision/requirement refs, method, tool/version if used, outcome and limitations.
- **expected_outcome:** Rule is satisfied, not applicable with reason, or recorded as unresolved/blocked; no silent assumption.
- **limitations:** This rule does not prove system-wide correctness or independent quality-gate acceptance.
- **owner_skill:** `software-construction.backend-construction-engineer`
- **profile_constraints:** Apply only to supported/explicitly resolved Profiles; conflicting Profiles block automatic resolution.
- **change_policy:** Rule semantics change only through versioned impact analysis and compatibility review.

## software-construction.backend-construction-engineer::upstream-authority — Upstream authority

- **rule_id:** `software-construction.backend-construction-engineer::upstream-authority`
- **rule_version:** `1.0.0`
- **requirement_type:** `Normative`
- **requirement:** Implementation MUST conform to approved requirements, domain decisions, architecture, API and data contracts; ambiguity becomes an open decision.
- **applicability:** Applies when the skill handles this concern; select by project scope and resolved Profiles.
- **verification_method:** Inspect source artifacts and output; compare to relevant upstream contract; run schema/tool checks where applicable; record any unverified layer.
- **evidence_requirements:** Rule ID, affected artifact/location, source refs, decision/requirement refs, method, tool/version if used, outcome and limitations.
- **expected_outcome:** Rule is satisfied, not applicable with reason, or recorded as unresolved/blocked; no silent assumption.
- **limitations:** This rule does not prove system-wide correctness or independent quality-gate acceptance.
- **owner_skill:** `software-construction.backend-construction-engineer`
- **profile_constraints:** Apply only to supported/explicitly resolved Profiles; conflicting Profiles block automatic resolution.
- **change_policy:** Rule semantics change only through versioned impact analysis and compatibility review.

## software-construction.backend-construction-engineer::scope-limited-change — Scope-limited change

- **rule_id:** `software-construction.backend-construction-engineer::scope-limited-change`
- **rule_version:** `1.0.0`
- **requirement_type:** `Normative`
- **requirement:** Every write MUST be within the approved Change Scope; excluded resources remain untouched.
- **applicability:** Applies when the skill handles this concern; select by project scope and resolved Profiles.
- **verification_method:** Inspect source artifacts and output; compare to relevant upstream contract; run schema/tool checks where applicable; record any unverified layer.
- **evidence_requirements:** Rule ID, affected artifact/location, source refs, decision/requirement refs, method, tool/version if used, outcome and limitations.
- **expected_outcome:** Rule is satisfied, not applicable with reason, or recorded as unresolved/blocked; no silent assumption.
- **limitations:** This rule does not prove system-wide correctness or independent quality-gate acceptance.
- **owner_skill:** `software-construction.backend-construction-engineer`
- **profile_constraints:** Apply only to supported/explicitly resolved Profiles; conflicting Profiles block automatic resolution.
- **change_policy:** Rule semantics change only through versioned impact analysis and compatibility review.

## software-construction.backend-construction-engineer::boundary-preservation — Boundary preservation

- **rule_id:** `software-construction.backend-construction-engineer::boundary-preservation`
- **rule_version:** `1.0.0`
- **requirement_type:** `Project-Specific Rule`
- **requirement:** Code MUST preserve module ownership, dependency direction and public contracts unless an approved decision authorizes change.
- **applicability:** Applies when the skill handles this concern; select by project scope and resolved Profiles.
- **verification_method:** Inspect source artifacts and output; compare to relevant upstream contract; run schema/tool checks where applicable; record any unverified layer.
- **evidence_requirements:** Rule ID, affected artifact/location, source refs, decision/requirement refs, method, tool/version if used, outcome and limitations.
- **expected_outcome:** Rule is satisfied, not applicable with reason, or recorded as unresolved/blocked; no silent assumption.
- **limitations:** This rule does not prove system-wide correctness or independent quality-gate acceptance.
- **owner_skill:** `software-construction.backend-construction-engineer`
- **profile_constraints:** Apply only to supported/explicitly resolved Profiles; conflicting Profiles block automatic resolution.
- **change_policy:** Rule semantics change only through versioned impact analysis and compatibility review.

## software-construction.backend-construction-engineer::domain-behavior-fidelity — Domain behavior fidelity

- **rule_id:** `software-construction.backend-construction-engineer::domain-behavior-fidelity`
- **rule_version:** `1.0.0`
- **requirement_type:** `Normative`
- **requirement:** Domain rules and invariants MUST be implemented without semantic reinterpretation; conflicts are referred to Domain Modeling/Requirements owner.
- **applicability:** Applies when the skill handles this concern; select by project scope and resolved Profiles.
- **verification_method:** Inspect source artifacts and output; compare to relevant upstream contract; run schema/tool checks where applicable; record any unverified layer.
- **evidence_requirements:** Rule ID, affected artifact/location, source refs, decision/requirement refs, method, tool/version if used, outcome and limitations.
- **expected_outcome:** Rule is satisfied, not applicable with reason, or recorded as unresolved/blocked; no silent assumption.
- **limitations:** This rule does not prove system-wide correctness or independent quality-gate acceptance.
- **owner_skill:** `software-construction.backend-construction-engineer`
- **profile_constraints:** Apply only to supported/explicitly resolved Profiles; conflicting Profiles block automatic resolution.
- **change_policy:** Rule semantics change only through versioned impact analysis and compatibility review.

## software-construction.backend-construction-engineer::api-conformance — API conformance

- **rule_id:** `software-construction.backend-construction-engineer::api-conformance`
- **rule_version:** `1.0.0`
- **requirement_type:** `Normative`
- **requirement:** Handlers and messages MUST match the approved API contract; deviations require a contract change and consumer impact review.
- **applicability:** Applies when the skill handles this concern; select by project scope and resolved Profiles.
- **verification_method:** Inspect source artifacts and output; compare to relevant upstream contract; run schema/tool checks where applicable; record any unverified layer.
- **evidence_requirements:** Rule ID, affected artifact/location, source refs, decision/requirement refs, method, tool/version if used, outcome and limitations.
- **expected_outcome:** Rule is satisfied, not applicable with reason, or recorded as unresolved/blocked; no silent assumption.
- **limitations:** This rule does not prove system-wide correctness or independent quality-gate acceptance.
- **owner_skill:** `software-construction.backend-construction-engineer`
- **profile_constraints:** Apply only to supported/explicitly resolved Profiles; conflicting Profiles block automatic resolution.
- **change_policy:** Rule semantics change only through versioned impact analysis and compatibility review.

## software-construction.backend-construction-engineer::persistence-fidelity — Persistence fidelity

- **rule_id:** `software-construction.backend-construction-engineer::persistence-fidelity`
- **rule_version:** `1.0.0`
- **requirement_type:** `Normative`
- **requirement:** Persistence code and migrations MUST implement the approved Data Architecture; no ad hoc schema drift.
- **applicability:** Applies when the skill handles this concern; select by project scope and resolved Profiles.
- **verification_method:** Inspect source artifacts and output; compare to relevant upstream contract; run schema/tool checks where applicable; record any unverified layer.
- **evidence_requirements:** Rule ID, affected artifact/location, source refs, decision/requirement refs, method, tool/version if used, outcome and limitations.
- **expected_outcome:** Rule is satisfied, not applicable with reason, or recorded as unresolved/blocked; no silent assumption.
- **limitations:** This rule does not prove system-wide correctness or independent quality-gate acceptance.
- **owner_skill:** `software-construction.backend-construction-engineer`
- **profile_constraints:** Apply only to supported/explicitly resolved Profiles; conflicting Profiles block automatic resolution.
- **change_policy:** Rule semantics change only through versioned impact analysis and compatibility review.

## software-construction.backend-construction-engineer::transaction-correctness — Transaction correctness

- **rule_id:** `software-construction.backend-construction-engineer::transaction-correctness`
- **rule_version:** `1.0.0`
- **requirement_type:** `Best Practice`
- **requirement:** Operations MUST honor defined transaction/consistency boundaries and handle commit/rollback errors explicitly.
- **applicability:** Applies when the skill handles this concern; select by project scope and resolved Profiles.
- **verification_method:** Inspect source artifacts and output; compare to relevant upstream contract; run schema/tool checks where applicable; record any unverified layer.
- **evidence_requirements:** Rule ID, affected artifact/location, source refs, decision/requirement refs, method, tool/version if used, outcome and limitations.
- **expected_outcome:** Rule is satisfied, not applicable with reason, or recorded as unresolved/blocked; no silent assumption.
- **limitations:** This rule does not prove system-wide correctness or independent quality-gate acceptance.
- **owner_skill:** `software-construction.backend-construction-engineer`
- **profile_constraints:** Apply only to supported/explicitly resolved Profiles; conflicting Profiles block automatic resolution.
- **change_policy:** Rule semantics change only through versioned impact analysis and compatibility review.

## software-construction.backend-construction-engineer::context-and-cancellation — Context and cancellation

- **rule_id:** `software-construction.backend-construction-engineer::context-and-cancellation`
- **rule_version:** `1.0.0`
- **requirement_type:** `Best Practice`
- **requirement:** Request-scoped work and downstream calls SHOULD propagate deadlines/cancellation where the runtime supports it.
- **applicability:** Applies when the skill handles this concern; select by project scope and resolved Profiles.
- **verification_method:** Inspect source artifacts and output; compare to relevant upstream contract; run schema/tool checks where applicable; record any unverified layer.
- **evidence_requirements:** Rule ID, affected artifact/location, source refs, decision/requirement refs, method, tool/version if used, outcome and limitations.
- **expected_outcome:** Rule is satisfied, not applicable with reason, or recorded as unresolved/blocked; no silent assumption.
- **limitations:** This rule does not prove system-wide correctness or independent quality-gate acceptance.
- **owner_skill:** `software-construction.backend-construction-engineer`
- **profile_constraints:** Apply only to supported/explicitly resolved Profiles; conflicting Profiles block automatic resolution.
- **change_policy:** Rule semantics change only through versioned impact analysis and compatibility review.

## software-construction.backend-construction-engineer::error-semantics — Error semantics

- **rule_id:** `software-construction.backend-construction-engineer::error-semantics`
- **rule_version:** `1.0.0`
- **requirement_type:** `Best Practice`
- **requirement:** Errors MUST be handled, mapped and logged without swallowing failures or exposing secrets/internal details to clients.
- **applicability:** Applies when the skill handles this concern; select by project scope and resolved Profiles.
- **verification_method:** Inspect source artifacts and output; compare to relevant upstream contract; run schema/tool checks where applicable; record any unverified layer.
- **evidence_requirements:** Rule ID, affected artifact/location, source refs, decision/requirement refs, method, tool/version if used, outcome and limitations.
- **expected_outcome:** Rule is satisfied, not applicable with reason, or recorded as unresolved/blocked; no silent assumption.
- **limitations:** This rule does not prove system-wide correctness or independent quality-gate acceptance.
- **owner_skill:** `software-construction.backend-construction-engineer`
- **profile_constraints:** Apply only to supported/explicitly resolved Profiles; conflicting Profiles block automatic resolution.
- **change_policy:** Rule semantics change only through versioned impact analysis and compatibility review.

## software-construction.backend-construction-engineer::security-enforcement — Security enforcement

- **rule_id:** `software-construction.backend-construction-engineer::security-enforcement`
- **rule_version:** `1.0.0`
- **requirement_type:** `Normative / Project Rule`
- **requirement:** Authentication/authorization checks and input validation MUST follow approved security design; frontend checks are never sufficient authorization.
- **applicability:** Applies when the skill handles this concern; select by project scope and resolved Profiles.
- **verification_method:** Inspect source artifacts and output; compare to relevant upstream contract; run schema/tool checks where applicable; record any unverified layer.
- **evidence_requirements:** Rule ID, affected artifact/location, source refs, decision/requirement refs, method, tool/version if used, outcome and limitations.
- **expected_outcome:** Rule is satisfied, not applicable with reason, or recorded as unresolved/blocked; no silent assumption.
- **limitations:** This rule does not prove system-wide correctness or independent quality-gate acceptance.
- **owner_skill:** `software-construction.backend-construction-engineer`
- **profile_constraints:** Apply only to supported/explicitly resolved Profiles; conflicting Profiles block automatic resolution.
- **change_policy:** Rule semantics change only through versioned impact analysis and compatibility review.

## software-construction.backend-construction-engineer::configuration-and-secrets — Configuration and secrets

- **rule_id:** `software-construction.backend-construction-engineer::configuration-and-secrets`
- **rule_version:** `1.0.0`
- **requirement_type:** `Normative`
- **requirement:** Environment-specific configuration MUST be externalized; secrets MUST not be committed or emitted into logs/tests.
- **applicability:** Applies when the skill handles this concern; select by project scope and resolved Profiles.
- **verification_method:** Inspect source artifacts and output; compare to relevant upstream contract; run schema/tool checks where applicable; record any unverified layer.
- **evidence_requirements:** Rule ID, affected artifact/location, source refs, decision/requirement refs, method, tool/version if used, outcome and limitations.
- **expected_outcome:** Rule is satisfied, not applicable with reason, or recorded as unresolved/blocked; no silent assumption.
- **limitations:** This rule does not prove system-wide correctness or independent quality-gate acceptance.
- **owner_skill:** `software-construction.backend-construction-engineer`
- **profile_constraints:** Apply only to supported/explicitly resolved Profiles; conflicting Profiles block automatic resolution.
- **change_policy:** Rule semantics change only through versioned impact analysis and compatibility review.

## software-construction.backend-construction-engineer::test-to-requirement-traceability — Test-to-requirement traceability

- **rule_id:** `software-construction.backend-construction-engineer::test-to-requirement-traceability`
- **rule_version:** `1.0.0`
- **requirement_type:** `Best Practice`
- **requirement:** Critical use cases and invariants MUST have linked unit/integration/contract tests appropriate to risk.
- **applicability:** Applies when the skill handles this concern; select by project scope and resolved Profiles.
- **verification_method:** Inspect source artifacts and output; compare to relevant upstream contract; run schema/tool checks where applicable; record any unverified layer.
- **evidence_requirements:** Rule ID, affected artifact/location, source refs, decision/requirement refs, method, tool/version if used, outcome and limitations.
- **expected_outcome:** Rule is satisfied, not applicable with reason, or recorded as unresolved/blocked; no silent assumption.
- **limitations:** This rule does not prove system-wide correctness or independent quality-gate acceptance.
- **owner_skill:** `software-construction.backend-construction-engineer`
- **profile_constraints:** Apply only to supported/explicitly resolved Profiles; conflicting Profiles block automatic resolution.
- **change_policy:** Rule semantics change only through versioned impact analysis and compatibility review.

## software-construction.backend-construction-engineer::verification-honesty — Verification honesty

- **rule_id:** `software-construction.backend-construction-engineer::verification-honesty`
- **rule_version:** `1.0.0`
- **requirement_type:** `Normative`
- **requirement:** Implementation and verification statuses MUST be separate; test scope and skipped/blocked checks MUST be reported.
- **applicability:** Applies when the skill handles this concern; select by project scope and resolved Profiles.
- **verification_method:** Inspect source artifacts and output; compare to relevant upstream contract; run schema/tool checks where applicable; record any unverified layer.
- **evidence_requirements:** Rule ID, affected artifact/location, source refs, decision/requirement refs, method, tool/version if used, outcome and limitations.
- **expected_outcome:** Rule is satisfied, not applicable with reason, or recorded as unresolved/blocked; no silent assumption.
- **limitations:** This rule does not prove system-wide correctness or independent quality-gate acceptance.
- **owner_skill:** `software-construction.backend-construction-engineer`
- **profile_constraints:** Apply only to supported/explicitly resolved Profiles; conflicting Profiles block automatic resolution.
- **change_policy:** Rule semantics change only through versioned impact analysis and compatibility review.

## software-construction.backend-construction-engineer::migration-safety — Migration safety

- **rule_id:** `software-construction.backend-construction-engineer::migration-safety`
- **rule_version:** `1.0.0`
- **requirement_type:** `Normative`
- **requirement:** Migration code MUST include preconditions, compatibility sequence, validation and recovery constraints from approved plan; live execution requires explicit approval.
- **applicability:** Applies when the skill handles this concern; select by project scope and resolved Profiles.
- **verification_method:** Inspect source artifacts and output; compare to relevant upstream contract; run schema/tool checks where applicable; record any unverified layer.
- **evidence_requirements:** Rule ID, affected artifact/location, source refs, decision/requirement refs, method, tool/version if used, outcome and limitations.
- **expected_outcome:** Rule is satisfied, not applicable with reason, or recorded as unresolved/blocked; no silent assumption.
- **limitations:** This rule does not prove system-wide correctness or independent quality-gate acceptance.
- **owner_skill:** `software-construction.backend-construction-engineer`
- **profile_constraints:** Apply only to supported/explicitly resolved Profiles; conflicting Profiles block automatic resolution.
- **change_policy:** Rule semantics change only through versioned impact analysis and compatibility review.

## software-construction.backend-construction-engineer::no-production-mutation — No production mutation

- **rule_id:** `software-construction.backend-construction-engineer::no-production-mutation`
- **rule_version:** `1.0.0`
- **requirement_type:** `Normative`
- **requirement:** No production deployment, data mutation, irreversible migration or external publication without explicit, action-specific approval.
- **applicability:** Applies when the skill handles this concern; select by project scope and resolved Profiles.
- **verification_method:** Inspect source artifacts and output; compare to relevant upstream contract; run schema/tool checks where applicable; record any unverified layer.
- **evidence_requirements:** Rule ID, affected artifact/location, source refs, decision/requirement refs, method, tool/version if used, outcome and limitations.
- **expected_outcome:** Rule is satisfied, not applicable with reason, or recorded as unresolved/blocked; no silent assumption.
- **limitations:** This rule does not prove system-wide correctness or independent quality-gate acceptance.
- **owner_skill:** `software-construction.backend-construction-engineer`
- **profile_constraints:** Apply only to supported/explicitly resolved Profiles; conflicting Profiles block automatic resolution.
- **change_policy:** Rule semantics change only through versioned impact analysis and compatibility review.

## P1-03 Normalization Footer

- Canonical required rule fields (v1.2.0): rule_id, rule_version, requirement_type, requirement, applicability, verification_method, evidence_requirements, expected_outcome, limitations, owner_skill, profile_constraints, change_policy.
- Legacy field names may remain for readability but MUST map to the canonical fields above.
- Source of truth: this catalog + referenced standards/contracts. No rule may weaken binding security/legal/contractual constraints.
