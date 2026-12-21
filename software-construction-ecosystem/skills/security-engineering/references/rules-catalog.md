# Rules Catalog — Security Engineering

**Catalog version:** `1.0.0`  
**Rule namespace:** `software-construction.security-engineering::`  
**Decision source of truth:** this catalog plus the pinned project standards/decisions referenced per rule.

Rules are versioned individually. Applicability must be evaluated before enforcement. Where a rule cannot be verified from available evidence, report `NOT VERIFIED` with the missing evidence; never assume compliance.

### Threat model scope

- **rule_id:** `software-construction.security-engineering::threat-scope`
- **rule_version:** `1.0.0`
- **type:** `Normative`
- **applicability:** All threat modeling.
- **requirement:** Threat models identify system version, assets, actors, trust boundaries, exclusions and assumptions.
- **verification:** Inspect the applicable input/output artifacts and validate against the resolved project Profile; record method, scope and result.
- **expected_outcome:** Scope record and architecture refs.
- **evidence:** Scope record and architecture refs.
- **limitations:** Coverage depends on system discovery quality.
- **source:** See `source-register.md`; select and pin the exact source version applicable to the project.
- **change_policy:** Changes require version increment, rationale, impact analysis and review; breaking ownership/rule semantics require a major version.

### Trust boundary explicitness

- **rule_id:** `software-construction.security-engineering::trust-boundaries`
- **rule_version:** `1.0.0`
- **type:** `Normative`
- **applicability:** User/service/external connections.
- **requirement:** Every transition across trust boundaries identifies identity, authorization, validation and confidentiality assumptions.
- **verification:** Inspect the applicable input/output artifacts and validate against the resolved project Profile; record method, scope and result.
- **expected_outcome:** Boundary diagrams and decision refs.
- **evidence:** Boundary diagrams and decision refs.
- **limitations:** Does not prove runtime enforcement.
- **source:** See `source-register.md`; select and pin the exact source version applicable to the project.
- **change_policy:** Changes require version increment, rationale, impact analysis and review; breaking ownership/rule semantics require a major version.

### Least privilege

- **rule_id:** `software-construction.security-engineering::least-privilege`
- **rule_version:** `1.0.0`
- **type:** `Normative`
- **applicability:** Identity/access control.
- **requirement:** Controls limit identities/actions to justified permissions with explicit deny behavior and owner.
- **verification:** Inspect the applicable input/output artifacts and validate against the resolved project Profile; record method, scope and result.
- **expected_outcome:** Role/action matrix and tests.
- **evidence:** Role/action matrix and tests.
- **limitations:** Runtime enforcement needs implementation validation.
- **source:** See `source-register.md`; select and pin the exact source version applicable to the project.
- **change_policy:** Changes require version increment, rationale, impact analysis and review; breaking ownership/rule semantics require a major version.

### Secret protection

- **rule_id:** `software-construction.security-engineering::secret-lifecycle`
- **rule_version:** `1.0.0`
- **type:** `Normative`
- **applicability:** Credentials/keys/tokens.
- **requirement:** Secrets use approved storage, delivery, rotation and logging controls; values are not copied into artifacts.
- **verification:** Inspect the applicable input/output artifacts and validate against the resolved project Profile; record method, scope and result.
- **expected_outcome:** Redacted config refs and tests.
- **evidence:** Redacted config refs and tests.
- **limitations:** Scanning cannot prove universal absence.
- **source:** See `source-register.md`; select and pin the exact source version applicable to the project.
- **change_policy:** Changes require version increment, rationale, impact analysis and review; breaking ownership/rule semantics require a major version.

### Input and output trust

- **rule_id:** `software-construction.security-engineering::input-validation`
- **rule_version:** `1.0.0`
- **type:** `Normative`
- **applicability:** External/inter-service/user content.
- **requirement:** Validate untrusted inputs at correct boundaries and encode outputs for their consuming context.
- **verification:** Inspect the applicable input/output artifacts and validate against the resolved project Profile; record method, scope and result.
- **expected_outcome:** Boundary tests and safe error evidence.
- **evidence:** Boundary tests and safe error evidence.
- **limitations:** Encoding is context-specific.
- **source:** See `source-register.md`; select and pin the exact source version applicable to the project.
- **change_policy:** Changes require version increment, rationale, impact analysis and review; breaking ownership/rule semantics require a major version.

### Cryptographic governance

