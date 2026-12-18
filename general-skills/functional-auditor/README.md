# functional-auditor

> **Version:** 1.2.0  
> **Type:** Domain-neutral functional audit skill  
> **Default mode:** Evidence-based, audit-only

`functional-auditor` performs independent functional reviews of software products and business systems. It examines
business capabilities, requirements, use cases, workflows, business rules, roles, validations, states, exceptions,
outputs, integrations, and alignment between intended and implemented behavior.

The skill is designed for real project reviews, but its findings remain bounded by the scope, sources, and verification
actually available. It is not, by itself, an architecture, security, performance, operational, or production-readiness
certification.

## 1. Version 1.2.0 changes

This release preserves the core review approach and adds an explicit assessment architecture:

- **Functional completeness model:** canonical capability statuses, verification gates, roll-up rules, optional scoring
  constraints, and functional readiness verdicts.
- **Evidence and traceability model:** stable IDs, evidence classes, evidence registers, claim boundaries, and
  bidirectional traceability.
- **Sampling, confidence, and severity guide:** risk-based sample selection, confidence criteria, severity/priority
  separation, and sampling disclosure.
- **Domain extension architecture:** optional commercial and financial-accounting review prompts plus a reusable
  extension template.
- **Project Type Profiles:** a composable profile layer for frontend, backend, full-stack, API/integration, mobile,
  library/SDK, and data-pipeline projects. Profiles adapt evidence discovery and scenario emphasis without prescribing
  product requirements. Profile-selection confidence is recorded separately from audit findings and product quality.
- **Profile selection model:** evidence-led audit-unit selection, profile composition, applicability states, user-scope
  precedence, topology separation, and no-profile fallback.
- **Skill QA suite:** 22 synthetic regression cases, including profile selection, scope boundaries, profile composition,
  and separation from domain extensions.
- **Updated workflow, checklist, and report template:** explicit profile selection, applicability records, artifact
  requirements, and readiness boundaries.

## 2. Package structure

```text
functional-auditor/
├── SKILL.md
├── README.md
├── CHANGELOG.md
├── references/
│   ├── AUDIT_CHECKLIST.md
│   ├── REPORT_TEMPLATE.md
│   ├── FUNCTIONAL_COMPLETENESS_MODEL.md
│   ├── EVIDENCE_AND_TRACEABILITY_MODEL.md
│   ├── SAMPLING_CONFIDENCE_AND_SEVERITY.md
│   └── DOMAIN_EXTENSION_GUIDE.md
├── project-type-profiles/
│   ├── README.md
│   ├── PROFILE_MODEL.md
│   ├── TEMPLATE.md
│   └── profiles/
│       ├── frontend-client.profile.md
│       ├── backend-application.profile.md
│       ├── full-stack-application.profile.md
│       ├── api-integration-service.profile.md
│       ├── mobile-client.profile.md
│       ├── library-sdk.profile.md
│       └── data-processing-pipeline.profile.md
├── domain-extensions/
│   ├── README.md
│   ├── TEMPLATE.md
│   └── examples/
│       ├── commercial-domain-extension.example.md
│       └── financial-accounting-domain-extension.example.md
└── qa/
    ├── README.md
    ├── TEST_CASES.md
    ├── EXPECTED_BEHAVIOR.md
    ├── EVALUATION_RUBRIC.md
    └── EXECUTION_RECORD_TEMPLATE.md
```

## 3. Install

Copy the complete `functional-auditor` directory into the skills directory supported by your agent environment.

For a workspace using `.agent/skills/`:

```text
.agent/
└── skills/
    └── functional-auditor/
        ├── SKILL.md
        ├── README.md
        ├── CHANGELOG.md
        ├── references/
        ├── project-type-profiles/
        ├── domain-extensions/
        └── qa/
```

Do not install only `SKILL.md`; full audits depend on the reference models and report/checklist files.

## 4. Use

Invoke `functional-auditor`, identify the project/repository and scope, and select a role if needed. The default mode is
audit-only and does not modify files.

For a full audit, the skill must apply the three assessment models, Project Type Profile selection model, checklist, and
report template referenced in `SKILL.md`. For a focused review, only the relevant models need to be loaded, but the
evidence standard remains unchanged.

When the project's domain is established and a matching extension exists, load that extension and identify its version
in the report. Extensions provide review prompts, not assumed business policies.

Example:

```text
Use functional-auditor v1.2.0 as a Full Functional Auditor. Establish the audit unit and select the most appropriate Project Type Profile (or record `Custom / no matching profile`). Review the defined product scope. Apply the completeness, evidence/traceability, and sampling/confidence models. Build the capability inventory and traceability matrix, inspect applicable normal and exception scenarios, and issue a bounded functional-readiness verdict. Do not modify project files.
```

## 5. Assessment architecture

| Layer | Responsibility |
| --- | --- |
| Core skill | Role, scope, audit workflow, evidence discipline, finding rules, reporting contract |
| Assessment models | Capability completeness, traceability, evidence, sampling, confidence, severity, readiness |
| Project Type Profiles | Evidence-surface and scenario adaptations for the product shape; no inferred business rules |
| Domain extensions | Optional domain vocabulary, review prompts, and specialist evidence expectations |
| QA suite | Regression evaluation of the skill's own behavior |
| Report artifacts | Checklist, registers, findings, remediation, and readiness statement |

## 6. Important status and readiness boundaries

The canonical capability statuses are:

- `Verified Complete`
- `Implemented — Not Verified`
- `Partially Implemented`
- `Not Implemented`
- `Not Assessed`
- `Blocked`
- `Not Applicable`

A numeric score never overrides an uncovered critical requirement or mandatory scenario. Functional readiness does not
imply production readiness. Production signoff requires separate technical, security, performance, deployment, and
operational evidence.

## 7. Quality assurance

The `qa/` directory contains 22 synthetic cases covering evidence discipline, policy ambiguity, source conflicts, test
skips, traceability, sampling, domain-specific restraint, and correct Project Type Profile selection/application. It
also provides a run-record template and a repeatability protocol.

The suite must be run and recorded before claiming that a skill revision passed QA. A pass applies only to the tested
cases and evaluated environment; it is not a general certification.

## 8. Portability

The core skill does not assume an industry, product, language, framework, database, deployment platform, or
documentation structure. Project Type Profiles adapt the audit to product shape; domain-specific prompts remain a
separate optional layer. Neither profiles nor extensions create unapproved requirements. When sources are silent or
conflict, the auditor reports the gap or decision required rather than silently inventing policy.
