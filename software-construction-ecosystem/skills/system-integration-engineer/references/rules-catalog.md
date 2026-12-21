# Rules Catalog — System Integration Engineer

**Catalog version:** `1.0.0`  
**Rule namespace:** `software-construction.system-integration-engineer::`  
**Decision source of truth:** this catalog plus the pinned project standards/decisions referenced per rule.

Rules are versioned individually. Applicability must be evaluated before enforcement. Where a rule cannot be verified from available evidence, report `NOT VERIFIED` with the missing evidence; never assume compliance.

### Contract-first integration

- **rule_id:** `software-construction.system-integration-engineer::contract-first`
- **rule_version:** `1.0.0`
- **type:** `Normative`
- **applicability:** All integrations.
- **requirement:** Every interface must reference an authoritative versioned contract or an approved exception.
- **verification:** Inspect the applicable input/output artifacts and validate against the resolved project Profile; record method, scope and result.
- **expected_outcome:** Contract IDs/versions and schema/test results.
- **evidence:** Contract IDs/versions and schema/test results.
- **limitations:** Contract validation does not prove provider runtime behavior.
- **source:** See `source-register.md`; select and pin the exact source version applicable to the project.
- **change_policy:** Changes require version increment, rationale, impact analysis and review; breaking ownership/rule semantics require a major version.

### Boundary preservation

- **rule_id:** `software-construction.system-integration-engineer::boundary-preservation`
- **rule_version:** `1.0.0`
- **type:** `Normative`
- **applicability:** Cross-module/service integration.
- **requirement:** Adapters must preserve bounded-context ownership and translate foreign semantics at boundaries.
- **verification:** Inspect the applicable input/output artifacts and validate against the resolved project Profile; record method, scope and result.
- **expected_outcome:** Architecture refs, mapping rationale and code refs.
- **evidence:** Architecture refs, mapping rationale and code refs.
- **limitations:** Does not prove architecture fitness.
- **source:** See `source-register.md`; select and pin the exact source version applicable to the project.
- **change_policy:** Changes require version increment, rationale, impact analysis and review; breaking ownership/rule semantics require a major version.

### Idempotency and duplicate handling

- **rule_id:** `software-construction.system-integration-engineer::idempotency`
- **rule_version:** `1.0.0`
- **type:** `Normative`
- **applicability:** Retries, callbacks, at-least-once delivery or replay.
- **requirement:** Where delivery can repeat, define deduplication/idempotency key scope and duplicate outcomes.
- **verification:** Inspect the applicable input/output artifacts and validate against the resolved project Profile; record method, scope and result.
- **expected_outcome:** Repeated-delivery tests and stable outcomes.
- **evidence:** Repeated-delivery tests and stable outcomes.
- **limitations:** Exactly-once claims need precise end-to-end proof.
- **source:** See `source-register.md`; select and pin the exact source version applicable to the project.
- **change_policy:** Changes require version increment, rationale, impact analysis and review; breaking ownership/rule semantics require a major version.

### Delivery and ordering semantics

- **rule_id:** `software-construction.system-integration-engineer::delivery-semantics`
- **rule_version:** `1.0.0`
- **type:** `Normative`
- **applicability:** Async/event/batch flows.
- **requirement:** Acknowledgement, ordering and retry assumptions must match the approved provider/broker semantics.
- **verification:** Inspect the applicable input/output artifacts and validate against the resolved project Profile; record method, scope and result.
- **expected_outcome:** Configuration and ordering/retry tests.
- **evidence:** Configuration and ordering/retry tests.
- **limitations:** Guarantees vary by product/version.
- **source:** See `source-register.md`; select and pin the exact source version applicable to the project.
- **change_policy:** Changes require version increment, rationale, impact analysis and review; breaking ownership/rule semantics require a major version.

### Bounded timeout and retries

- **rule_id:** `software-construction.system-integration-engineer::timeouts-retries`
- **rule_version:** `1.0.0`
- **type:** `Best Practice`
- **applicability:** Remote calls and retrying jobs.
- **requirement:** Timeout and retry policies must be coordinated, bounded and safe for side effects.
- **verification:** Inspect the applicable input/output artifacts and validate against the resolved project Profile; record method, scope and result.
- **expected_outcome:** Timeout matrix and failure tests.
- **evidence:** Timeout matrix and failure tests.
- **limitations:** Does not establish production capacity.
- **source:** See `source-register.md`; select and pin the exact source version applicable to the project.
- **change_policy:** Changes require version increment, rationale, impact analysis and review; breaking ownership/rule semantics require a major version.

