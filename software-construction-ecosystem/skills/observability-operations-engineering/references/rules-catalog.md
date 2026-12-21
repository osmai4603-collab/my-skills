# Rules Catalog — Observability & Operations Engineering

**Catalog version:** `1.0.0`  
**Rule namespace:** `software-construction.observability-operations-engineering::`  
**Decision source of truth:** this catalog plus the pinned project standards/decisions referenced per rule.

Rules are versioned individually. Applicability must be evaluated before enforcement. Where a rule cannot be verified from available evidence, report `NOT VERIFIED` with the missing evidence; never assume compliance.

### Stable service identity

- **rule_id:** `software-construction.observability-operations-engineering::service-identity`
- **rule_version:** `1.0.0`
- **type:** `Normative`
- **applicability:** All instrumented services.
- **requirement:** Telemetry identifies service, environment and deployment/version context consistently.
- **verification:** Inspect the applicable input/output artifacts and validate against the resolved project Profile; record method, scope and result.
- **expected_outcome:** Sample logs/metrics/traces and metadata mapping.
- **evidence:** Sample logs/metrics/traces and metadata mapping.
- **limitations:** Wrong metadata invalidates attribution.
- **source:** See `source-register.md`; select and pin the exact source version applicable to the project.
- **change_policy:** Changes require version increment, rationale, impact analysis and review; breaking ownership/rule semantics require a major version.

### Signal actionability

- **rule_id:** `software-construction.observability-operations-engineering::signal-actionability`
- **rule_version:** `1.0.0`
- **type:** `Best Practice`
- **applicability:** Dashboards/alerts.
- **requirement:** Every alert/panel has an operational question, owner and intended action.
- **verification:** Inspect the applicable input/output artifacts and validate against the resolved project Profile; record method, scope and result.
- **expected_outcome:** Signal catalog, owner and runbook.
- **evidence:** Signal catalog, owner and runbook.
- **limitations:** A signal alone does not prove underlying state.
- **source:** See `source-register.md`; select and pin the exact source version applicable to the project.
- **change_policy:** Changes require version increment, rationale, impact analysis and review; breaking ownership/rule semantics require a major version.

### Semantic conventions

- **rule_id:** `software-construction.observability-operations-engineering::semantic-conventions`
- **rule_version:** `1.0.0`
- **type:** `Best Practice`
- **applicability:** OpenTelemetry/compatible telemetry.
- **requirement:** Use adopted telemetry semantic conventions and document justified versioned deviations.
- **verification:** Inspect the applicable input/output artifacts and validate against the resolved project Profile; record method, scope and result.
- **expected_outcome:** Pinned spec/SDK/conventions and mappings.
- **evidence:** Pinned spec/SDK/conventions and mappings.
- **limitations:** Convention stability varies by attribute.
- **source:** See `source-register.md`; select and pin the exact source version applicable to the project.
- **change_policy:** Changes require version increment, rationale, impact analysis and review; breaking ownership/rule semantics require a major version.

### User-outcome SLI

- **rule_id:** `software-construction.observability-operations-engineering::sli-definition`
- **rule_version:** `1.0.0`
- **type:** `Normative`
- **applicability:** Service objectives.
- **requirement:** SLIs specify event population, good/bad classification, data source and time window.
- **verification:** Inspect the applicable input/output artifacts and validate against the resolved project Profile; record method, scope and result.
- **expected_outcome:** Formula, query and recomputation cases.
- **evidence:** Formula, query and recomputation cases.
- **limitations:** Proxy metrics may not reflect user experience.
- **source:** See `source-register.md`; select and pin the exact source version applicable to the project.
- **change_policy:** Changes require version increment, rationale, impact analysis and review; breaking ownership/rule semantics require a major version.

### SLO owner approval

- **rule_id:** `software-construction.observability-operations-engineering::slo-approval`
- **rule_version:** `1.0.0`
- **type:** `Normative`
- **applicability:** SLO proposals/changes.
- **requirement:** SLO target/window requires service/business owner input; proposed and approved targets stay distinct.
- **verification:** Inspect the applicable input/output artifacts and validate against the resolved project Profile; record method, scope and result.
- **expected_outcome:** Owner, rationale, window and approval.
- **evidence:** Owner, rationale, window and approval.
- **limitations:** Proposed SLO is not a contract commitment.
- **source:** See `source-register.md`; select and pin the exact source version applicable to the project.
- **change_policy:** Changes require version increment, rationale, impact analysis and review; breaking ownership/rule semantics require a major version.

### Alert quality

- **rule_id:** `software-construction.observability-operations-engineering::alert-fatigue`
- **rule_version:** `1.0.0`
- **type:** `Best Practice`
- **applicability:** Alert rules.
- **requirement:** Alerts are actionable, owned, severity-defined and linked to response/runbook; avoid noise/duplicates.
- **verification:** Inspect the applicable input/output artifacts and validate against the resolved project Profile; record method, scope and result.
- **expected_outcome:** Rule tests, routing and runbook refs.
- **evidence:** Rule tests, routing and runbook refs.
- **limitations:** Simulation does not prove pager delivery.
- **source:** See `source-register.md`; select and pin the exact source version applicable to the project.
- **change_policy:** Changes require version increment, rationale, impact analysis and review; breaking ownership/rule semantics require a major version.

