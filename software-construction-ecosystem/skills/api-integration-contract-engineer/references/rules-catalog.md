# Rules Catalog — API & Integration Contract Engineer

Skill: `software-construction.api-integration-contract-engineer` · Version: `0.1.0` · Source of truth for skill-specific rules.

Each rule carries an ID, version, requirement type, applicability, expected outcome, verification method, evidence expectations, limitations and change policy. The rule set is a project-independent baseline; project-specific policy may add constraints but must not weaken binding legal/security/contractual requirements.

## software-construction.api-integration-contract-engineer::contract-authority — Contract authority

- **rule_id:** `software-construction.api-integration-contract-engineer::contract-authority`
- **rule_version:** `1.0.0`
- **requirement_type:** `Normative / Project Rule`
- **requirement:** Every operation/message MUST trace to an authorized requirement or documented integration need.
- **applicability:** Applies when the skill handles this concern; select by project scope and resolved Profiles.
- **verification_method:** Inspect source artifacts and output; compare to relevant upstream contract; run schema/tool checks where applicable; record any unverified layer.
- **evidence_requirements:** Rule ID, affected artifact/location, source refs, decision/requirement refs, method, tool/version if used, outcome and limitations.
- **expected_outcome:** Rule is satisfied, not applicable with reason, or recorded as unresolved/blocked; no silent assumption.
- **limitations:** This rule does not prove system-wide correctness or independent quality-gate acceptance.
- **owner_skill:** `software-construction.api-integration-contract-engineer`
- **profile_constraints:** Apply only to supported/explicitly resolved Profiles; conflicting Profiles block automatic resolution.
- **change_policy:** Rule semantics change only through versioned impact analysis and compatibility review.

## software-construction.api-integration-contract-engineer::protocol-clarity — Protocol clarity

- **rule_id:** `software-construction.api-integration-contract-engineer::protocol-clarity`
- **rule_version:** `1.0.0`
- **requirement_type:** `Normative`
- **requirement:** The contract MUST identify protocol, specification format/version, transport and supported media types.
- **applicability:** Applies when the skill handles this concern; select by project scope and resolved Profiles.
- **verification_method:** Inspect source artifacts and output; compare to relevant upstream contract; run schema/tool checks where applicable; record any unverified layer.
- **evidence_requirements:** Rule ID, affected artifact/location, source refs, decision/requirement refs, method, tool/version if used, outcome and limitations.
- **expected_outcome:** Rule is satisfied, not applicable with reason, or recorded as unresolved/blocked; no silent assumption.
- **limitations:** This rule does not prove system-wide correctness or independent quality-gate acceptance.
- **owner_skill:** `software-construction.api-integration-contract-engineer`
- **profile_constraints:** Apply only to supported/explicitly resolved Profiles; conflicting Profiles block automatic resolution.
- **change_policy:** Rule semantics change only through versioned impact analysis and compatibility review.

## software-construction.api-integration-contract-engineer::stable-identifiers — Stable identifiers

- **rule_id:** `software-construction.api-integration-contract-engineer::stable-identifiers`
- **rule_version:** `1.0.0`
- **requirement_type:** `Best Practice`
- **requirement:** Operations, schemas, channels and messages MUST have stable identifiers/names within the contract lifecycle.
- **applicability:** Applies when the skill handles this concern; select by project scope and resolved Profiles.
- **verification_method:** Inspect source artifacts and output; compare to relevant upstream contract; run schema/tool checks where applicable; record any unverified layer.
- **evidence_requirements:** Rule ID, affected artifact/location, source refs, decision/requirement refs, method, tool/version if used, outcome and limitations.
- **expected_outcome:** Rule is satisfied, not applicable with reason, or recorded as unresolved/blocked; no silent assumption.
- **limitations:** This rule does not prove system-wide correctness or independent quality-gate acceptance.
- **owner_skill:** `software-construction.api-integration-contract-engineer`
- **profile_constraints:** Apply only to supported/explicitly resolved Profiles; conflicting Profiles block automatic resolution.
- **change_policy:** Rule semantics change only through versioned impact analysis and compatibility review.

## software-construction.api-integration-contract-engineer::schema-semantics — Schema semantics

- **rule_id:** `software-construction.api-integration-contract-engineer::schema-semantics`
- **rule_version:** `1.0.0`
- **requirement_type:** `Best Practice`
- **requirement:** Required/optional, nullability, formats, bounds, enums and unknown-field behavior MUST be explicit where material.
- **applicability:** Applies when the skill handles this concern; select by project scope and resolved Profiles.
- **verification_method:** Inspect source artifacts and output; compare to relevant upstream contract; run schema/tool checks where applicable; record any unverified layer.
- **evidence_requirements:** Rule ID, affected artifact/location, source refs, decision/requirement refs, method, tool/version if used, outcome and limitations.
- **expected_outcome:** Rule is satisfied, not applicable with reason, or recorded as unresolved/blocked; no silent assumption.
- **limitations:** This rule does not prove system-wide correctness or independent quality-gate acceptance.
- **owner_skill:** `software-construction.api-integration-contract-engineer`
- **profile_constraints:** Apply only to supported/explicitly resolved Profiles; conflicting Profiles block automatic resolution.
- **change_policy:** Rule semantics change only through versioned impact analysis and compatibility review.

