# Evidence & Requirement Verification Standard

**Owner:** `software-construction.system-requirements-engineer` · **Version:** `1.0.0`

## Evidence record minimum

For each source/evidence item, capture:

- `source_id` / `evidence_id` and stable reference.
- Source type: stakeholder statement, workshop decision, observation, policy, contract, system/interface behavior, metric, test result or other declared type.
- Origin/owner role, collection date/time and relevant source version.
- Collection method and scope/context.
- Exact supporting excerpt, observation or measurement summary (redacted when needed).
- Confidence/strength and known limitations, conflicts or freshness concerns.
- Related need, requirement, decision and rule IDs.

## Evidence hierarchy and interpretation

1. Applicable laws, regulations, executed contracts and binding organizational policies, as confirmed by the responsible authority.
2. Approved product/system baselines and signed decisions.
3. Approved standards and official specifications applicable to the project and version.
4. Current operational procedures, observed behavior and verified system/interface evidence.
5. Stakeholder statements and workshop notes, with role/authority stated.
6. Analyst inference, industry practice and illustrative examples.

This is an evidence-weighting guide, not an automatic conflict resolver. An observed system behavior may be unintended; a stakeholder statement may be a proposal rather than policy; a document may be obsolete. Preserve conflicts and seek an authorized decision.

## Requirement verification methods

- `test`: execute a defined test and compare the observed result with the criterion.
- `inspection`: inspect a document, artifact, record, log or configuration.
- `analysis`: calculate or reason from defined inputs and assumptions.
- `demonstration`: show the observable behavior to the authorized reviewer.
- `measurement`: measure a quantitative property under recorded conditions.
- `simulation`: simulate a defined scenario where real execution is unavailable or unsafe.

Method names do not prove verification. Record method, environment/conditions, result, evidence reference, limitations and verification status.

## Quality attribute catalogue

Only include quality attributes relevant to the context. Each measurable NFR should specify a metric, target, conditions, measurement method and any necessary population/window/percentile.

| Attribute | Candidate measures / dimensions | Common conditions to state |
|---|---|---|
| Performance | response time, throughput, processing latency | workload, concurrency, payload, percentile, environment |
| Capacity & scalability | active users, requests/sec, data volume, growth rate | peak vs average, growth horizon, resource envelope |
| Availability | service availability, planned/unplanned downtime | measurement window, exclusions, service boundary |
| Reliability | failure rate, successful completion, MTBF/MTTR where appropriate | workload, operating period, failure definition |
| Resilience & recovery | RTO, RPO, recovery success, failover time | failure scenarios, recovery scope, backup assumptions |
| Security | authentication, authorization, auditability, security objectives | threat context, identities, assets, trust boundary; controls referred to security owner |
| Privacy | collection minimization, purpose, retention, data subject rights | data categories, jurisdiction, processing purpose; legal applicability owner |
| Usability | task success, error rate, completion time, user satisfaction | user group, task, test method, sample |
| Accessibility | conformance target, task operability, assistive technology behavior | standard/version, conformance level, platform and user needs |
| Interoperability & compatibility | supported protocols, versions, formats and integrations | system/version matrix, compatibility window |
| Maintainability & supportability | recovery/diagnosis time, update window, support response | support model, service ownership, change cadence |
| Portability | supported platforms/environments, migration effort | named targets and constraints |
| Data quality & integrity | completeness, accuracy, consistency, duplication, timeliness | data domain, sampling, thresholds and ownership |
| Auditability & retention | event coverage, retention period, retrieval time | event classes, jurisdiction/policy, data access |

## Quality target formulation

Preferred pattern:

> Under **[conditions/workload]**, **[system boundary/actor]** shall achieve **[metric]** of **[target]**, measured by **[method]** over **[window/population/percentile]**.

If a value is unknown, do not invent it. Record a question with a decision owner, business/operational impact and the evidence needed to set the target. A vague word such as “fast”, “secure”, “scalable” or “user-friendly” is not a complete measurable NFR.

## Sufficiency and claim controls

- Direct source evidence is preferred for stakeholder intent and external obligations.
- Record inference as inference and attach the premises.
- Distinguish current-state measurement from target-state requirement.
- Do not claim legal compliance, security effectiveness, accessibility conformance or operational availability from a requirement document alone.
- A missing test reference is a traceability gap, not proof that the requirement failed.