### Telemetry privacy

- **rule_id:** `software-construction.observability-operations-engineering::telemetry-privacy`
- **rule_version:** `1.0.0`
- **type:** `Normative`
- **applicability:** Logs/traces/metrics.
- **requirement:** Exclude secrets and minimize personal/customer data; enforce retention and access policy.
- **verification:** Inspect the applicable input/output artifacts and validate against the resolved project Profile; record method, scope and result.
- **expected_outcome:** Field allowlist and redacted samples.
- **evidence:** Field allowlist and redacted samples.
- **limitations:** Runtime sampling/redaction needs validation.
- **source:** See `source-register.md`; select and pin the exact source version applicable to the project.
- **change_policy:** Changes require version increment, rationale, impact analysis and review; breaking ownership/rule semantics require a major version.

### Cardinality control

- **rule_id:** `software-construction.observability-operations-engineering::cardinality`
- **rule_version:** `1.0.0`
- **type:** `Best Practice`
- **applicability:** High-volume telemetry.
- **requirement:** Avoid unbounded metric labels and trace attributes; define cardinality/cost guardrails.
- **verification:** Inspect the applicable input/output artifacts and validate against the resolved project Profile; record method, scope and result.
- **expected_outcome:** Label inventory and measurements/estimates.
- **evidence:** Label inventory and measurements/estimates.
- **limitations:** Estimates do not guarantee cost.
- **source:** See `source-register.md`; select and pin the exact source version applicable to the project.
- **change_policy:** Changes require version increment, rationale, impact analysis and review; breaking ownership/rule semantics require a major version.

### Context propagation

- **rule_id:** `software-construction.observability-operations-engineering::context-propagation`
- **rule_version:** `1.0.0`
- **type:** `Normative`
- **applicability:** Multi-hop/async flows.
- **requirement:** Propagate or deliberately translate trace/correlation context across supported boundaries.
- **verification:** Inspect the applicable input/output artifacts and validate against the resolved project Profile; record method, scope and result.
- **expected_outcome:** Trace samples and propagation tests.
- **evidence:** Trace samples and propagation tests.
- **limitations:** Sampling limits trace completeness.
- **source:** See `source-register.md`; select and pin the exact source version applicable to the project.
- **change_policy:** Changes require version increment, rationale, impact analysis and review; breaking ownership/rule semantics require a major version.

### Runbook usability

- **rule_id:** `software-construction.observability-operations-engineering::runbook-usability`
- **rule_version:** `1.0.0`
- **type:** `Normative`
- **applicability:** Operational procedures.
- **requirement:** Runbooks define trigger, prerequisites, safe diagnostics, escalation, mitigation, validation and stop conditions.
- **verification:** Inspect the applicable input/output artifacts and validate against the resolved project Profile; record method, scope and result.
- **expected_outcome:** Walkthrough scenarios and observations.
- **evidence:** Walkthrough scenarios and observations.
- **limitations:** Documentation alone does not prove recovery.
- **source:** See `source-register.md`; select and pin the exact source version applicable to the project.
- **change_policy:** Changes require version increment, rationale, impact analysis and review; breaking ownership/rule semantics require a major version.

### Recovery evidence

- **rule_id:** `software-construction.observability-operations-engineering::recovery-evidence`
- **rule_version:** `1.0.0`
- **type:** `Normative`
- **applicability:** Recovery claims.
- **requirement:** Distinguish designed, reviewed, rehearsed and executed recovery with environment and timing evidence.
- **verification:** Inspect the applicable input/output artifacts and validate against the resolved project Profile; record method, scope and result.
- **expected_outcome:** Exercise record, outcomes and limitations.
- **evidence:** Exercise record, outcomes and limitations.
- **limitations:** Non-production test does not prove production recovery.
- **source:** See `source-register.md`; select and pin the exact source version applicable to the project.
- **change_policy:** Changes require version increment, rationale, impact analysis and review; breaking ownership/rule semantics require a major version.

### Operational audit independence

- **rule_id:** `software-construction.observability-operations-engineering::qg5-boundary`
- **rule_version:** `1.0.0`
- **type:** `Normative`
- **applicability:** Always.
- **requirement:** QG-5 exclusively owns independent operational verdicts.
- **verification:** Inspect the applicable input/output artifacts and validate against the resolved project Profile; record method, scope and result.
- **expected_outcome:** Runbook/telemetry evidence handoff.
- **evidence:** Runbook/telemetry evidence handoff.
- **limitations:** No operational readiness certification.
- **source:** See `source-register.md`; select and pin the exact source version applicable to the project.
- **change_policy:** Changes require version increment, rationale, impact analysis and review; breaking ownership/rule semantics require a major version.