### Explicit data mapping

- **rule_id:** `software-construction.system-integration-engineer::mapping-explicitness`
- **rule_version:** `1.0.0`
- **type:** `Normative`
- **applicability:** Cross-system data mapping.
- **requirement:** Mappings, nullability, units, identifiers and ownership must trace to approved data contracts.
- **verification:** Inspect the applicable input/output artifacts and validate against the resolved project Profile; record method, scope and result.
- **expected_outcome:** Mapping specification and vectors.
- **evidence:** Mapping specification and vectors.
- **limitations:** Does not own canonical field meaning.
- **source:** See `source-register.md`; select and pin the exact source version applicable to the project.
- **change_policy:** Changes require version increment, rationale, impact analysis and review; breaking ownership/rule semantics require a major version.

### Failure isolation and recovery

- **rule_id:** `software-construction.system-integration-engineer::failure-isolation`
- **rule_version:** `1.0.0`
- **type:** `Normative`
- **applicability:** Multi-step/distributed flows.
- **requirement:** Failures must have defined retry, quarantine, compensation or manual recovery behavior.
- **verification:** Inspect the applicable input/output artifacts and validate against the resolved project Profile; record method, scope and result.
- **expected_outcome:** Failure tests and recovery notes.
- **evidence:** Failure tests and recovery notes.
- **limitations:** Compensation is not distributed atomicity.
- **source:** See `source-register.md`; select and pin the exact source version applicable to the project.
- **change_policy:** Changes require version increment, rationale, impact analysis and review; breaking ownership/rule semantics require a major version.

### Trust-boundary enforcement

- **rule_id:** `software-construction.system-integration-engineer::security-boundary`
- **rule_version:** `1.0.0`
- **type:** `Normative`
- **applicability:** Cross-trust-boundary integrations.
- **requirement:** Apply approved identity, authorization, validation, transport and data-sharing controls at boundaries.
- **verification:** Inspect the applicable input/output artifacts and validate against the resolved project Profile; record method, scope and result.
- **expected_outcome:** Security decision refs and redacted tests.
- **evidence:** Security decision refs and redacted tests.
- **limitations:** No security audit verdict.
- **source:** See `source-register.md`; select and pin the exact source version applicable to the project.
- **change_policy:** Changes require version increment, rationale, impact analysis and review; breaking ownership/rule semantics require a major version.

### Correlation propagation

- **rule_id:** `software-construction.system-integration-engineer::trace-propagation`
- **rule_version:** `1.0.0`
- **type:** `Best Practice`
- **applicability:** Multi-hop integrations.
- **requirement:** Correlation/trace context must propagate or be deliberately translated across supported hops.
- **verification:** Inspect the applicable input/output artifacts and validate against the resolved project Profile; record method, scope and result.
- **expected_outcome:** Trace samples and propagation tests.
- **evidence:** Trace samples and propagation tests.
- **limitations:** Telemetry does not prove operations readiness.
- **source:** See `source-register.md`; select and pin the exact source version applicable to the project.
- **change_policy:** Changes require version increment, rationale, impact analysis and review; breaking ownership/rule semantics require a major version.

### External side-effect authorization

- **rule_id:** `software-construction.system-integration-engineer::side-effect-approval`
- **rule_version:** `1.0.0`
- **type:** `Normative`
- **applicability:** Externally consequential actions.
- **requirement:** Partner calls with real effects and production writes require action-specific approval.
- **verification:** Inspect the applicable input/output artifacts and validate against the resolved project Profile; record method, scope and result.
- **expected_outcome:** Approval and environment refs.
- **evidence:** Approval and environment refs.
- **limitations:** Dry-run is not live proof.
- **source:** See `source-register.md`; select and pin the exact source version applicable to the project.
- **change_policy:** Changes require version increment, rationale, impact analysis and review; breaking ownership/rule semantics require a major version.
