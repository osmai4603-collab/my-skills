# Rules Catalog — Data Architecture Engineer

Skill: `software-construction.data-architecture-engineer` · Version: `0.1.0` · Source of truth for skill-specific rules.

Each rule carries an ID, version, requirement type, applicability, expected outcome, verification method, evidence expectations, limitations and change policy. The rule set is a project-independent baseline; project-specific policy may add constraints but must not weaken binding legal/security/contractual requirements.

## software-construction.data-architecture-engineer::domain-semantic-authority — Domain semantic authority

- **rule_id:** `software-construction.data-architecture-engineer::domain-semantic-authority`
- **rule_version:** `1.0.0`
- **requirement_type:** `Normative / Project Rule`
- **requirement:** Business meaning, ownership and invariants MUST trace to approved domain artifacts; data design MUST NOT redefine them.
- **applicability:** Applies when the skill handles this concern; select by project scope and resolved Profiles.
- **verification_method:** Inspect source artifacts and output; compare to relevant upstream contract; run schema/tool checks where applicable; record any unverified layer.
- **evidence_requirements:** Rule ID, affected artifact/location, source refs, decision/requirement refs, method, tool/version if used, outcome and limitations.
- **expected_outcome:** Rule is satisfied, not applicable with reason, or recorded as unresolved/blocked; no silent assumption.
- **limitations:** This rule does not prove system-wide correctness or independent quality-gate acceptance.
- **owner_skill:** `software-construction.data-architecture-engineer`
- **profile_constraints:** Apply only to supported/explicitly resolved Profiles; conflicting Profiles block automatic resolution.
- **change_policy:** Rule semantics change only through versioned impact analysis and compatibility review.

## software-construction.data-architecture-engineer::progressive-modeling — Progressive modeling

- **rule_id:** `software-construction.data-architecture-engineer::progressive-modeling`
- **rule_version:** `1.0.0`
- **requirement_type:** `Best Practice`
- **requirement:** Conceptual and logical models SHOULD precede physical design; deviations need an explicit reason.
- **applicability:** Applies when the skill handles this concern; select by project scope and resolved Profiles.
- **verification_method:** Inspect source artifacts and output; compare to relevant upstream contract; run schema/tool checks where applicable; record any unverified layer.
- **evidence_requirements:** Rule ID, affected artifact/location, source refs, decision/requirement refs, method, tool/version if used, outcome and limitations.
- **expected_outcome:** Rule is satisfied, not applicable with reason, or recorded as unresolved/blocked; no silent assumption.
- **limitations:** This rule does not prove system-wide correctness or independent quality-gate acceptance.
- **owner_skill:** `software-construction.data-architecture-engineer`
- **profile_constraints:** Apply only to supported/explicitly resolved Profiles; conflicting Profiles block automatic resolution.
- **change_policy:** Rule semantics change only through versioned impact analysis and compatibility review.

## software-construction.data-architecture-engineer::data-ownership — Data ownership

- **rule_id:** `software-construction.data-architecture-engineer::data-ownership`
- **rule_version:** `1.0.0`
- **requirement_type:** `Project-Specific Rule`
- **requirement:** Every persistent data domain MUST identify its owning bounded context and system of record or explicitly remain unresolved.
- **applicability:** Applies when the skill handles this concern; select by project scope and resolved Profiles.
- **verification_method:** Inspect source artifacts and output; compare to relevant upstream contract; run schema/tool checks where applicable; record any unverified layer.
- **evidence_requirements:** Rule ID, affected artifact/location, source refs, decision/requirement refs, method, tool/version if used, outcome and limitations.
- **expected_outcome:** Rule is satisfied, not applicable with reason, or recorded as unresolved/blocked; no silent assumption.
- **limitations:** This rule does not prove system-wide correctness or independent quality-gate acceptance.
- **owner_skill:** `software-construction.data-architecture-engineer`
- **profile_constraints:** Apply only to supported/explicitly resolved Profiles; conflicting Profiles block automatic resolution.
- **change_policy:** Rule semantics change only through versioned impact analysis and compatibility review.

## software-construction.data-architecture-engineer::integrity-enforcement — Integrity enforcement

