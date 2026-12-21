# Rules Catalog — Platform Delivery Engineering

**Catalog version:** `1.0.0`  
**Rule namespace:** `software-construction.platform-delivery-engineering::`  
**Decision source of truth:** this catalog plus the pinned project standards/decisions referenced per rule.

Rules are versioned individually. Applicability must be evaluated before enforcement. Where a rule cannot be verified from available evidence, report `NOT VERIFIED` with the missing evidence; never assume compliance.

### Pipeline as code

- **rule_id:** `software-construction.platform-delivery-engineering::pipeline-as-code`
- **rule_version:** `1.0.0`
- **type:** `Best Practice`
- **applicability:** Pipeline changes.
- **requirement:** Delivery workflows must be versioned, reviewable and scoped to declared repos/environments.
- **verification:** Inspect the applicable input/output artifacts and validate against the resolved project Profile; record method, scope and result.
- **expected_outcome:** Workflow refs and validation results.
- **evidence:** Workflow refs and validation results.
- **limitations:** Does not protect against compromised runners.
- **source:** See `source-register.md`; select and pin the exact source version applicable to the project.
- **change_policy:** Changes require version increment, rationale, impact analysis and review; breaking ownership/rule semantics require a major version.

### Pinned build inputs

- **rule_id:** `software-construction.platform-delivery-engineering::pinned-inputs`
- **rule_version:** `1.0.0`
- **type:** `Normative`
- **applicability:** Build/package.
- **requirement:** Declare and pin/constrain toolchain and dependency inputs according to release policy.
- **verification:** Inspect the applicable input/output artifacts and validate against the resolved project Profile; record method, scope and result.
- **expected_outcome:** Versions, lockfiles and build metadata.
- **evidence:** Versions, lockfiles and build metadata.
- **limitations:** Bit-identical builds may not always be possible.
- **source:** See `source-register.md`; select and pin the exact source version applicable to the project.
- **change_policy:** Changes require version increment, rationale, impact analysis and review; breaking ownership/rule semantics require a major version.

### Artifact identity continuity

- **rule_id:** `software-construction.platform-delivery-engineering::artifact-identity`
- **rule_version:** `1.0.0`
- **type:** `Normative`
- **applicability:** Publish/promotion.
- **requirement:** The artifact tested must be the artifact promoted; trace digest/version through stages.
- **verification:** Inspect the applicable input/output artifacts and validate against the resolved project Profile; record method, scope and result.
- **expected_outcome:** Digest, provenance and promotion record.
- **evidence:** Digest, provenance and promotion record.
- **limitations:** Does not prove artifact defect-free.
- **source:** See `source-register.md`; select and pin the exact source version applicable to the project.
- **change_policy:** Changes require version increment, rationale, impact analysis and review; breaking ownership/rule semantics require a major version.

### Runner least privilege

- **rule_id:** `software-construction.platform-delivery-engineering::runner-least-privilege`
- **rule_version:** `1.0.0`
- **type:** `Normative`
- **applicability:** CI/CD execution.
- **requirement:** Runners and pipeline identities use minimal permissions and isolated trust zones.
- **verification:** Inspect the applicable input/output artifacts and validate against the resolved project Profile; record method, scope and result.
- **expected_outcome:** Permission model and runner config.
- **evidence:** Permission model and runner config.
- **limitations:** Provider-specific controls need validation.
- **source:** See `source-register.md`; select and pin the exact source version applicable to the project.
- **change_policy:** Changes require version increment, rationale, impact analysis and review; breaking ownership/rule semantics require a major version.

### Secret reference only

- **rule_id:** `software-construction.platform-delivery-engineering::secret-reference`
- **rule_version:** `1.0.0`
- **type:** `Normative`
- **applicability:** Pipeline secrets.
- **requirement:** Pipelines reference managed secrets; never store or print secret values.
- **verification:** Inspect the applicable input/output artifacts and validate against the resolved project Profile; record method, scope and result.
- **expected_outcome:** Masked references and redacted logs.
- **evidence:** Masked references and redacted logs.
- **limitations:** Masking is not least privilege.
- **source:** See `source-register.md`; select and pin the exact source version applicable to the project.
- **change_policy:** Changes require version increment, rationale, impact analysis and review; breaking ownership/rule semantics require a major version.

### Artifact provenance

