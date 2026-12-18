# Domain Extension Guide

> Guide version: 1.1.0

## 1. Architecture

`functional-auditor` remains domain-neutral. A domain extension adds vocabulary, risk prompts, evidence expectations,
and optional review scenarios for one business domain. It does **not** replace the core skill, authorize new business
rules, or assume that every product in a domain has the same policies. Domain extensions are orthogonal to Project Type
Profiles: the profile describes the software product shape and likely evidence surfaces; the extension describes domain
concepts and policy-discovery prompts. Select them independently.

Recommended layering:

1. **Core skill (`SKILL.md`):** role, general review dimensions, evidence discipline, workflow, and reporting contract.
2. **Assessment models (`references/`):** completeness, evidence, traceability, sampling, confidence, and severity
   rules.
3. **Project Type Profiles (`project-type-profiles/`):** optional software-shape-specific evidence surfaces, scenario
   prompts, applicability, and scope boundaries.
4. **Domain extension (`domain-extensions/<domain>/`):** optional domain vocabulary, questions, common
   entities/processes, specialist evidence, and risk prompts.
5. **Quality assurance (`qa/`):** synthetic test cases and expected auditor behavior.

Load only the extension relevant to the evidenced project domain. If the domain is uncertain or multiple domains are
involved, say so and load only applicable extensions. Separately select a Project Type Profile using
`project-type-profiles/PROFILE_MODEL.md`; do not use a domain extension as a substitute for a project-type profile or
vice versa.

## 2. Extension contract

Every extension must:

- state its domain and intended scope;
- distinguish universal domain concepts from organization-specific policy choices;
- mark every policy-dependent behavior as requiring an authoritative source;
- add questions and verification scenarios, not unapproved rules;
- define relevant domain artifacts and evidence sources;
- identify excluded or adjacent specialist reviews;
- be optional and compatible with the core status/evidence/traceability models;
- remain independent of Project Type Profile selection;
- declare its own version and change history.

Extensions must not redefine the core severity, confidence, evidence, capability status, or readiness models. Propose
changes to the core models separately and preserve backward compatibility where possible.

## 3. How to use an extension

1. Establish the project's domain and subdomain from project evidence or user confirmation.
2. Read the extension's scope and limitations.
3. Extract the project's actual policies, contracts, and approved decisions.
4. Use extension prompts to discover required artifacts, workflows, entities, invariants, and failure cases.
5. Record unknown or organization-specific behavior as open decisions.
6. Link extension findings to core `CAP`, `FR`, `BR`, `SCN`, `EV`, and `FND` identifiers.
7. State the extension name/version used in the report.

## 4. Extension structure

Recommended folder:

```text
domain-extensions/
  <domain>/
    README.md
    DOMAIN_REVIEW_GUIDE.md
    references/                 # optional authoritative standards/policy pointers
    examples/                   # non-normative examples only
```

The `DOMAIN_REVIEW_GUIDE.md` should contain:

- domain scope and exclusions;
- glossary and entity concepts;
- capability and workflow discovery prompts;
- policy-dependent rules requiring source confirmation;
- relevant lifecycle/state questions;
- calculations and data validation concerns;
- integrations and reconciliation concerns;
- exception and recovery scenarios;
- typical evidence artifacts;
- questions for domain experts;
- specialist boundaries and non-goals.

## 5. Adding a new extension

Before adding an extension, confirm that it solves a recurring need that cannot be handled cleanly by the core model.
Review it against the extension contract and add at least one QA case showing that it prompts domain-aware investigation
without inventing policy.

Do not add vendor-specific implementation assumptions to a domain extension. Keep organization-specific policies in
project evidence, not in reusable domain defaults.