## software-construction.api-integration-contract-engineer::error-semantics — Error semantics

- **rule_id:** `software-construction.api-integration-contract-engineer::error-semantics`
- **rule_version:** `1.0.0`
- **requirement_type:** `Best Practice`
- **requirement:** Errors MUST use consistent machine-readable structures and appropriate protocol status semantics; RFC 9457 SHOULD be used for HTTP Problem Details where suitable.
- **applicability:** Applies when the skill handles this concern; select by project scope and resolved Profiles.
- **verification_method:** Inspect source artifacts and output; compare to relevant upstream contract; run schema/tool checks where applicable; record any unverified layer.
- **evidence_requirements:** Rule ID, affected artifact/location, source refs, decision/requirement refs, method, tool/version if used, outcome and limitations.
- **expected_outcome:** Rule is satisfied, not applicable with reason, or recorded as unresolved/blocked; no silent assumption.
- **limitations:** This rule does not prove system-wide correctness or independent quality-gate acceptance.
- **owner_skill:** `software-construction.api-integration-contract-engineer`
- **profile_constraints:** Apply only to supported/explicitly resolved Profiles; conflicting Profiles block automatic resolution.
- **change_policy:** Rule semantics change only through versioned impact analysis and compatibility review.

## software-construction.api-integration-contract-engineer::security-declaration — Security declaration

- **rule_id:** `software-construction.api-integration-contract-engineer::security-declaration`
- **rule_version:** `1.0.0`
- **requirement_type:** `Normative / Project Rule`
- **requirement:** Security requirements MUST be explicit in the contract and trace to an approved security decision; a declaration is not proof of server enforcement.
- **applicability:** Applies when the skill handles this concern; select by project scope and resolved Profiles.
- **verification_method:** Inspect source artifacts and output; compare to relevant upstream contract; run schema/tool checks where applicable; record any unverified layer.
- **evidence_requirements:** Rule ID, affected artifact/location, source refs, decision/requirement refs, method, tool/version if used, outcome and limitations.
- **expected_outcome:** Rule is satisfied, not applicable with reason, or recorded as unresolved/blocked; no silent assumption.
- **limitations:** This rule does not prove system-wide correctness or independent quality-gate acceptance.
- **owner_skill:** `software-construction.api-integration-contract-engineer`
- **profile_constraints:** Apply only to supported/explicitly resolved Profiles; conflicting Profiles block automatic resolution.
- **change_policy:** Rule semantics change only through versioned impact analysis and compatibility review.

## software-construction.api-integration-contract-engineer::authorization-boundary — Authorization boundary

- **rule_id:** `software-construction.api-integration-contract-engineer::authorization-boundary`
- **rule_version:** `1.0.0`
- **requirement_type:** `Best Practice`
- **requirement:** Object/function/property-level authorization expectations MUST be visible to implementers when relevant; detailed policy remains security/domain owner.
- **applicability:** Applies when the skill handles this concern; select by project scope and resolved Profiles.
- **verification_method:** Inspect source artifacts and output; compare to relevant upstream contract; run schema/tool checks where applicable; record any unverified layer.
- **evidence_requirements:** Rule ID, affected artifact/location, source refs, decision/requirement refs, method, tool/version if used, outcome and limitations.
- **expected_outcome:** Rule is satisfied, not applicable with reason, or recorded as unresolved/blocked; no silent assumption.
- **limitations:** This rule does not prove system-wide correctness or independent quality-gate acceptance.
- **owner_skill:** `software-construction.api-integration-contract-engineer`
- **profile_constraints:** Apply only to supported/explicitly resolved Profiles; conflicting Profiles block automatic resolution.
- **change_policy:** Rule semantics change only through versioned impact analysis and compatibility review.

## software-construction.api-integration-contract-engineer::idempotency-and-retries — Idempotency and retries

