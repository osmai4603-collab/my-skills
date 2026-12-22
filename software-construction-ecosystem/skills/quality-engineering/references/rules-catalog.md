# Rules Catalog — Quality Engineering

**Catalog version:** `1.0.0`  
**Rule namespace:** `software-construction.quality-engineering::`  
**Decision source of truth:** this catalog plus the pinned project standards/decisions referenced per rule.

Rules are versioned individually. Applicability must be evaluated before enforcement. Where a rule cannot be verified from available evidence, report `NOT VERIFIED` with the missing evidence; never assume compliance.

## Risk-based strategy

- **rule_id:** `software-construction.quality-engineering::risk-based-strategy`
- **rule_version:** `1.0.0`
- **requirement_type:** `Normative`
- **applicability:** All test planning.
- **requirement:** Test depth must follow business impact, likelihood, change surface and detectability assumptions.
- **verification_method:** Inspect the applicable input/output artifacts and validate against the resolved project Profile; record method, scope and result.
- **expected_outcome:** Risk rationale, test map and scope.
- **evidence_requirements:** Risk rationale, test map and scope.
- **limitations:** Depends on stakeholder risk inputs.
- **source_references:** See `source-register.md`; select and pin the exact source version applicable to the project.
- **change_policy:** Changes require version increment, rationale, impact analysis and review; breaking ownership/rule semantics require a major version.
- **owner_skill:** `quality-engineering`
- **profile_constraints:** Apply only to declared/supported profiles; unresolved conflicts block.

### Requirement traceability

- **rule_id:** `software-construction.quality-engineering::requirement-traceability`
- **rule_version:** `1.0.0`
- **requirement_type:** `Normative`
- **applicability:** Requirements-driven work.
- **requirement:** Critical acceptance criteria and invariants must map to stable test IDs.
- **verification_method:** Inspect the applicable input/output artifacts and validate against the resolved project Profile; record method, scope and result.
- **expected_outcome:** RTM links and test IDs.
- **evidence_requirements:** RTM links and test IDs.
- **limitations:** Traceability alone does not prove test adequacy.
- **source_references:** See `source-register.md`; select and pin the exact source version applicable to the project.
- **change_policy:** Changes require version increment, rationale, impact analysis and review; breaking ownership/rule semantics require a major version.
- **owner_skill:** `quality-engineering`
- **profile_constraints:** Apply only to declared/supported profiles; unresolved conflicts block.

### Test layer ownership

- **rule_id:** `software-construction.quality-engineering::test-ownership`
- **rule_version:** `1.0.0`
- **requirement_type:** `Best Practice`
- **applicability:** Multi-layer or multi-team systems.
- **requirement:** Each test identifies target boundary and owner to prevent gaps/duplication.
- **verification_method:** Inspect the applicable input/output artifacts and validate against the resolved project Profile; record method, scope and result.
- **expected_outcome:** Test inventory/ownership metadata.
- **evidence_requirements:** Test inventory/ownership metadata.
- **limitations:** No single test pyramid suits all systems.
- **source_references:** See `source-register.md`; select and pin the exact source version applicable to the project.
- **change_policy:** Changes require version increment, rationale, impact analysis and review; breaking ownership/rule semantics require a major version.
- **owner_skill:** `quality-engineering`
- **profile_constraints:** Apply only to declared/supported profiles; unresolved conflicts block.

### Determinism and isolation

- **rule_id:** `software-construction.quality-engineering::determinism`
- **rule_version:** `1.0.0`
- **requirement_type:** `Normative`
- **applicability:** Automated test suites.
- **requirement:** Control or isolate time, randomness, network and shared-state dependencies.
- **verification_method:** Inspect the applicable input/output artifacts and validate against the resolved project Profile; record method, scope and result.
- **expected_outcome:** Repeat runs and isolation evidence.
- **evidence_requirements:** Repeat runs and isolation evidence.
- **limitations:** Repeated pass does not prove race freedom.
- **source_references:** See `source-register.md`; select and pin the exact source version applicable to the project.
- **change_policy:** Changes require version increment, rationale, impact analysis and review; breaking ownership/rule semantics require a major version.
- **owner_skill:** `quality-engineering`
- **profile_constraints:** Apply only to declared/supported profiles; unresolved conflicts block.

### Test data safety

- **rule_id:** `software-construction.quality-engineering::test-data-safety`
- **rule_version:** `1.0.0`
- **requirement_type:** `Normative`
- **applicability:** All test data.
- **requirement:** Use synthetic or explicitly approved data; minimize personal/customer data in fixtures and reports.
- **verification_method:** Inspect the applicable input/output artifacts and validate against the resolved project Profile; record method, scope and result.
- **expected_outcome:** Data provenance and redaction notes.
- **evidence_requirements:** Data provenance and redaction notes.
- **limitations:** Synthetic data may not match production distributions.
- **source_references:** See `source-register.md`; select and pin the exact source version applicable to the project.
- **change_policy:** Changes require version increment, rationale, impact analysis and review; breaking ownership/rule semantics require a major version.
- **owner_skill:** `quality-engineering`
- **profile_constraints:** Apply only to declared/supported profiles; unresolved conflicts block.

