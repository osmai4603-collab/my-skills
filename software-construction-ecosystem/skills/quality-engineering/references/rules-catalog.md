# Rules Catalog — Quality Engineering

**Catalog version:** `1.0.0`  
**Rule namespace:** `software-construction.quality-engineering::`  
**Decision source of truth:** this catalog plus the pinned project standards/decisions referenced per rule.

Rules are versioned individually. Applicability must be evaluated before enforcement. Where a rule cannot be verified from available evidence, report `NOT VERIFIED` with the missing evidence; never assume compliance.

### Risk-based strategy

- **rule_id:** `software-construction.quality-engineering::risk-based-strategy`
- **rule_version:** `1.0.0`
- **type:** `Normative`
- **applicability:** All test planning.
- **requirement:** Test depth must follow business impact, likelihood, change surface and detectability assumptions.
- **verification:** Inspect the applicable input/output artifacts and validate against the resolved project Profile; record method, scope and result.
- **expected_outcome:** Risk rationale, test map and scope.
- **evidence:** Risk rationale, test map and scope.
- **limitations:** Depends on stakeholder risk inputs.
- **source:** See `source-register.md`; select and pin the exact source version applicable to the project.
- **change_policy:** Changes require version increment, rationale, impact analysis and review; breaking ownership/rule semantics require a major version.

### Requirement traceability

- **rule_id:** `software-construction.quality-engineering::requirement-traceability`
- **rule_version:** `1.0.0`
- **type:** `Normative`
- **applicability:** Requirements-driven work.
- **requirement:** Critical acceptance criteria and invariants must map to stable test IDs.
- **verification:** Inspect the applicable input/output artifacts and validate against the resolved project Profile; record method, scope and result.
- **expected_outcome:** RTM links and test IDs.
- **evidence:** RTM links and test IDs.
- **limitations:** Traceability alone does not prove test adequacy.
- **source:** See `source-register.md`; select and pin the exact source version applicable to the project.
- **change_policy:** Changes require version increment, rationale, impact analysis and review; breaking ownership/rule semantics require a major version.

### Test layer ownership

- **rule_id:** `software-construction.quality-engineering::test-ownership`
- **rule_version:** `1.0.0`
- **type:** `Best Practice`
- **applicability:** Multi-layer or multi-team systems.
- **requirement:** Each test identifies target boundary and owner to prevent gaps/duplication.
- **verification:** Inspect the applicable input/output artifacts and validate against the resolved project Profile; record method, scope and result.
- **expected_outcome:** Test inventory/ownership metadata.
- **evidence:** Test inventory/ownership metadata.
- **limitations:** No single test pyramid suits all systems.
- **source:** See `source-register.md`; select and pin the exact source version applicable to the project.
- **change_policy:** Changes require version increment, rationale, impact analysis and review; breaking ownership/rule semantics require a major version.

### Determinism and isolation

- **rule_id:** `software-construction.quality-engineering::determinism`
- **rule_version:** `1.0.0`
- **type:** `Normative`
- **applicability:** Automated test suites.
- **requirement:** Control or isolate time, randomness, network and shared-state dependencies.
- **verification:** Inspect the applicable input/output artifacts and validate against the resolved project Profile; record method, scope and result.
- **expected_outcome:** Repeat runs and isolation evidence.
- **evidence:** Repeat runs and isolation evidence.
- **limitations:** Repeated pass does not prove race freedom.
- **source:** See `source-register.md`; select and pin the exact source version applicable to the project.
- **change_policy:** Changes require version increment, rationale, impact analysis and review; breaking ownership/rule semantics require a major version.

### Test data safety

- **rule_id:** `software-construction.quality-engineering::test-data-safety`
- **rule_version:** `1.0.0`
- **type:** `Normative`
- **applicability:** All test data.
- **requirement:** Use synthetic or explicitly approved data; minimize personal/customer data in fixtures and reports.
- **verification:** Inspect the applicable input/output artifacts and validate against the resolved project Profile; record method, scope and result.
- **expected_outcome:** Data provenance and redaction notes.
- **evidence:** Data provenance and redaction notes.
- **limitations:** Synthetic data may not match production distributions.
- **source:** See `source-register.md`; select and pin the exact source version applicable to the project.
- **change_policy:** Changes require version increment, rationale, impact analysis and review; breaking ownership/rule semantics require a major version.

