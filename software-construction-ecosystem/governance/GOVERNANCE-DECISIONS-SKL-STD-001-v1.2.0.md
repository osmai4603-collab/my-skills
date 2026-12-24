# Governance Decision Register — SKL-STD-001 v1.2.0

**Document ID:** `SCE-GOV-DECISIONS-001`  
**Version:** `1.0.0`  
**Adopting organization:** `osm-developer`  
**Prepared:** `2026-12-20`  
**Status:** `DECISIONS CONSOLIDATED — FORMAL RATIFICATION PENDING`

> This register records the policy choices selected for the adopting ecosystem. It does not represent a signed legal instrument or a completed standard adoption. `ACCEPTED` in the supplied Answer Book is normalized here to `SELECTED — RATIFICATION/EVIDENCE PENDING` until the authorized record is signed.

## 1. Authority and scope

| Item | Decision | Record status |
|---|---|---|
| Adopting organization | `osm-developer` | Selected by adopting party |
| Governance Owner | `Osama Mohammed` | Designated; authority evidence pending |
| Release Approver | `Osama Mohammed` | Designated; authority evidence pending |
| Scope | 13 specialist skill packages, separate Orchestrator skill, registry, Profiles, contracts, ownership/handoff, future skills and material changes | Confirmed as requested scope |
| Exclusions | No automatic skill certification; no retroactive draft approval; no Runtime production approval; no security certification; no replacement of seven Quality Gates | Confirmed |
| Dual-role arrangement | Temporary single-person arrangement disclosed; independent reviewer/countersignature required before G5 | Conditional; not self-approved |

`osm-developer` is treated as the adopting project/organization identifier. This record does not assert its legal form or external registration.

## 2. GOV-01 / GOV-02 — Role assignment

- Governance Owner: `Osama Mohammed`.
- Release Approver: `Osama Mohammed`.
- The same individual is provisionally assigned both roles because no separate role-holder has been identified in the supplied decision record.
- This is a disclosed segregation-of-duties conflict, not an assertion that role separation is unnecessary.
- A named independent technical reviewer, not the role-holder acting alone, must review the technical closure evidence before G5. A named independent pilot evaluator/reviewer must review the pilot before G5.
- The Release Approver must not self-certify the independence of their own review. The countersignature/evidence reference must identify the independent reviewer.
- Review date: `2027-03-31`; hard expiry of interim dual-role arrangement: `2027-12-30`. If not remediated by expiry, new approvals under this arrangement are suspended.

## 3. GOV-03 — Contract format and compatibility

| Decision | Selected policy |
|---|---|
| Schema format | JSON Schema Draft 2020-12 |
| Canonical schema path | `contracts/json-schema/` |
| Canonical examples path | `contracts/examples/` |
| Diagram path | `docs/diagrams/` (illustrative only; not contract authority) |
| Ownership | Governance Owner owns shared schema registry; producing skill owns its skill-specific contracts |
| Validation | Required in CI and at producer/consumer integration boundaries; runtime validation required at untrusted or trust-boundary inputs for continuously running services where applicable |
| Unknown fields | Contract-specific: reject when schema declares a closed object (`additionalProperties: false` or equivalent); otherwise follow the schema's declared extension policy. No blanket rejection rule outside schema semantics |
| Deprecated fields | Accept during the published deprecation window unless security/integrity risk requires earlier rejection; emit deprecation telemetry where operationally available |
| Compatibility tests | Positive, negative, producer-consumer, unknown-field, deprecated-field and supported-version matrix tests |
| Breaking change | MAJOR version, consumer impact analysis, migration note and approval by Release Approver after independent review |
| Version identity | `contract_id`, `contract_version`, and schema/dialect version are distinct fields |
| ADR | `ADR-GOV-003` in this package |

## 4. GOV-04 — Namespace and identifiers

| Identifier | Rule |
|---|---|
| Namespace | `software-construction` |
| Skill ID | `software-construction.<skill-slug>` |
| Rule ID | `<skill-id>::<rule-slug>` |
| Contract ID | `software-construction.<contract-slug>` |
| Profile ID | `software-construction.<profile-slug>` |
| Artifact / Result / Finding / Referral / Workflow / Run instance IDs | UUID v4 |
| Slugs | lowercase ASCII kebab-case (`a-z`, `0-9`, hyphen); no whitespace |
| Case | IDs are case-sensitive; published IDs must be lowercase |
| Version in stable ID | Prohibited; version is a separate field |
| Uniqueness | Unique within namespace and identifier type |
| Collision | Reject creation and issue a new identifier |
| Retirement | Retired IDs are never reused |

The broad character set shown in the submitted Answer Book is narrowed to type-specific grammars above; `:`, `_`, and `.` are used only where the identifier grammar explicitly requires them.

## 5. GOV-05 — Versioning and deprecation

