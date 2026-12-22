# Changelog — Software Construction Skills Ecosystem

## 0.6.1 — 2026-12-22

- Baseline remediation (PLAN-SCE-REMEDIATION-AR / P0): unified version truth across VERSION/README/CHANGELOG/IMPLEMENTATION_STATUS.
- Fixed ADR duplication (`ADR-SCE-006` observability identity renumbered to `ADR-SCE-011`; `ADR-SCE-006` remains the unique Profile Composition decision).
- Corrected architecture diagram to show Orchestrator as a control/supervision layer above the DAG and Security as a cross-cutting constraint (INT-04/INT-05).
- Fixed 9 broken relative links in `integration/software-levels/` and vendored the referenced SWL-QG-001 framework/research sources under `docs/guides/` and `docs/analysis/` to keep the embedded package self-contained.
- Regenerated `MANIFEST.sha256` after P0 changes.
- Governance (P0-04, provisional): recorded OPEN-001 decision (create `transformation-migration-engineer` candidate skill; scope change CR) and provisional independent role assignments with explicit no-self-approval rule. Formal named appointments remain required before G6.
- Remediation P3: installed an isolated Python environment, upgraded the semantic validator, and confirmed `TOTAL_ERRORS=0`, `BROKEN_LINKS=0`, contract test pass and JSON Schema validation pass.
- Remediation P4/P5/P6: added versioned Gold Dataset and independent-evaluation records, live-slice evidence matrices, QG independence evidence, adapter contract, DR/security/pilot reports, and retained them in `NOT ASSESSED`/`BLOCKED` status until independent execution and signatures exist.
- Runtime P6: confirmed `go test -race ./...`, idempotency retry, durable restart recovery and write/dependency behavior through executable tests; production approval remains blocked.
- Remediation P7: added adoption, package-QA and release-blocker records. Formal adoption, effective date and G6 release approval remain external decisions and are not claimed by automation.

## 0.6.0 — 2026-12-20

- Upgraded `system-requirements-engineer` from pilot v0.1.0 to specification v0.2.0 in three prioritized phases: elicitation/analysis, contracts/Profiles/lifecycle, and evaluation/acceptance.
- Added structured discovery methods, quality-attribute taxonomy, measurable NFR rules, authority-bound priority decision support, baseline lifecycle and change-impact controls.
- Added candidate Context Profiles, evidence/reference lifecycle, ownership and handoff boundaries, threat/permission model, operational signals and expanded output templates.
- Added `Requirement@2.0.0` as a breaking version while retaining legacy `Requirement@1.0.0` unchanged; added `RequirementsBaseline@1.0.0`.
- Added acceptance scenarios, expected-output assertions, evaluation plan and scoring rubric. Behavioral evaluation, Profile validation, independent review and formal release approval remain `NOT ASSESSED` / pending.
- Updated the orchestrator registry to reference SRE v0.2.0 while keeping the skill disabled and not assessed.
- Added an SRE-specific `SKL-STD-001 v1.2.0` application matrix and package QA report. The standard remains `Proposed — For Adoption`; no conformance certificate is claimed.

## 0.5.1 — 2026-12-20

- Added a consolidated governance decision baseline for adoption of `SKL-STD-001 v1.2.0`.
- Resolved ecosystem policy choices for contract format, identifiers, SemVer/deprecation, shared Profiles, handoff/orchestration, and records retention.
- Added a technical review disposition that distinguishes normative defects from implementation evidence gaps and recommendations.
- Added five pilot-scope records using real package identities where available; the Transformation archetype is explicitly blocked because no such skill package exists in the supplied v0.5.0 inventory.
- Added immutable SHA-256 source identification and refreshed the package manifest.
- Kept `SKL-STD-001 v1.2.0` at `Proposed — For Adoption`; no formal approval, independent review, or effective adoption is claimed.

## 0.5.0 — 2026-12-20

- Added `orchestrator-runtime` v0.1.0 as a separate executable component.
- Added durable event-journal persistence, local scheduler/worker pool, dependency readiness, write-set serialization, HTTP skill adapter protocol, bounded retries, cancellation and restart recovery.
- Added a trusted registry baseline for the 13 specialist skills; all entries remain disabled and not assessed by default.
- Added payload-redacted `WorkflowRun@2.0.0` runtime response contract as a MAJOR version; preserved the original v1.0.0 schema unchanged.
- Added `SKL-STD-001 v1.2.0` adoption dossier while preserving the source standard's Proposed status until formal Governance Owner and Release Approver decisions are recorded.
- Preserved specialist skill ownership and the independence of the seven `software-levels` Quality Gates.

## 0.4.0

- Added the separate `software-construction-orchestrator` skill package and coordination contracts.
