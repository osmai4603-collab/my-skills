# Project Type Profile Model

> Model version: 1.0.0  
> Compatible skill version: functional-auditor 1.2.x

## 1. Purpose

A Project Type Profile is a **context adapter** for a particular software product shape. It helps the auditor identify
likely functional surfaces, suitable evidence sources, relevant scenario classes, and the limits of claims that can be
made from those sources.

A profile answers:

- What kind of product or component is being reviewed?
- Which functional surfaces are likely to exist?
- Where should evidence be sought?
- Which scenarios are worth considering?
- Which conclusions cannot be established from this project boundary alone?

A profile does **not** answer what business behavior the product must implement. Requirements, acceptance criteria,
policies, and expected outcomes must still come from authoritative project sources or authorized stakeholder decisions.

## 2. Architectural position

The profile layer sits between the core audit method and the project being reviewed:

1. **Core skill:** universal audit discipline, evidence rules, workflow, findings, statuses, and readiness boundary.
2. **Assessment models:** completeness, traceability, evidence, sampling, confidence, severity, and functional
   readiness.
3. **Project Type Profiles:** project-shape-specific evidence surfaces and review prompts.
4. **Domain extensions:** domain vocabulary and policy-discovery prompts, independent of project shape.
5. **QA suite:** regression tests for the skill and profile-selection behavior.

Profiles and domain extensions are orthogonal. Select them independently. Example: a mobile accounting product can use
`mobile-client` plus the financial-accounting domain extension.

## 3. Selection principles

### 3.1 Determine the audit unit first

Establish whether the requested unit is:

- one product/repository;
- one deployable application;
- one independently usable component or library;
- one bounded module or service;
- a monorepo containing multiple products or deployables;
- a cross-system end-to-end business journey.

Do not assume that a repository equals one product or one audit unit.

### 3.2 Evidence-led profile choice

Use, in this order:

1. explicit user scope or project description;
2. project documentation and architecture/product maps;
3. observed structure and implementation evidence;
4. repository naming, framework, manifests, and directory conventions as supporting clues only.

Record the rationale and confidence. Do not infer a profile from one weak signal (for example, a `web/` folder or a
`package.json` alone).

### 3.3 Profile-selection confidence

Use the existing High / Medium / Low confidence vocabulary, but assess confidence in the **classification**, not the
quality of the product:

- `High`: the user or authoritative product documentation clearly defines the audit unit and product shape, and
  available project evidence is consistent with it.
- `Medium`: multiple independent project signals support the profile, but one boundary or component relationship remains
  partly inferred.
- `Low`: selection relies mainly on naming, framework/manifests, incomplete repository structure, or conflicting
  sources.

A low-confidence profile is provisional. Continue with the core method, record the uncertainty, and do not use profile
defaults to exclude surfaces or declare them not applicable. Seek better scope evidence when profile choice materially
changes the audit.

### 3.4 Primary and component profiles

- Select one **primary profile** for each coherent audit unit when a suitable profile exists.
- A primary profile may identify component profiles to activate for distinct surfaces.
- Component profiles refine evidence and scenarios; they do not create duplicate capability inventories or duplicate
  scores.
- Use a component profile only when the component is in scope and its behavior can be assessed from available evidence.
- For a product composed of independently scoped applications/services, define separate audit units and profile
  selections, then assess cross-unit integration separately.

Examples:

- A web product with a browser client and backend API: `full-stack-application` as primary, with `frontend-client` and
  `backend-application` component lenses.
- A standalone SPA consuming a third-party API: `frontend-client` as primary; the external API is a dependency, not an
  in-scope backend profile unless explicitly included.
- A Go API service: `backend-application` or `api-integration-service`, depending on its primary purpose.
- A mobile client using a remote backend: `mobile-client` as primary; the remote backend is a dependency unless
  explicitly included.