### Contract testing

- **rule_id:** `software-construction.quality-engineering::contract-tests`
- **rule_version:** `1.0.0`
- **type:** `Normative`
- **applicability:** API/event/partner contracts.
- **requirement:** Test provider/consumer behavior against versioned contracts and relevant semantics.
- **verification:** Inspect the applicable input/output artifacts and validate against the resolved project Profile; record method, scope and result.
- **expected_outcome:** Contract refs and test vectors.
- **evidence:** Contract refs and test vectors.
- **limitations:** Schema validity alone is not behavioral compatibility.
- **source:** See `source-register.md`; select and pin the exact source version applicable to the project.
- **change_policy:** Changes require version increment, rationale, impact analysis and review; breaking ownership/rule semantics require a major version.

### Flaky test governance

- **rule_id:** `software-construction.quality-engineering::flaky-test-governance`
- **rule_version:** `1.0.0`
- **type:** `Normative`
- **applicability:** Intermittent tests.
- **requirement:** Track intermittent tests; quarantine/retry must not conceal failures or inflate pass rates.
- **verification:** Inspect the applicable input/output artifacts and validate against the resolved project Profile; record method, scope and result.
- **expected_outcome:** Repeat evidence, issue, owner and expiry.
- **evidence:** Repeat evidence, issue, owner and expiry.
- **limitations:** Rerun pass does not erase initial failure.
- **source:** See `source-register.md`; select and pin the exact source version applicable to the project.
- **change_policy:** Changes require version increment, rationale, impact analysis and review; breaking ownership/rule semantics require a major version.

### Coverage interpretation

- **rule_id:** `software-construction.quality-engineering::coverage-honesty`
- **rule_version:** `1.0.0`
- **type:** `Normative`
- **applicability:** When metrics reported.
- **requirement:** Name coverage type, denominator and exclusions; line coverage is not risk/requirements coverage.
- **verification:** Inspect the applicable input/output artifacts and validate against the resolved project Profile; record method, scope and result.
- **expected_outcome:** Tool version, scope and report.
- **evidence:** Tool version, scope and report.
- **limitations:** Coverage cannot establish correctness.
- **source:** See `source-register.md`; select and pin the exact source version applicable to the project.
- **change_policy:** Changes require version increment, rationale, impact analysis and review; breaking ownership/rule semantics require a major version.

### Execution status semantics

- **rule_id:** `software-construction.quality-engineering::status-semantics`
- **rule_version:** `1.0.0`
- **type:** `Normative`
- **applicability:** Always.
- **requirement:** Passed, failed, skipped, blocked and not-assessed must remain distinct.
- **verification:** Inspect the applicable input/output artifacts and validate against the resolved project Profile; record method, scope and result.
- **expected_outcome:** Commands and execution report.
- **evidence:** Commands and execution report.
- **limitations:** No execution evidence means Not Assessed.
- **source:** See `source-register.md`; select and pin the exact source version applicable to the project.
- **change_policy:** Changes require version increment, rationale, impact analysis and review; breaking ownership/rule semantics require a major version.

### Audit independence

- **rule_id:** `software-construction.quality-engineering::audit-independence`
- **rule_version:** `1.0.0`
- **type:** `Normative`
- **applicability:** Always.
- **requirement:** QE creates tests/evidence but must not issue QG-3 or other QG verdicts.
- **verification:** Inspect the applicable input/output artifacts and validate against the resolved project Profile; record method, scope and result.
- **expected_outcome:** Handoff and evidence refs.
- **evidence:** Handoff and evidence refs.
- **limitations:** Self-testing is not independent certification.
- **source:** See `source-register.md`; select and pin the exact source version applicable to the project.
- **change_policy:** Changes require version increment, rationale, impact analysis and review; breaking ownership/rule semantics require a major version.