- **rule_id:** `software-construction.data-architecture-engineer::integrity-enforcement`
- **rule_version:** `1.0.0`
- **requirement_type:** `Best Practice`
- **requirement:** Each critical invariant MUST identify its enforcement layer: database constraint, transaction, application/domain, or documented combination.
- **applicability:** Applies when the skill handles this concern; select by project scope and resolved Profiles.
- **verification_method:** Inspect source artifacts and output; compare to relevant upstream contract; run schema/tool checks where applicable; record any unverified layer.
- **evidence_requirements:** Rule ID, affected artifact/location, source refs, decision/requirement refs, method, tool/version if used, outcome and limitations.
- **expected_outcome:** Rule is satisfied, not applicable with reason, or recorded as unresolved/blocked; no silent assumption.
- **limitations:** This rule does not prove system-wide correctness or independent quality-gate acceptance.
- **owner_skill:** `software-construction.data-architecture-engineer`
- **profile_constraints:** Apply only to supported/explicitly resolved Profiles; conflicting Profiles block automatic resolution.
- **change_policy:** Rule semantics change only through versioned impact analysis and compatibility review.

## software-construction.data-architecture-engineer::type-and-precision-semantics — Type and precision semantics

- **rule_id:** `software-construction.data-architecture-engineer::type-and-precision-semantics`
- **rule_version:** `1.0.0`
- **requirement_type:** `Best Practice`
- **requirement:** Numeric precision, currency, timezone, date/time, identifier, nullability and encoding semantics MUST be explicit for material fields.
- **applicability:** Applies when the skill handles this concern; select by project scope and resolved Profiles.
- **verification_method:** Inspect source artifacts and output; compare to relevant upstream contract; run schema/tool checks where applicable; record any unverified layer.
- **evidence_requirements:** Rule ID, affected artifact/location, source refs, decision/requirement refs, method, tool/version if used, outcome and limitations.
- **expected_outcome:** Rule is satisfied, not applicable with reason, or recorded as unresolved/blocked; no silent assumption.
- **limitations:** This rule does not prove system-wide correctness or independent quality-gate acceptance.
- **owner_skill:** `software-construction.data-architecture-engineer`
- **profile_constraints:** Apply only to supported/explicitly resolved Profiles; conflicting Profiles block automatic resolution.
- **change_policy:** Rule semantics change only through versioned impact analysis and compatibility review.

## software-construction.data-architecture-engineer::keys-and-relationships — Keys and relationships

- **rule_id:** `software-construction.data-architecture-engineer::keys-and-relationships`
- **rule_version:** `1.0.0`
- **requirement_type:** `Best Practice`
- **requirement:** Primary/alternate keys, referential behavior, uniqueness and lifecycle of identifiers MUST be designed and documented.
- **applicability:** Applies when the skill handles this concern; select by project scope and resolved Profiles.
- **verification_method:** Inspect source artifacts and output; compare to relevant upstream contract; run schema/tool checks where applicable; record any unverified layer.
- **evidence_requirements:** Rule ID, affected artifact/location, source refs, decision/requirement refs, method, tool/version if used, outcome and limitations.
- **expected_outcome:** Rule is satisfied, not applicable with reason, or recorded as unresolved/blocked; no silent assumption.
- **limitations:** This rule does not prove system-wide correctness or independent quality-gate acceptance.
- **owner_skill:** `software-construction.data-architecture-engineer`
- **profile_constraints:** Apply only to supported/explicitly resolved Profiles; conflicting Profiles block automatic resolution.
- **change_policy:** Rule semantics change only through versioned impact analysis and compatibility review.

## software-construction.data-architecture-engineer::normalization-and-denormalization — Normalization and denormalization

- **rule_id:** `software-construction.data-architecture-engineer::normalization-and-denormalization`
- **rule_version:** `1.0.0`
- **requirement_type:** `Best Practice`
- **requirement:** Normalization is the default reasoning baseline; denormalization MUST cite read/write workload, consistency impact and repair/update strategy.
- **applicability:** Applies when the skill handles this concern; select by project scope and resolved Profiles.
- **verification_method:** Inspect source artifacts and output; compare to relevant upstream contract; run schema/tool checks where applicable; record any unverified layer.
- **evidence_requirements:** Rule ID, affected artifact/location, source refs, decision/requirement refs, method, tool/version if used, outcome and limitations.
- **expected_outcome:** Rule is satisfied, not applicable with reason, or recorded as unresolved/blocked; no silent assumption.
- **limitations:** This rule does not prove system-wide correctness or independent quality-gate acceptance.
- **owner_skill:** `software-construction.data-architecture-engineer`
- **profile_constraints:** Apply only to supported/explicitly resolved Profiles; conflicting Profiles block automatic resolution.
- **change_policy:** Rule semantics change only through versioned impact analysis and compatibility review.