- **rule_id:** `software-construction.platform-delivery-engineering::provenance`
- **rule_version:** `1.0.0`
- **type:** `Best Practice`
- **applicability:** Supply-chain scope.
- **requirement:** Capture source revision, build process, dependencies and required provenance/signature evidence.
- **verification:** Inspect the applicable input/output artifacts and validate against the resolved project Profile; record method, scope and result.
- **expected_outcome:** SBOM/attestation/signature refs.
- **evidence:** SBOM/attestation/signature refs.
- **limitations:** Signing alone does not establish trust.
- **source:** See `source-register.md`; select and pin the exact source version applicable to the project.
- **change_policy:** Changes require version increment, rationale, impact analysis and review; breaking ownership/rule semantics require a major version.

### Environment separation

- **rule_id:** `software-construction.platform-delivery-engineering::environment-separation`
- **rule_version:** `1.0.0`
- **type:** `Normative`
- **applicability:** Multiple environments.
- **requirement:** Separate environment-specific settings/identities and control promotion between environments.
- **verification:** Inspect the applicable input/output artifacts and validate against the resolved project Profile; record method, scope and result.
- **expected_outcome:** Environment mapping and approval records.
- **evidence:** Environment mapping and approval records.
- **limitations:** Does not prove network isolation.
- **source:** See `source-register.md`; select and pin the exact source version applicable to the project.
- **change_policy:** Changes require version increment, rationale, impact analysis and review; breaking ownership/rule semantics require a major version.

### IaC plan safety

- **rule_id:** `software-construction.platform-delivery-engineering::iac-plan-safety`
- **rule_version:** `1.0.0`
- **type:** `Normative`
- **applicability:** IaC.
- **requirement:** Expose reviewable plan/diff and flag destructive/replacement actions before apply.
- **verification:** Inspect the applicable input/output artifacts and validate against the resolved project Profile; record method, scope and result.
- **expected_outcome:** Plan, scope and approval ref.
- **evidence:** Plan, scope and approval ref.
- **limitations:** Plan can drift before apply; re-plan required.
- **source:** See `source-register.md`; select and pin the exact source version applicable to the project.
- **change_policy:** Changes require version increment, rationale, impact analysis and review; breaking ownership/rule semantics require a major version.

### Release recovery

- **rule_id:** `software-construction.platform-delivery-engineering::release-recovery`
- **rule_version:** `1.0.0`
- **type:** `Normative`
- **applicability:** Release workflows.
- **requirement:** Define rollout health criteria, recovery triggers and stateful migration constraints.
- **verification:** Inspect the applicable input/output artifacts and validate against the resolved project Profile; record method, scope and result.
- **expected_outcome:** Recovery plan and non-prod test evidence.
- **evidence:** Recovery plan and non-prod test evidence.
- **limitations:** Some changes are not reversible.
- **source:** See `source-register.md`; select and pin the exact source version applicable to the project.
- **change_policy:** Changes require version increment, rationale, impact analysis and review; breaking ownership/rule semantics require a major version.

### Deployment authorization

- **rule_id:** `software-construction.platform-delivery-engineering::deployment-approval`
- **rule_version:** `1.0.0`
- **type:** `Normative`
- **applicability:** Externally consequential delivery.
- **requirement:** Production deployment, publication and destructive infrastructure changes require action-specific approval.
- **verification:** Inspect the applicable input/output artifacts and validate against the resolved project Profile; record method, scope and result.
- **expected_outcome:** Approval ID, environment and artifact digest.
- **evidence:** Approval ID, environment and artifact digest.
- **limitations:** Pipeline build request is not production authorization.
- **source:** See `source-register.md`; select and pin the exact source version applicable to the project.
- **change_policy:** Changes require version increment, rationale, impact analysis and review; breaking ownership/rule semantics require a major version.

### Technical delivery audit boundary

- **rule_id:** `software-construction.platform-delivery-engineering::qg4-boundary`
- **rule_version:** `1.0.0`
- **type:** `Normative`
- **applicability:** Always.
- **requirement:** QG-4 exclusively owns technical-readiness verdicts.
- **verification:** Inspect the applicable input/output artifacts and validate against the resolved project Profile; record method, scope and result.
- **expected_outcome:** Artifact/build/release evidence handoff.
- **evidence:** Artifact/build/release evidence handoff.
- **limitations:** Pipeline success is not readiness certification.
- **source:** See `source-register.md`; select and pin the exact source version applicable to the project.
- **change_policy:** Changes require version increment, rationale, impact analysis and review; breaking ownership/rule semantics require a major version.