- A monorepo containing an SDK and an independent web application: separate audit units with `library-sdk` and
  `frontend-client` profiles.

### 3.5 No suitable profile

If no profile fits:

- record `Custom / no matching profile`;
- apply all relevant core audit dimensions;
- describe the project-specific evidence surfaces and scenarios;
- do not force an inaccurate profile;
- propose a new reusable profile only if a recurring need is demonstrated.

## 4. Profile applicability model

Profiles contain candidate review dimensions. For each dimension or prompt, record one state:

| State | Meaning | Required treatment |
| --- | --- | --- |
| `Applicable` | The behavior/surface is in scope and relevant | Inspect and assess with evidence |
| `Not Applicable` | The behavior is outside the agreed scope or demonstrably absent by design | Explain the rationale and source/evidence |
| `Not Assessed` | Relevance or behavior cannot be determined, or inspection was not performed | Preserve as a coverage limitation |
| `Blocked` | A concrete dependency/access/environment/decision prevents assessment | Name blocker, owner, and unblocking evidence |

These are profile applicability states, not capability statuses. Use the canonical capability statuses from
`FUNCTIONAL_COMPLETENESS_MODEL.md` for actual capabilities.

Never set a dimension to `Not Applicable` merely because the repository contains no obvious implementation. Absence may
be a missing requirement, a product decision, an architectural boundary, or simply an inspection gap.

## 5. Scope and precedence rules

Apply these rules in order:

1. User-authorized scope, exclusions, and boundaries.
2. Authoritative project requirements, architecture decisions, and product documentation.
3. Observed implementation and integration boundaries.
4. Profile defaults and prompts.
5. Auditor inference, clearly labeled and never used to invent expected behavior.

Profiles may narrow the **review emphasis** to relevant surfaces but must never silently widen the agreed audit scope.
When a profile suggestion conflicts with a user-defined boundary, preserve the user boundary and record the profile item
as excluded or not applicable with rationale.

## 6. Project type versus architecture topology

Do not conflate project type with architecture or deployment topology.

Record topology separately when relevant, for example:

- monolith / modular monolith;
- microservices;
- serverless functions;
- event-driven architecture;
- client-server;
- monorepo / polyrepo;
- distributed data pipeline;
- hybrid or unknown.

Topology may change evidence sources, integration boundaries, and failure scenarios. It does not by itself define
business capabilities or make every topology-related concern part of a functional audit.

## 7. Profile contract

Each profile must declare:

- stable profile ID, title, version, status, and compatibility range;
- intended project shape and explicit non-goals;
- applicability signals and false-positive cautions;
- scope surfaces and relevant component types;
- candidate functional dimensions and scenario prompts;
- typical evidence sources, with claim boundaries;
- likely integration and failure paths;
- excluded specialist concerns;
- profile-specific report outputs, if any;
- QA cases that validate correct use;
- change history.

Profiles must use the core evidence classes, IDs, capability statuses, severity/confidence model, and readiness rules
without redefining them.

## 8. Report requirements

For each audited unit, report:

- primary profile and version, or `Custom / no matching profile`;
- component profiles activated and their scope;
- selection rationale and confidence;
- architecture/deployment topology as a separate facet, if known;
- applicability state and rationale for material profile dimensions;
- profile suggestions excluded by user scope or project evidence;
- limitations caused by unavailable components or runtime environments.

Do not present profile selection as a quality score or certification.

## 9. Quality and maintenance

Before publishing a new or changed profile:

1. check that it does not duplicate core audit rules;
2. verify that prompts are conditional and do not imply mandatory product features;
3. verify that it preserves evidence, traceability, completeness, and readiness rules;
4. add at least one synthetic QA case for profile selection or use;
5. update the profile registry and package structure;
6. record compatibility and change history.

Review profiles when project patterns or evidence practices change. Do not update profiles merely to encode one
organization's private policy; keep those rules in project sources or a clearly scoped domain extension.
