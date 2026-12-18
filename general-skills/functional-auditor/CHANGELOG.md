# Changelog

## 1.2.0 — 2026-12-18

### Added

- Project Type Profile architecture as an orthogonal context-adaptation layer between the core audit model and project
  evidence.
- Profile selection model covering audit-unit discovery, evidence-led selection, primary/component composition,
  applicability states, scope precedence, and custom/no-profile fallback.
- Seven reviewed profiles: frontend client, backend application, full-stack application, API/integration service, mobile
  client, library/SDK, and data-processing pipeline.
- Separate recording of architecture/deployment topology so project shape is not conflated with monolith, modular
  monolith, microservices, serverless, event-driven, or monorepo topology.
- Profile-specific QA scenarios and report/checklist fields.

### Changed

- Updated the core workflow to select and document profiles before detailed inspection.
- Updated README, checklist, report template, domain-extension guidance, completeness model, and QA suite for profile
  integration.
- Clarified that profiles adapt evidence discovery and review emphasis only; they do not create requirements, change
  capability statuses, or alter readiness gates.

### Preserved

- Domain-neutral and technology-agnostic core identity.
- Evidence-first and source-authority discipline.
- Domain extensions remain orthogonal to project type profiles.
- Audit-only default; remediation still requires explicit authorization.
- Functional readiness remains distinct from production readiness.

## 1.1.0 — 2026-12-18

### Added

- Functional completeness model with capability-level records, canonical statuses, verification gates, aggregation
  rules, optional score constraints, and functional-readiness verdicts.
- Evidence and traceability model with stable identifiers, evidence classes E0–E5, evidence register, source-authority
  handling, and bidirectional traceability.
- Risk-based sampling, confidence, severity, and prioritization guidance.
- Domain extension architecture, authoring template, and illustrative commercial and financial-accounting examples.
- Skill QA suite with 10 synthetic cases, expected behavior, and a release evaluation rubric.

### Changed

- Updated `SKILL.md` to orchestrate the layered architecture, require reference loading for full audits, assign stable
  artifact IDs, disclose sampling, and bound readiness conclusions to functional scope.
- Updated checklist and report template to include capability statuses, evidence, traceability, sampling, open
  decisions, and readiness.
- Updated installation and usage instructions to require the complete package.

### Preserved

- Domain-neutral core identity.
- Evidence-first review discipline.
- No invention of missing business requirements or policies.
- Audit-only default; remediation requires explicit authorization.
