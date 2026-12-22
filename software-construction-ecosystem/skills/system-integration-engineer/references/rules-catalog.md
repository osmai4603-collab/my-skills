# Rules Catalog — System Integration Engineer

**Catalog version:** `1.0.0`  
**Rule namespace:** `software-construction.system-integration-engineer::`  
**Decision source of truth:** this catalog plus the pinned project standards/decisions referenced per rule.

Rules are versioned individually. Applicability must be evaluated before enforcement. Where a rule cannot be verified from available evidence, report `NOT VERIFIED` with the missing evidence; never assume compliance.

## Contract-first integration

- **rule_id:** `software-construction.system-integration-engineer::contract-first`
- **rule_version:** `1.0.0`
- **requirement_type:** `Normative`
- **applicability:** All integrations.
- **requirement:** Every interface must reference an authoritative versioned contract or an approved exception.
- **verification_method:** Inspect the applicable input/output artifacts and validate against the resolved project Profile; record method, scope and result.
- **expected_outcome:** Contract IDs/versions and schema/test results.
- **evidence_requirements:** Contract IDs/versions and schema/test results.
- **limitations:** Contract validation does not prove provider runtime behavior.
- **source_references:** See `source-register.md`; select and pin the exact source version applicable to the project.
- **change_policy:** Changes require version increment, rationale, impact analysis and review; breaking ownership/rule semantics require a major version.
- **owner_skill:** `system-integration-engineer`
- **profile_constraints:** Apply only to declared/supported profiles; unresolved conflicts block.

### Boundary preservation

- **rule_id:** `software-construction.system-integration-engineer::boundary-preservation`
- **rule_version:** `1.0.0`
- **requirement_type:** `Normative`
- **applicability:** Cross-module/service integration.
- **requirement:** Adapters must preserve bounded-context ownership and translate foreign semantics at boundaries.
- **verification_method:** Inspect the applicable input/output artifacts and validate against the resolved project Profile; record method, scope and result.
- **expected_outcome:** Architecture refs, mapping rationale and code refs.
- **evidence_requirements:** Architecture refs, mapping rationale and code refs.
- **limitations:** Does not prove architecture fitness.
- **source_references:** See `source-register.md`; select and pin the exact source version applicable to the project.
- **change_policy:** Changes require version increment, rationale, impact analysis and review; breaking ownership/rule semantics require a major version.
- **owner_skill:** `system-integration-engineer`
- **profile_constraints:** Apply only to declared/supported profiles; unresolved conflicts block.

### Idempotency and duplicate handling

- **rule_id:** `software-construction.system-integration-engineer::idempotency`
- **rule_version:** `1.0.0`
- **requirement_type:** `Normative`
- **applicability:** Retries, callbacks, at-least-once delivery or replay.
- **requirement:** Where delivery can repeat, define deduplication/idempotency key scope and duplicate outcomes.
- **verification_method:** Inspect the applicable input/output artifacts and validate against the resolved project Profile; record method, scope and result.
- **expected_outcome:** Repeated-delivery tests and stable outcomes.
- **evidence_requirements:** Repeated-delivery tests and stable outcomes.
- **limitations:** Exactly-once claims need precise end-to-end proof.
- **source_references:** See `source-register.md`; select and pin the exact source version applicable to the project.
- **change_policy:** Changes require version increment, rationale, impact analysis and review; breaking ownership/rule semantics require a major version.
- **owner_skill:** `system-integration-engineer`
- **profile_constraints:** Apply only to declared/supported profiles; unresolved conflicts block.

### Delivery and ordering semantics

- **rule_id:** `software-construction.system-integration-engineer::delivery-semantics`
- **rule_version:** `1.0.0`
- **requirement_type:** `Normative`
- **applicability:** Async/event/batch flows.
- **requirement:** Acknowledgement, ordering and retry assumptions must match the approved provider/broker semantics.
- **verification_method:** Inspect the applicable input/output artifacts and validate against the resolved project Profile; record method, scope and result.
- **expected_outcome:** Configuration and ordering/retry tests.
- **evidence_requirements:** Configuration and ordering/retry tests.
- **limitations:** Guarantees vary by product/version.
- **source_references:** See `source-register.md`; select and pin the exact source version applicable to the project.
- **change_policy:** Changes require version increment, rationale, impact analysis and review; breaking ownership/rule semantics require a major version.
- **owner_skill:** `system-integration-engineer`
- **profile_constraints:** Apply only to declared/supported profiles; unresolved conflicts block.

### Bounded timeout and retries

- **rule_id:** `software-construction.system-integration-engineer::timeouts-retries`
- **rule_version:** `1.0.0`
- **requirement_type:** `Best Practice`
- **applicability:** Remote calls and retrying jobs.
- **requirement:** Timeout and retry policies must be coordinated, bounded and safe for side effects.
- **verification_method:** Inspect the applicable input/output artifacts and validate against the resolved project Profile; record method, scope and result.
- **expected_outcome:** Timeout matrix and failure tests.
- **evidence_requirements:** Timeout matrix and failure tests.
- **limitations:** Does not establish production capacity.
- **source_references:** See `source-register.md`; select and pin the exact source version applicable to the project.
- **change_policy:** Changes require version increment, rationale, impact analysis and review; breaking ownership/rule semantics require a major version.
- **owner_skill:** `system-integration-engineer`
- **profile_constraints:** Apply only to declared/supported profiles; unresolved conflicts block.