- **rule_id:** `software-construction.security-engineering::crypto-governance`
- **rule_version:** `1.0.0`
- **type:** `Normative`
- **applicability:** Crypto and key management.
- **requirement:** Choose cryptographic mechanisms only from approved policy and verified platform support.
- **verification:** Inspect the applicable input/output artifacts and validate against the resolved project Profile; record method, scope and result.
- **expected_outcome:** Policy ref, algorithm/config and rationale.
- **evidence:** Policy ref, algorithm/config and rationale.
- **limitations:** No legal/export approval implied.
- **source:** See `source-register.md`; select and pin the exact source version applicable to the project.
- **change_policy:** Changes require version increment, rationale, impact analysis and review; breaking ownership/rule semantics require a major version.

### Supply-chain security

- **rule_id:** `software-construction.security-engineering::supply-chain-controls`
- **rule_version:** `1.0.0`
- **type:** `Best Practice`
- **applicability:** Dependencies/build pipeline.
- **requirement:** Address dependency provenance, vulnerability response and build integrity with explicit owners and evidence.
- **verification:** Inspect the applicable input/output artifacts and validate against the resolved project Profile; record method, scope and result.
- **expected_outcome:** SBOM/provenance/scanning refs.
- **evidence:** SBOM/provenance/scanning refs.
- **limitations:** Scanners have bounded database/ecosystem coverage.
- **source:** See `source-register.md`; select and pin the exact source version applicable to the project.
- **change_policy:** Changes require version increment, rationale, impact analysis and review; breaking ownership/rule semantics require a major version.

### Secure logging

- **rule_id:** `software-construction.security-engineering::secure-logging`
- **rule_version:** `1.0.0`
- **type:** `Normative`
- **applicability:** Logs, audit events and errors.
- **requirement:** Logs/errors/security events exclude secrets and unnecessary personal data while preserving useful signals.
- **verification:** Inspect the applicable input/output artifacts and validate against the resolved project Profile; record method, scope and result.
- **expected_outcome:** Redacted sample and field policy.
- **evidence:** Redacted sample and field policy.
- **limitations:** Logging alone is not detection capability.
- **source:** See `source-register.md`; select and pin the exact source version applicable to the project.
- **change_policy:** Changes require version increment, rationale, impact analysis and review; breaking ownership/rule semantics require a major version.

### Security test authorization

- **rule_id:** `software-construction.security-engineering::test-authority`
- **rule_version:** `1.0.0`
- **type:** `Normative`
- **applicability:** Dynamic/active security testing.
- **requirement:** Active testing stays within written target/method/environment scope and explicit approval.
- **verification:** Inspect the applicable input/output artifacts and validate against the resolved project Profile; record method, scope and result.
- **expected_outcome:** Approval, target allowlist and test plan.
- **evidence:** Approval, target allowlist and test plan.
- **limitations:** Tool access is not permission.
- **source:** See `source-register.md`; select and pin the exact source version applicable to the project.
- **change_policy:** Changes require version increment, rationale, impact analysis and review; breaking ownership/rule semantics require a major version.

### Risk acceptance ownership

- **rule_id:** `software-construction.security-engineering::risk-owner`
- **rule_version:** `1.0.0`
- **type:** `Normative`
- **applicability:** Residual risk/exceptions.
- **requirement:** Security Engineering documents risk; designated governance authority alone accepts risk or grants waiver.
- **verification:** Inspect the applicable input/output artifacts and validate against the resolved project Profile; record method, scope and result.
- **expected_outcome:** Risk record and approver ref.
- **evidence:** Risk record and approver ref.
- **limitations:** No risk appetite decision.
- **source:** See `source-register.md`; select and pin the exact source version applicable to the project.
- **change_policy:** Changes require version increment, rationale, impact analysis and review; breaking ownership/rule semantics require a major version.

### Independent security verdict

- **rule_id:** `software-construction.security-engineering::qg-independence`
- **rule_version:** `1.0.0`
- **type:** `Normative`
- **applicability:** Always.
- **requirement:** QG-6 retains all independent security findings, gate verdicts and audit decisions.
- **verification:** Inspect the applicable input/output artifacts and validate against the resolved project Profile; record method, scope and result.
- **expected_outcome:** Handoff and control evidence.
- **evidence:** Handoff and control evidence.
- **limitations:** Design review is not independent audit.
- **source:** See `source-register.md`; select and pin the exact source version applicable to the project.
- **change_policy:** Changes require version increment, rationale, impact analysis and review; breaking ownership/rule semantics require a major version.