- **rule_id:** `software-construction.api-integration-contract-engineer::idempotency-and-retries`
- **rule_version:** `1.0.0`
- **requirement_type:** `Best Practice`
- **requirement:** Operations with retry-sensitive effects MUST define idempotency and retry semantics or explicitly state why they are absent.
- **applicability:** Applies when the skill handles this concern; select by project scope and resolved Profiles.
- **verification_method:** Inspect source artifacts and output; compare to relevant upstream contract; run schema/tool checks where applicable; record any unverified layer.
- **evidence_requirements:** Rule ID, affected artifact/location, source refs, decision/requirement refs, method, tool/version if used, outcome and limitations.
- **expected_outcome:** Rule is satisfied, not applicable with reason, or recorded as unresolved/blocked; no silent assumption.
- **limitations:** This rule does not prove system-wide correctness or independent quality-gate acceptance.
- **owner_skill:** `software-construction.api-integration-contract-engineer`
- **profile_constraints:** Apply only to supported/explicitly resolved Profiles; conflicting Profiles block automatic resolution.
- **change_policy:** Rule semantics change only through versioned impact analysis and compatibility review.

## software-construction.api-integration-contract-engineer::pagination-and-limits — Pagination and limits

- **rule_id:** `software-construction.api-integration-contract-engineer::pagination-and-limits`
- **rule_version:** `1.0.0`
- **requirement_type:** `Best Practice`
- **requirement:** Collection operations MUST define pagination and applicable bounds; resource-consumption assumptions MUST be explicit.
- **applicability:** Applies when the skill handles this concern; select by project scope and resolved Profiles.
- **verification_method:** Inspect source artifacts and output; compare to relevant upstream contract; run schema/tool checks where applicable; record any unverified layer.
- **evidence_requirements:** Rule ID, affected artifact/location, source refs, decision/requirement refs, method, tool/version if used, outcome and limitations.
- **expected_outcome:** Rule is satisfied, not applicable with reason, or recorded as unresolved/blocked; no silent assumption.
- **limitations:** This rule does not prove system-wide correctness or independent quality-gate acceptance.
- **owner_skill:** `software-construction.api-integration-contract-engineer`
- **profile_constraints:** Apply only to supported/explicitly resolved Profiles; conflicting Profiles block automatic resolution.
- **change_policy:** Rule semantics change only through versioned impact analysis and compatibility review.

## software-construction.api-integration-contract-engineer::concurrency-semantics — Concurrency semantics

- **rule_id:** `software-construction.api-integration-contract-engineer::concurrency-semantics`
- **rule_version:** `1.0.0`
- **requirement_type:** `Best Practice`
- **requirement:** Updates with concurrent writers SHOULD define preconditions, version tokens or conflict behavior.
- **applicability:** Applies when the skill handles this concern; select by project scope and resolved Profiles.
- **verification_method:** Inspect source artifacts and output; compare to relevant upstream contract; run schema/tool checks where applicable; record any unverified layer.
- **evidence_requirements:** Rule ID, affected artifact/location, source refs, decision/requirement refs, method, tool/version if used, outcome and limitations.
- **expected_outcome:** Rule is satisfied, not applicable with reason, or recorded as unresolved/blocked; no silent assumption.
- **limitations:** This rule does not prove system-wide correctness or independent quality-gate acceptance.
- **owner_skill:** `software-construction.api-integration-contract-engineer`
- **profile_constraints:** Apply only to supported/explicitly resolved Profiles; conflicting Profiles block automatic resolution.
- **change_policy:** Rule semantics change only through versioned impact analysis and compatibility review.

## software-construction.api-integration-contract-engineer::compatibility — Compatibility

- **rule_id:** `software-construction.api-integration-contract-engineer::compatibility`
- **rule_version:** `1.0.0`
- **requirement_type:** `Normative / Project Rule`
- **requirement:** Published contracts MUST define compatibility and deprecation policy; breaking changes require impact analysis and migration path.
- **applicability:** Applies when the skill handles this concern; select by project scope and resolved Profiles.
- **verification_method:** Inspect source artifacts and output; compare to relevant upstream contract; run schema/tool checks where applicable; record any unverified layer.
- **evidence_requirements:** Rule ID, affected artifact/location, source refs, decision/requirement refs, method, tool/version if used, outcome and limitations.
- **expected_outcome:** Rule is satisfied, not applicable with reason, or recorded as unresolved/blocked; no silent assumption.
- **limitations:** This rule does not prove system-wide correctness or independent quality-gate acceptance.
- **owner_skill:** `software-construction.api-integration-contract-engineer`
- **profile_constraints:** Apply only to supported/explicitly resolved Profiles; conflicting Profiles block automatic resolution.
- **change_policy:** Rule semantics change only through versioned impact analysis and compatibility review.

## software-construction.api-integration-contract-engineer::async-delivery-semantics — Async delivery semantics