## software-construction.data-architecture-engineer::index-justification — Index justification

- **rule_id:** `software-construction.data-architecture-engineer::index-justification`
- **rule_version:** `1.0.0`
- **requirement_type:** `Best Practice`
- **requirement:** Each proposed index MUST reference query patterns, cardinality/selectivity assumptions, write cost and a validation approach.
- **applicability:** Applies when the skill handles this concern; select by project scope and resolved Profiles.
- **verification_method:** Inspect source artifacts and output; compare to relevant upstream contract; run schema/tool checks where applicable; record any unverified layer.
- **evidence_requirements:** Rule ID, affected artifact/location, source refs, decision/requirement refs, method, tool/version if used, outcome and limitations.
- **expected_outcome:** Rule is satisfied, not applicable with reason, or recorded as unresolved/blocked; no silent assumption.
- **limitations:** This rule does not prove system-wide correctness or independent quality-gate acceptance.
- **owner_skill:** `software-construction.data-architecture-engineer`
- **profile_constraints:** Apply only to supported/explicitly resolved Profiles; conflicting Profiles block automatic resolution.
- **change_policy:** Rule semantics change only through versioned impact analysis and compatibility review.

## software-construction.data-architecture-engineer::transaction-consistency — Transaction consistency

- **rule_id:** `software-construction.data-architecture-engineer::transaction-consistency`
- **rule_version:** `1.0.0`
- **requirement_type:** `Best Practice`
- **requirement:** Operations preserving invariants MUST identify transaction boundary, isolation/concurrency assumptions, conflict behavior and retry implications.
- **applicability:** Applies when the skill handles this concern; select by project scope and resolved Profiles.
- **verification_method:** Inspect source artifacts and output; compare to relevant upstream contract; run schema/tool checks where applicable; record any unverified layer.
- **evidence_requirements:** Rule ID, affected artifact/location, source refs, decision/requirement refs, method, tool/version if used, outcome and limitations.
- **expected_outcome:** Rule is satisfied, not applicable with reason, or recorded as unresolved/blocked; no silent assumption.
- **limitations:** This rule does not prove system-wide correctness or independent quality-gate acceptance.
- **owner_skill:** `software-construction.data-architecture-engineer`
- **profile_constraints:** Apply only to supported/explicitly resolved Profiles; conflicting Profiles block automatic resolution.
- **change_policy:** Rule semantics change only through versioned impact analysis and compatibility review.

## software-construction.data-architecture-engineer::data-lifecycle — Data lifecycle

- **rule_id:** `software-construction.data-architecture-engineer::data-lifecycle`
- **rule_version:** `1.0.0`
- **requirement_type:** `Normative / Project Rule`
- **requirement:** Retention, archival, deletion, history and audit requirements MUST be addressed when data classification or business lifecycle requires them.
- **applicability:** Applies when the skill handles this concern; select by project scope and resolved Profiles.
- **verification_method:** Inspect source artifacts and output; compare to relevant upstream contract; run schema/tool checks where applicable; record any unverified layer.
- **evidence_requirements:** Rule ID, affected artifact/location, source refs, decision/requirement refs, method, tool/version if used, outcome and limitations.
- **expected_outcome:** Rule is satisfied, not applicable with reason, or recorded as unresolved/blocked; no silent assumption.
- **limitations:** This rule does not prove system-wide correctness or independent quality-gate acceptance.
- **owner_skill:** `software-construction.data-architecture-engineer`
- **profile_constraints:** Apply only to supported/explicitly resolved Profiles; conflicting Profiles block automatic resolution.
- **change_policy:** Rule semantics change only through versioned impact analysis and compatibility review.

## software-construction.data-architecture-engineer::privacy-and-minimization — Privacy and minimization

- **rule_id:** `software-construction.data-architecture-engineer::privacy-and-minimization`
- **rule_version:** `1.0.0`
- **requirement_type:** `Normative / Project Rule`
- **requirement:** Data collection and persistence MUST be limited to authorized purpose; sensitive fields require classification and handling constraints.
- **applicability:** Applies when the skill handles this concern; select by project scope and resolved Profiles.
- **verification_method:** Inspect source artifacts and output; compare to relevant upstream contract; run schema/tool checks where applicable; record any unverified layer.
- **evidence_requirements:** Rule ID, affected artifact/location, source refs, decision/requirement refs, method, tool/version if used, outcome and limitations.
- **expected_outcome:** Rule is satisfied, not applicable with reason, or recorded as unresolved/blocked; no silent assumption.
- **limitations:** This rule does not prove system-wide correctness or independent quality-gate acceptance.
- **owner_skill:** `software-construction.data-architecture-engineer`
- **profile_constraints:** Apply only to supported/explicitly resolved Profiles; conflicting Profiles block automatic resolution.
- **change_policy:** Rule semantics change only through versioned impact analysis and compatibility review.