- SemVer 2.0.0 is mandatory for the standard, published shared contracts, and released skill packages.
- MAJOR: incompatible public contract or behavior change; MINOR: backward-compatible capability; PATCH: compatible correction that does not change declared semantics.
- Public shared contracts and skill-facing interfaces: minimum 90 calendar days' deprecation notice.
- Internal rule/catalog entries not exposed as shared interfaces: minimum 30 calendar days' notice.
- A shorter emergency withdrawal is permitted only for a documented security, legal, privacy or integrity risk, with immediate mitigation, affected-consumer notice and a migration/remediation record.
- Each published consumer declares supported contract major versions/ranges; no implicit latest-version resolution.
- Unsupported major versions are rejected with an explicit compatibility error unless a documented compatibility adapter exists.
- Historical findings and workflow records retain the exact skill, contract, Profile and standard versions used at the time.

## 6. GOV-06 — Shared Context Profiles

- Canonical registry: `governance/profile-registry/`.
- Shared Profiles are owned by the Governance Owner; specialist Profiles are owned by the skill that publishes them.
- Publication lifecycle: proposal → semantic/compatibility review → approval → SemVer publication → deprecation/retirement.
- Composition must be declared, acyclic and deterministic. Silent global override is prohibited.
- Mandatory legal, security, privacy and contractual constraints cannot be weakened. The most restrictive applicable constraint prevails.
- Same-level unresolved conflicts block resolution and require an explicit owner decision.
- Every consuming skill declares supported Profile IDs/versions in its `SKILL.md`; declaration is not proof of conformance.

## 7. GOV-07 — Integration execution model

- Manual Referral/Handoff is the required baseline and remains valid without a Runtime.
- Automated orchestration is optional at ecosystem level; a workflow that explicitly declares automated orchestration must use a version-pinned and validated integration contract.
- Specialist skills own domain outputs and judgments. Orchestrator owns workflow state, routing, dependency order and coordination only; it does not rewrite specialist judgments or issue independent Quality Gate verdicts.
- Adapters translate contracts and enforce technical boundaries, authentication, validation and idempotency; they must not absorb specialist business logic.
- High-impact, external, destructive or irreversible actions require the human approval specified by §28.4 and the applicable policy.
- Retries are bounded; idempotency is required for side-effecting operations; partial failure must be recorded; fail-closed behavior applies when safety or durable state cannot be established.
- `orchestrator-runtime v0.1.0` remains `Technical Preview — Not Approved for Production`. This adoption decision does not promote it.

## 8. GOV-08 — Records retention and access

| Record class | Minimum retention | Start event |
|---|---:|---|
| Adoption, governance decisions and conformance decisions | 7 years | Approval/supersession/closure, whichever is later |
| Operational run logs and telemetry records | 1 year | Record creation |
| Evidence artifacts | 3 years after replacement or expiry; 7 years where relied upon for a formal adoption/conformance decision | Replacement/expiry or decision date |
| Exception records | 2 years after closure/expiry; 7 years where relied upon for formal adoption decisions | Closure/expiry or decision date |

When classes overlap, apply the longer applicable retention period. Applicable law, contract, legal hold or mandatory organizational policy overrides this baseline. Collect and retain only necessary personal or confidential data; redact secrets and unnecessary personal data while preserving evidentiary integrity.

Access roles: Governance Owner (administration); Release Approver (read and approve); Records Custodian (records operations, not decision authority); evaluators (assigned assessment scope); skill maintainers (their own packages and findings). All privileged access, exports and deletion actions are logged.

Backups: daily, rolling 30-day retention, encrypted at rest and in transit; restoration test at least quarterly. Deletion after expiry requires a recorded deletion event. Legal hold suspends deletion.

## 9. Transition policy

- Proposed effective date: `2027-04-15`, conditional on G5 approval and no earlier than approval date.
- Transition period: 90 calendar days, `2027-04-15` through `2027-07-14` inclusive.
- New skills and materially changed skills created on/after the effective date must follow v1.2.0 immediately.
- Unchanged legacy skills retain their historical state until individually assessed; no blanket `Compliant` status.
- Any temporary transition exception must be scoped, risk-assessed, approved and time-bounded.

## 10. Decisions not made by this register

This register does not assign a real independent reviewer or evaluator, does not sign the adoption, does not create an external approval reference, and does not certify any skill. Those require actual named participants and evidence.

## P0-04 Addendum (2026-12-22, PLAN-SCE-REMEDIATION-AR)

| Decision | Status | Record |
|---|---|---|
| OPEN-001 Transformation/Migration pilot candidate | **RESOLVED (user decision DEC-003)** | Create candidate skill `software-construction.transformation-migration-engineer` (Draft / NOT ASSESSED). Scope-change CR required; no assessment/approval claimed. |
| OPEN-002 Independent role assignments | **RESOLVED PROVISIONALLY** | Functional provisional assignments recorded in `EXCEPTIONS-REGISTER.md`; named individuals required before G6. No self-approval. |
| DEC-001 In-place Arabic localization (no parallel path) | **ACCEPTED** | Localize in `software-construction-ecosystem/skills/` in place. |
| DEC-002 Keep contract/programmatic identifiers in English | **ACCEPTED** | Arabic prose; English identifiers/JSON-YAML keys/rule IDs/code preserved. |