### Contract testing

- **rule_id:** `software-construction.quality-engineering::contract-tests`
- **rule_version:** `1.0.0`
- **requirement_type:** `Normative`
- **applicability:** API/event/partner contracts.
- **requirement:** Test provider/consumer behavior against versioned contracts and relevant semantics.
- **verification_method:** Inspect the applicable input/output artifacts and validate against the resolved project Profile; record method, scope and result.
- **expected_outcome:** Contract refs and test vectors.
- **evidence_requirements:** Contract refs and test vectors.
- **limitations:** Schema validity alone is not behavioral compatibility.
- **source_references:** See `source-register.md`; select and pin the exact source version applicable to the project.
- **change_policy:** Changes require version increment, rationale, impact analysis and review; breaking ownership/rule semantics require a major version.
- **owner_skill:** `quality-engineering`
- **profile_constraints:** Apply only to declared/supported profiles; unresolved conflicts block.

### Flaky test governance

- **rule_id:** `software-construction.quality-engineering::flaky-test-governance`
- **rule_version:** `1.0.0`
- **requirement_type:** `Normative`
- **applicability:** Intermittent tests.
- **requirement:** Track intermittent tests; quarantine/retry must not conceal failures or inflate pass rates.
- **verification_method:** Inspect the applicable input/output artifacts and validate against the resolved project Profile; record method, scope and result.
- **expected_outcome:** Repeat evidence, issue, owner and expiry.
- **evidence_requirements:** Repeat evidence, issue, owner and expiry.
- **limitations:** Rerun pass does not erase initial failure.
- **source_references:** See `source-register.md`; select and pin the exact source version applicable to the project.
- **change_policy:** Changes require version increment, rationale, impact analysis and review; breaking ownership/rule semantics require a major version.
- **owner_skill:** `quality-engineering`
- **profile_constraints:** Apply only to declared/supported profiles; unresolved conflicts block.

### Coverage interpretation

- **rule_id:** `software-construction.quality-engineering::coverage-honesty`
- **rule_version:** `1.0.0`
- **requirement_type:** `Normative`
- **applicability:** When metrics reported.
- **requirement:** Name coverage type, denominator and exclusions; line coverage is not risk/requirements coverage.
- **verification_method:** Inspect the applicable input/output artifacts and validate against the resolved project Profile; record method, scope and result.
- **expected_outcome:** Tool version, scope and report.
- **evidence_requirements:** Tool version, scope and report.
- **limitations:** Coverage cannot establish correctness.
- **source_references:** See `source-register.md`; select and pin the exact source version applicable to the project.
- **change_policy:** Changes require version increment, rationale, impact analysis and review; breaking ownership/rule semantics require a major version.
- **owner_skill:** `quality-engineering`
- **profile_constraints:** Apply only to declared/supported profiles; unresolved conflicts block.

### Execution status semantics

- **rule_id:** `software-construction.quality-engineering::status-semantics`
- **rule_version:** `1.0.0`
- **requirement_type:** `Normative`
- **applicability:** Always.
- **requirement:** Passed, failed, skipped, blocked and not-assessed must remain distinct.
- **verification_method:** Inspect the applicable input/output artifacts and validate against the resolved project Profile; record method, scope and result.
- **expected_outcome:** Commands and execution report.
- **evidence_requirements:** Commands and execution report.
- **limitations:** No execution evidence means Not Assessed.
- **source_references:** See `source-register.md`; select and pin the exact source version applicable to the project.
- **change_policy:** Changes require version increment, rationale, impact analysis and review; breaking ownership/rule semantics require a major version.
- **owner_skill:** `quality-engineering`
- **profile_constraints:** Apply only to declared/supported profiles; unresolved conflicts block.

### Audit independence

- **rule_id:** `software-construction.quality-engineering::audit-independence`
- **rule_version:** `1.0.0`
- **requirement_type:** `Normative`
- **applicability:** Always.
- **requirement:** QE creates tests/evidence but must not issue QG-3 or other QG verdicts.
- **verification_method:** Inspect the applicable input/output artifacts and validate against the resolved project Profile; record method, scope and result.
- **expected_outcome:** Handoff and evidence refs.
- **evidence_requirements:** Handoff and evidence refs.
- **limitations:** Self-testing is not independent certification.
- **source_references:** See `source-register.md`; select and pin the exact source version applicable to the project.
- **change_policy:** Changes require version increment, rationale, impact analysis and review; breaking ownership/rule semantics require a major version.
- **owner_skill:** `quality-engineering`
- **profile_constraints:** Apply only to declared/supported profiles; unresolved conflicts block.

## P1-04 Normalization Footer

- Canonical required rule fields (v1.2.0): rule_id, rule_version, requirement_type, requirement, applicability, verification_method, evidence_requirements, expected_outcome, limitations, owner_skill, profile_constraints, change_policy.
- Legacy field names may remain for readability but MUST map to the canonical fields above.
- Source of truth: this catalog + referenced standards/contracts. No QG pass/fail verdict ownership unless explicitly assigned to an independent audit skill.
