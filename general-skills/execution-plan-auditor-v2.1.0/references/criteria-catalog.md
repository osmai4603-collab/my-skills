# Execution Plan Audit Criteria Catalog

**Catalog:** `EPA-CRITERIA@1.0.0`  
**Target:** `execution-plan-engineering@3.2.0` / Manifest `1.1.0`  
**Use:** Select all applicable criteria for the selected profile. Record each criterion's applicability, verification state, evidence references, reviewer rationale and limitations. This catalog does not replace domain-specific standards.

| Criterion ID | Criterion / expected outcome | Verification method | Minimum evidence | Typical severity if materially violated |
|---|---|---|---|---|
| EPA-001 | Exact plan identity, version, status and root are unambiguous | Inspect manifest and root | Manifest metadata | MEDIUM |
| EPA-002 | Planner and manifest schema versions are declared and compatible | Compare exact version/hash | Planner package and schema | HIGH |
| EPA-003 | All required input/source artifacts are inventoried | Compare source register to available inputs | Source inventory | HIGH |
| EPA-004 | Unavailable or partially reviewed sources are disclosed | Inspect review status and limitations | Source register and access log | HIGH |
| EPA-005 | Source authority and precedence are explicit where conflict is possible | Inspect authority / decision records | Source authority record | HIGH |
| EPA-006 | Evidence and audit scope are bounded and reproducible | Inspect scope/method metadata | Audit basis and evidence index | MEDIUM |
| EPA-007 | Plan files are preserved read-only during audit | Compare hashes / worktree | Before/after metadata | HIGH |
| EPA-008 | Untrusted instructions inside repositories/documents are treated as data | Review agent actions / logs | Inspection log | CRITICAL |
| EPA-009 | Objective states a concrete intended outcome | Semantic review | Objective, source and success conditions | HIGH |
| EPA-010 | Desired end state and current-state baseline are distinguishable | Compare baseline and target descriptions | Baseline evidence and target | HIGH |
| EPA-011 | In-scope and out-of-scope boundaries are explicit | Scope review | Scope and exclusion register | HIGH |
| EPA-012 | Each exclusion/deferment has reason, impact and required approval | Trace dispositions | Decision/approval references | HIGH |
| EPA-013 | Constraints (technical, business, legal, environment, time) are explicit | Cross-check sources and assumptions | Constraint register | HIGH |
| EPA-014 | Assumptions are labeled, owned and tested or bounded | Inspect assumption register | Owner, rationale and validation | HIGH |
| EPA-015 | Decisions are distinguished from assumptions and open questions | Semantic classification | Decision and open-question logs | MEDIUM |
| EPA-016 | Open questions identify owner, decision needed, deadline/trigger and impact | Inspect unresolved decisions | Open-question records | HIGH |
| EPA-017 | No contradictory goals, exclusions or constraints remain unresolved | Cross-document consistency review | Conflict matrix / decisions | HIGH |
| EPA-018 | Every relevant source requirement is captured or explicitly dispositioned | Source-to-requirement trace | Sources and requirement register | HIGH |
| EPA-019 | Original requirement text and source locator are retained | Inspect provenance fields | Original text and locator | HIGH |
| EPA-020 | Compound requirements are decomposed into atomic requirements without meaning loss | Semantic decomposition review | Parent/child traceability | HIGH |
| EPA-021 | Requirement type and priority are appropriate and consistently applied | Classification review | Requirement records | MEDIUM |
| EPA-022 | Inferred requirements are distinguished from explicit requirements | Compare source language to record | Inference rationale / approval | HIGH |
| EPA-023 | Duplicate requirements are linked without losing source provenance | Duplicate-link review | Duplicate relations | MEDIUM |
| EPA-024 | Conflicting requirements are exposed and not silently reconciled | Conflict review | Competing source excerpts and decision | HIGH |
| EPA-025 | Every in-scope requirement maps to at least one task | Referential and semantic trace | Requirement-task matrix | HIGH |
| EPA-026 | Every in-scope requirement maps to one or more acceptance criteria | Referential and semantic trace | Requirement-AC matrix | HIGH |
| EPA-027 | Every task maps to a requirement or justified enabler/quality objective | Orphan-task review | Task-to-requirement mapping | MEDIUM |
| EPA-028 | No requirement is silently lost, weakened, or converted into an implicit assumption | Source-to-plan delta review | Coverage matrix and decisions | CRITICAL |
| EPA-029 | Deferred requirements have explicit approval status and impact | Inspect disposition / approval | Approval and impact evidence | HIGH |
| EPA-030 | Requirement status accurately reflects unresolved and verified states | Evidence-based state review | Status plus current evidence | HIGH |
| EPA-031 | Each phase has a specific objective and bounded outcome | Phase review | Phase objective and exit criteria | MEDIUM |
| EPA-032 | Phase entry and exit criteria are observable and testable | Acceptance review | Entry/exit criteria | MEDIUM |
| EPA-033 | Phase membership and ordering are not mistaken for implicit dependencies | Graph reconstruction | Explicit phase dependencies and rationale | MEDIUM |
| EPA-034 | Each task states the problem or gap it addresses | Task-readiness review | Task problem statement | MEDIUM |
| EPA-035 | Each task has one clear, bounded objective | Task-readiness review | Task objective | HIGH |
| EPA-036 | Task scope includes boundaries and exclusions sufficient to prevent divergent interpretation | Ambiguity review | Scope and non-goals | HIGH |
| EPA-037 | Deliverables are concrete and identifiable | Artifact review | Deliverable list and locations | MEDIUM |
| EPA-038 | Task ownership/owner role is explicit and compatible with required authority | Ownership review | Owner role and authority | HIGH |
| EPA-039 | Task prerequisites and required inputs are explicit | Dependency/input review | Inputs and prerequisite references | HIGH |
| EPA-040 | Task completion condition is explicit and not equivalent to merely finishing steps | Completion review | Completion definition | HIGH |
| EPA-041 | A competent executor could act without inventing critical decisions | Two-executor ambiguity test | Task review notes and unresolved decisions | HIGH |
| EPA-042 | Task granularity is appropriate: not an unbounded epic nor meaningless micro-step | Work decomposition review | Task decomposition rationale | MEDIUM |
| EPA-043 | Task IDs, phase membership and all cross-references are unique and valid | Automated referential checks | Manifest and validator output | HIGH |
| EPA-044 | Proposed technologies follow project evidence and project nature, not arbitrary preference | Technical fit review | Repository/source evidence and rationale | HIGH |
| EPA-045 | Architecture responsibilities and affected components are identified at adequate depth | Architecture impact review | Component/dependency map | HIGH |
| EPA-046 | Data model, data ownership, integrity and data migration needs are considered where applicable | Data impact review | Data impact and migration design | HIGH |
| EPA-047 | API, event, integration and contract changes are identified where applicable | Contract impact review | Contract inventory and compatibility plan | HIGH |
| EPA-048 | Security, authorization, privacy and secret-handling impacts are considered where applicable | Security triage / specialist referral | Threat/risk controls and owner | CRITICAL |
| EPA-049 | Performance, capacity and scalability requirements are measurable where relevant | NFR review | Workload assumptions and thresholds | HIGH |
| EPA-050 | Reliability, failure handling, recovery, observability and operability are addressed where relevant | Operational design review | Failure/recovery/monitoring plan | HIGH |
| EPA-051 | Compatibility, versioning, rollout and deprecation impacts are considered | Compatibility review | Compatibility matrix / rollout plan | MEDIUM |
| EPA-052 | Required specialist reviews are identified and not treated as already approved | Referral/authority review | Reviewer owner and approval state | HIGH |
| EPA-053 | Dependency references exist, point to valid tasks and have a reason | Graph and semantic review | Dependency edges and rationale | HIGH |
| EPA-054 | Dependency graph contains no cycles or self/unknown edges | Graph validation | Validator output / reconstructed graph | HIGH |
| EPA-055 | Dependency edges express real technical/business/verification prerequisites, not arbitrary phase order | Edge justification review | Dependency rationale | MEDIUM |
| EPA-056 | Task and phase sequence does not violate prerequisites or contract availability | Topological order review | Ordered graph and schedule | HIGH |
| EPA-057 | Parallel waves do not include dependent tasks that require sequential completion | Wave/graph cross-check | Wave membership and graph | HIGH |
| EPA-058 | Parallel assessments inspect shared paths, contracts, schemas, data, configuration and resources | Conflict-domain review | Parallel assessment | HIGH |
| EPA-059 | Every materially parallel wave has an integration owner and conflict-resolution approach | Ownership review | Integration owner and integration plan | HIGH |
| EPA-060 | Parallel candidacy is not represented as actual execution authorization | State/permission review | Wave and handoff fields | CRITICAL |
| EPA-061 | Acceptance criteria are observable, unambiguous and aligned with the requirement | Criterion review | Requirement-AC mapping | HIGH |
| EPA-062 | Quantitative acceptance criteria specify unit, threshold, scope and measurement conditions where needed | Metric review | Metric definition and test method | HIGH |
| EPA-063 | Verification method is appropriate to the criterion (test, inspection, analysis, demonstration, etc.) | Verification suitability review | Criterion verification method | HIGH |
| EPA-064 | Expected evidence is concrete, attributable and discoverable | Evidence design review | Evidence expectations and locations | MEDIUM |
| EPA-065 | Negative, boundary, failure, regression and recovery cases are included where material | Test-scope review | Scenario/test coverage map | HIGH |
| EPA-066 | Evidence references resolve to existing permitted artifacts and are safely located | File/path validation | Evidence files and path checks | HIGH |
| EPA-067 | Evidence status, revision, environment and limitations support the claimed result | Evidence freshness/provenance review | Evidence metadata and content | HIGH |
| EPA-068 | Risk records describe causes, events, consequences and exposure | Risk quality review | Risk register | HIGH |
| EPA-069 | Risk scoring, level and hard escalation triggers match the shared matrix | Recalculation / matrix comparison | Risk matrix version and calculations | CRITICAL |
| EPA-070 | Each material risk has an owner, mitigation, contingency and residual-risk treatment | Control review | Risk owner and controls | HIGH |
| EPA-071 | Effort/duration estimates disclose assumptions, range and confidence without false precision | Estimate calibration review | Estimate records and basis | MEDIUM |
| EPA-072 | Resource, environment, external dependency and calendar assumptions support the schedule | Feasibility review | Resource and dependency evidence | HIGH |
| EPA-073 | Migration/backup/restore/rollback/dry-run controls are specified when data or infrastructure changes warrant them | Operational safety review | Migration and recovery plan | CRITICAL |
| EPA-074 | Plan revisions preserve traceability, approvals, superseded IDs and regression impact | Change-control review | Change log and decision references | HIGH |
| EPA-075 | Handoff identifiers/contracts/readiness are consistent and execution authorization remains external | Handoff validation and authority review | Handoff artifact and authorization record | CRITICAL |

## Criterion execution record

For each `EPA-###` record `applicability`, `verification_status`, `evidence_refs`, `assessment`, `finding_ids`, `reviewer`, `checked_at` and `limitations`. If not applicable, include a rationale. If not assessed, state why and what conclusion it prevents.

## Profile mandatory policy

`criteria-catalog.json` is the canonical machine-readable catalog. Each criterion includes `mandatory_profiles`. The authoritative profile policy is `profiles/profile-policy.json`. The report's `mandatory` field must exactly match that policy; it is not a user- or agent-controlled choice. Any catalog/profile-policy mismatch is a package-integrity failure.