### Explicit data mapping

- **rule_id:** `software-construction.system-integration-engineer::mapping-explicitness`
- **rule_version:** `1.0.0`
- **requirement_type:** `Normative`
- **applicability:** Cross-system data mapping.
- **requirement:** Mappings, nullability, units, identifiers and ownership must trace to approved data contracts.
- **verification_method:** Inspect the applicable input/output artifacts and validate against the resolved project Profile; record method, scope and result.
- **expected_outcome:** Mapping specification and vectors.
- **evidence_requirements:** Mapping specification and vectors.
- **limitations:** Does not own canonical field meaning.
- **source_references:** See `source-register.md`; select and pin the exact source version applicable to the project.
- **change_policy:** Changes require version increment, rationale, impact analysis and review; breaking ownership/rule semantics require a major version.
- **owner_skill:** `system-integration-engineer`
- **profile_constraints:** Apply only to declared/supported profiles; unresolved conflicts block.

### Failure isolation and recovery

- **rule_id:** `software-construction.system-integration-engineer::failure-isolation`
- **rule_version:** `1.0.0`
- **requirement_type:** `Normative`
- **applicability:** Multi-step/distributed flows.
- **requirement:** Failures must have defined retry, quarantine, compensation or manual recovery behavior.
- **verification_method:** Inspect the applicable input/output artifacts and validate against the resolved project Profile; record method, scope and result.
- **expected_outcome:** Failure tests and recovery notes.
- **evidence_requirements:** Failure tests and recovery notes.
- **limitations:** Compensation is not distributed atomicity.
- **source_references:** See `source-register.md`; select and pin the exact source version applicable to the project.
- **change_policy:** Changes require version increment, rationale, impact analysis and review; breaking ownership/rule semantics require a major version.
- **owner_skill:** `system-integration-engineer`
- **profile_constraints:** Apply only to declared/supported profiles; unresolved conflicts block.

### Trust-boundary enforcement

- **rule_id:** `software-construction.system-integration-engineer::security-boundary`
- **rule_version:** `1.0.0`
- **requirement_type:** `Normative`
- **applicability:** Cross-trust-boundary integrations.
- **requirement:** Apply approved identity, authorization, validation, transport and data-sharing controls at boundaries.
- **verification_method:** Inspect the applicable input/output artifacts and validate against the resolved project Profile; record method, scope and result.
- **expected_outcome:** Security decision refs and redacted tests.
- **evidence_requirements:** Security decision refs and redacted tests.
- **limitations:** No security audit verdict.
- **source_references:** See `source-register.md`; select and pin the exact source version applicable to the project.
- **change_policy:** Changes require version increment, rationale, impact analysis and review; breaking ownership/rule semantics require a major version.
- **owner_skill:** `system-integration-engineer`
- **profile_constraints:** Apply only to declared/supported profiles; unresolved conflicts block.

### Correlation propagation

- **rule_id:** `software-construction.system-integration-engineer::trace-propagation`
- **rule_version:** `1.0.0`
- **requirement_type:** `Best Practice`
- **applicability:** Multi-hop integrations.
- **requirement:** Correlation/trace context must propagate or be deliberately translated across supported hops.
- **verification_method:** Inspect the applicable input/output artifacts and validate against the resolved project Profile; record method, scope and result.
- **expected_outcome:** Trace samples and propagation tests.
- **evidence_requirements:** Trace samples and propagation tests.
- **limitations:** Telemetry does not prove operations readiness.
- **source_references:** See `source-register.md`; select and pin the exact source version applicable to the project.
- **change_policy:** Changes require version increment, rationale, impact analysis and review; breaking ownership/rule semantics require a major version.
- **owner_skill:** `system-integration-engineer`
- **profile_constraints:** Apply only to declared/supported profiles; unresolved conflicts block.

### External side-effect authorization

- **rule_id:** `software-construction.system-integration-engineer::side-effect-approval`
- **rule_version:** `1.0.0`
- **requirement_type:** `Normative`
- **applicability:** Externally consequential actions.
- **requirement:** Partner calls with real effects and production writes require action-specific approval.
- **verification_method:** Inspect the applicable input/output artifacts and validate against the resolved project Profile; record method, scope and result.
- **expected_outcome:** Approval and environment refs.
- **evidence_requirements:** Approval and environment refs.
- **limitations:** Dry-run is not live proof.
- **source_references:** See `source-register.md`; select and pin the exact source version applicable to the project.
- **change_policy:** Changes require version increment, rationale, impact analysis and review; breaking ownership/rule semantics require a major version.
- **owner_skill:** `system-integration-engineer`
- **profile_constraints:** Apply only to declared/supported profiles; unresolved conflicts block.

## P1-04 Normalization Footer

- Canonical required rule fields (v1.2.0): rule_id, rule_version, requirement_type, requirement, applicability, verification_method, evidence_requirements, expected_outcome, limitations, owner_skill, profile_constraints, change_policy.
- Legacy field names may remain for readability but MUST map to the canonical fields above.
- Source of truth: this catalog + referenced standards/contracts. No QG pass/fail verdict ownership unless explicitly assigned to an independent audit skill.