- **rule_id:** `software-construction.api-integration-contract-engineer::async-delivery-semantics`
- **rule_version:** `1.0.0`
- **requirement_type:** `Best Practice`
- **requirement:** Event contracts MUST state ordering, delivery, duplication, retry, schema evolution and correlation assumptions when applicable.
- **applicability:** Applies when the skill handles this concern; select by project scope and resolved Profiles.
- **verification_method:** Inspect source artifacts and output; compare to relevant upstream contract; run schema/tool checks where applicable; record any unverified layer.
- **evidence_requirements:** Rule ID, affected artifact/location, source refs, decision/requirement refs, method, tool/version if used, outcome and limitations.
- **expected_outcome:** Rule is satisfied, not applicable with reason, or recorded as unresolved/blocked; no silent assumption.
- **limitations:** This rule does not prove system-wide correctness or independent quality-gate acceptance.
- **owner_skill:** `software-construction.api-integration-contract-engineer`
- **profile_constraints:** Apply only to supported/explicitly resolved Profiles; conflicting Profiles block automatic resolution.
- **change_policy:** Rule semantics change only through versioned impact analysis and compatibility review.

## software-construction.api-integration-contract-engineer::consumer-examples — Consumer examples

- **rule_id:** `software-construction.api-integration-contract-engineer::consumer-examples`
- **rule_version:** `1.0.0`
- **requirement_type:** `Best Practice`
- **requirement:** Each critical operation/message SHOULD have valid positive and negative examples and consumer-facing semantics.
- **applicability:** Applies when the skill handles this concern; select by project scope and resolved Profiles.
- **verification_method:** Inspect source artifacts and output; compare to relevant upstream contract; run schema/tool checks where applicable; record any unverified layer.
- **evidence_requirements:** Rule ID, affected artifact/location, source refs, decision/requirement refs, method, tool/version if used, outcome and limitations.
- **expected_outcome:** Rule is satisfied, not applicable with reason, or recorded as unresolved/blocked; no silent assumption.
- **limitations:** This rule does not prove system-wide correctness or independent quality-gate acceptance.
- **owner_skill:** `software-construction.api-integration-contract-engineer`
- **profile_constraints:** Apply only to supported/explicitly resolved Profiles; conflicting Profiles block automatic resolution.
- **change_policy:** Rule semantics change only through versioned impact analysis and compatibility review.

## software-construction.api-integration-contract-engineer::no-implementation-claim — No implementation claim

- **rule_id:** `software-construction.api-integration-contract-engineer::no-implementation-claim`
- **rule_version:** `1.0.0`
- **requirement_type:** `Normative`
- **requirement:** Spec validation MUST NOT be represented as proof that providers/consumers implement or enforce the contract.
- **applicability:** Applies when the skill handles this concern; select by project scope and resolved Profiles.
- **verification_method:** Inspect source artifacts and output; compare to relevant upstream contract; run schema/tool checks where applicable; record any unverified layer.
- **evidence_requirements:** Rule ID, affected artifact/location, source refs, decision/requirement refs, method, tool/version if used, outcome and limitations.
- **expected_outcome:** Rule is satisfied, not applicable with reason, or recorded as unresolved/blocked; no silent assumption.
- **limitations:** This rule does not prove system-wide correctness or independent quality-gate acceptance.
- **owner_skill:** `software-construction.api-integration-contract-engineer`
- **profile_constraints:** Apply only to supported/explicitly resolved Profiles; conflicting Profiles block automatic resolution.
- **change_policy:** Rule semantics change only through versioned impact analysis and compatibility review.

## software-construction.api-integration-contract-engineer::tool-compatibility — Tool compatibility

- **rule_id:** `software-construction.api-integration-contract-engineer::tool-compatibility`
- **rule_version:** `1.0.0`
- **requirement_type:** `Best Practice`
- **requirement:** Chosen generators, validators and codegen MUST be checked against the exact specification version and supported feature set.
- **applicability:** Applies when the skill handles this concern; select by project scope and resolved Profiles.
- **verification_method:** Inspect source artifacts and output; compare to relevant upstream contract; run schema/tool checks where applicable; record any unverified layer.
- **evidence_requirements:** Rule ID, affected artifact/location, source refs, decision/requirement refs, method, tool/version if used, outcome and limitations.
- **expected_outcome:** Rule is satisfied, not applicable with reason, or recorded as unresolved/blocked; no silent assumption.
- **limitations:** This rule does not prove system-wide correctness or independent quality-gate acceptance.
- **owner_skill:** `software-construction.api-integration-contract-engineer`
- **profile_constraints:** Apply only to supported/explicitly resolved Profiles; conflicting Profiles block automatic resolution.
- **change_policy:** Rule semantics change only through versioned impact analysis and compatibility review.

## P1-03 Normalization Footer

- Canonical required rule fields (v1.2.0): rule_id, rule_version, requirement_type, requirement, applicability, verification_method, evidence_requirements, expected_outcome, limitations, owner_skill, profile_constraints, change_policy.
- Legacy field names may remain for readability but MUST map to the canonical fields above.
- Source of truth: this catalog + referenced standards/contracts. No rule may weaken binding security/legal/contractual constraints.