## software-construction.data-architecture-engineer::schema-evolution — Schema evolution

- **rule_id:** `software-construction.data-architecture-engineer::schema-evolution`
- **rule_version:** `1.0.0`
- **requirement_type:** `Best Practice`
- **requirement:** Migration plans MUST describe compatibility, ordering, backfill, validation, deployment sequencing and failure/recovery conditions.
- **applicability:** Applies when the skill handles this concern; select by project scope and resolved Profiles.
- **verification_method:** Inspect source artifacts and output; compare to relevant upstream contract; run schema/tool checks where applicable; record any unverified layer.
- **evidence_requirements:** Rule ID, affected artifact/location, source refs, decision/requirement refs, method, tool/version if used, outcome and limitations.
- **expected_outcome:** Rule is satisfied, not applicable with reason, or recorded as unresolved/blocked; no silent assumption.
- **limitations:** This rule does not prove system-wide correctness or independent quality-gate acceptance.
- **owner_skill:** `software-construction.data-architecture-engineer`
- **profile_constraints:** Apply only to supported/explicitly resolved Profiles; conflicting Profiles block automatic resolution.
- **change_policy:** Rule semantics change only through versioned impact analysis and compatibility review.

## software-construction.data-architecture-engineer::tenant-isolation — Tenant isolation

- **rule_id:** `software-construction.data-architecture-engineer::tenant-isolation`
- **rule_version:** `1.0.0`
- **requirement_type:** `Project-Specific Rule`
- **requirement:** Multi-tenant data MUST define tenant key, isolation boundary, cross-tenant access assumptions and integrity protections.
- **applicability:** Applies when the skill handles this concern; select by project scope and resolved Profiles.
- **verification_method:** Inspect source artifacts and output; compare to relevant upstream contract; run schema/tool checks where applicable; record any unverified layer.
- **evidence_requirements:** Rule ID, affected artifact/location, source refs, decision/requirement refs, method, tool/version if used, outcome and limitations.
- **expected_outcome:** Rule is satisfied, not applicable with reason, or recorded as unresolved/blocked; no silent assumption.
- **limitations:** This rule does not prove system-wide correctness or independent quality-gate acceptance.
- **owner_skill:** `software-construction.data-architecture-engineer`
- **profile_constraints:** Apply only to supported/explicitly resolved Profiles; conflicting Profiles block automatic resolution.
- **change_policy:** Rule semantics change only through versioned impact analysis and compatibility review.

## software-construction.data-architecture-engineer::evidence-and-assumptions — Evidence and assumptions

- **rule_id:** `software-construction.data-architecture-engineer::evidence-and-assumptions`
- **rule_version:** `1.0.0`
- **requirement_type:** `Normative`
- **requirement:** Unknown workloads or unapproved requirements MUST remain assumptions/open decisions; do not fabricate capacity or retention figures.
- **applicability:** Applies when the skill handles this concern; select by project scope and resolved Profiles.
- **verification_method:** Inspect source artifacts and output; compare to relevant upstream contract; run schema/tool checks where applicable; record any unverified layer.
- **evidence_requirements:** Rule ID, affected artifact/location, source refs, decision/requirement refs, method, tool/version if used, outcome and limitations.
- **expected_outcome:** Rule is satisfied, not applicable with reason, or recorded as unresolved/blocked; no silent assumption.
- **limitations:** This rule does not prove system-wide correctness or independent quality-gate acceptance.
- **owner_skill:** `software-construction.data-architecture-engineer`
- **profile_constraints:** Apply only to supported/explicitly resolved Profiles; conflicting Profiles block automatic resolution.
- **change_policy:** Rule semantics change only through versioned impact analysis and compatibility review.

## P1-03 Normalization Footer

- Canonical required rule fields (v1.2.0): rule_id, rule_version, requirement_type, requirement, applicability, verification_method, evidence_requirements, expected_outcome, limitations, owner_skill, profile_constraints, change_policy.
- Legacy field names may remain for readability but MUST map to the canonical fields above.
- Source of truth: this catalog + referenced standards/contracts. No rule may weaken binding security/legal/contractual constraints.
