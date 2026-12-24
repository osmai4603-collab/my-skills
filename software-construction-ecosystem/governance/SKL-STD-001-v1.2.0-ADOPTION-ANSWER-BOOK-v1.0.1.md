# SKL-STD-001 v1.2.0 — Adoption Answer Book

## Consolidated Decisions, Answers & Records

| Field | Value |
|---|---|
| Document ID | `SCE-GOV-ANSWER-BOOK-001` |
| Version | `1.0.1` |
| Target standard | `SKL-STD-001 v1.2.0` |
| Adopting organization | `osm-developer` |
| Prepared date | `2026-12-20` |
| Status | `Consolidated — Formal Ratification and Evidence Pending` |
| Classification | Governance / Adoption Decision Record |

> **Status rule:** The policy choices below are selected for the ecosystem. They are not a substitute for actual signatures, independent reviews, approval references or executed evidence. `ACCEPTED` has been normalized to `SELECTED — RATIFICATION/EVIDENCE PENDING` wherever the record does not contain an independent acceptance artifact.

## 1. Executive decision summary

| # | Decision | Selected value | Record state |
|---|---|---|---|
| 1 | Adopting organization | `osm-developer` | Selected |
| 2 | Governance Owner | Osama Mohammed | Designated; authority evidence pending |
| 3 | Release Approver | Osama Mohammed | Designated; authority evidence pending |
| 4 | Scope | 13 specialist skills + separate Orchestrator skill + registry/contracts/Profiles/governance and future changes | Confirmed |
| 5 | Exclusions | No automatic skill certification; no Runtime production approval; no security certification; QG ownership unchanged | Confirmed |
| 6 | Dual-role conflict | Disclosed as `G0-CONFLICT-01`; independent countersignature required before G5 | Conditional; not self-approved |
| 7 | GOV-03 | JSON Schema Draft 2020-12 | Selected |
| 8 | GOV-04 | Namespace `software-construction`; stable IDs without version | Selected |
| 9 | GOV-05 | SemVer 2.0.0; 90-day public / 30-day internal deprecation | Selected |
| 10 | GOV-06 | `governance/profile-registry/` | Selected |
| 11 | GOV-07 | Manual Handoff baseline; Runtime optional and not production-approved | Selected |
| 12 | GOV-08 | 7y governance / 1y operations / 3y evidence / 2y exceptions, subject to overlap and law | Selected |
| 13 | Proposed approval date | Not assigned; no backdating | Open |
| 14 | Proposed effective date | `2027-04-15`, conditional on prior G5 approval | Proposed |
| 15 | Transition period | 90 calendar days through `2027-07-14` inclusive | Proposed |
| 16 | Independent reviews | Technical reviewer and pilot evaluator not yet named | Blocking |
| 17 | Pilot archetypes | Audit, Design, Construction, Transformation, Orchestration | Selected; Transformation candidate absent |
| 18 | Source freeze | Standard file SHA-256 recorded below; no Git commit/tag supplied | Partially complete |

## 2. G0 — Authority and scope

| Question | Answer |
|---|---|
| Adopting organization | `osm-developer` (organization/project identifier; legal form not asserted) |
| Governance Owner | `Osama Mohammed` |
| Release Approver | `Osama Mohammed` |
| Same person in both roles? | Yes, provisionally and with explicit disclosure |
| Is the conflict approved by the conflicted person alone? | No. It requires independent technical review and independent pilot review before G5; the exception is not considered approved by self-signature |
| Scope | 13 specialist packages, separate Orchestrator skill, registry, Profiles, contracts, ownership/handoff, future skills and material changes |
| Exclusions | No automatic certification; no retroactive approval; no Runtime production approval; no security certification; no replacement of seven Quality Gates |
| Interim conflict review | `2027-03-31` |
| Interim conflict expiry | `2027-12-30` |

## 3. G1 — Governance configuration

### GOV-01 / GOV-02 — Roles

- Governance Owner: `Osama Mohammed`.
- Release Approver: `Osama Mohammed`.
- Role designation is recorded as the adopting party's declared decision. A signed authorization/appointment record remains required.
- Independent technical reviewer: `NOT ASSIGNED`.
- Independent pilot evaluator/reviewer: `NOT ASSIGNED`.
- G5 cannot close until both independent roles are filled and their review records are signed.

### GOV-03 — Contract format and compatibility

| Field | Selected answer |
|---|---|
| Format | JSON Schema Draft 2020-12 |
| Schema path | `contracts/json-schema/` |
| Examples path | `contracts/examples/` |
| Diagrams | `docs/diagrams/`, illustrative only |
| Shared schema owner | Governance Owner |
| Skill-specific contract owner | Publishing skill |
| CI validation | Mandatory for changed schemas and examples |
| Boundary validation | Mandatory at producer/consumer integration boundaries |
| Runtime validation | At untrusted/trust-boundary inputs where applicable |
| Unknown fields | Follow schema policy; reject when schema closes object shape, not blanket reject |
| Deprecated fields | Accept during window unless documented security/integrity reason requires early rejection; warn/measure where possible |
| Breaking change | MAJOR + consumer impact + migration note + independent review |
| Compatibility tests | Positive, negative, producer-consumer, unknown/deprecated fields and version matrix |
| ADR | `ADR-GOV-003` |

### GOV-04 — Namespace and identifiers

| Field | Selected answer |
|---|---|
| Namespace | `software-construction` |
| Skill ID | `software-construction.<skill-slug>` |
| Rule ID | `<skill-id>::<rule-slug>` |
| Contract ID | `software-construction.<contract-slug>` |
| Profile ID | `software-construction.<profile-slug>` |
| Instance IDs | UUID v4 |
| Slugs | lowercase ASCII kebab-case |
| Case | Case-sensitive; published IDs lowercase |
| Version inside stable ID | Prohibited |
| Collision | Reject; generate a new ID |
| Retired IDs | Never reused |

### GOV-05 — Versioning and deprecation

- SemVer 2.0.0 mandatory for standard, published shared contracts and released skill packages.
- Public shared contracts and skill interfaces: 90 calendar days minimum notice.
- Internal rule/catalog entries: 30 calendar days minimum notice.
- Emergency security/legal/privacy/integrity withdrawal may be faster with documented rationale, immediate mitigation and affected-consumer notice.
- Consumers declare supported contract versions; unsupported versions fail explicitly unless a compatibility adapter is declared.
- Historical results retain exact versions used.

### GOV-06 — Shared Context Profiles

- Registry: `governance/profile-registry/`.
- Shared Profiles: Governance Owner. Specialist Profiles: publishing skill.
- Workflow: proposal → review → approval → SemVer publication → deprecation/retirement.
- Composition acyclic, explicit and deterministic; no silent global override.
- Legal/security/privacy/contractual constraints cannot be weakened; most restrictive constraint prevails.
- Same-level conflict blocks resolution until explicit owner decision.

### GOV-07 — Integration model

- Manual Referral/Handoff is the baseline.
- Automated orchestration is optional unless a specific workflow declares it.
- Specialist skills own domain outputs and judgments. Orchestrator owns workflow state/routing/dependencies only.
- Adapters translate and validate contracts and enforce technical boundaries; no specialist business logic.
- Human approval required for high-impact, external, destructive or irreversible actions under §28.4.
- Bounded retries, idempotency for side effects, explicit partial-failure records and fail-closed behavior.
- Runtime v0.1.0 remains technical preview and is not approved for production.

### GOV-08 — Records retention and access

| Record class | Minimum |
|---|---:|
| Adoption/governance/conformance decisions | 7 years |
| Operational run logs/telemetry | 1 year |
| Evidence | 3 years after replacement/expiry; 7 years if used to support formal decision |
| Exceptions | 2 years after closure/expiry; 7 years if used to support formal decision |

Longest overlapping period applies. Law, contract, legal hold or mandatory policy overrides. Backups daily, rolling 30 days, encrypted; restore test quarterly. Privileged access, export and deletion are logged. Secrets and unnecessary personal data are redacted.

## 4. G2 — Technical review

**Result:** `PRELIMINARY — PROCEED TO PILOT WITH CONDITIONS`; **formal G2:** `IN PROGRESS — NOT ACCEPTED`.

| Review area | Preliminary result |
|---|---|
| TR-01 Normative completeness | Partially compliant pending clarification of “authorized owner” in §34.3 item 3 |
| TR-02 Architectural consistency | Compliant in internal desk review |
| TR-03 Contracts and schemas | Compliant with GOV-03 implementation controls |
| TR-04 Evidence and verification | Compliant in text; evidence execution remains ecosystem-specific |
| TR-05 Security and permissions | Compliant in text; implementation security evidence remains open |
| TR-06 Lifecycle | Compliant in desk review |
| TR-07 Evaluation and gates | Compliant in desk review |
| TR-08 Applicability/proportionality | Compliant subject to pilot burden measurement |

The originally supplied reference `§34.3.3` is corrected to `§34.3 item 3`. `§9.2` does not mandate automated validation; this is a recommendation, not a defect. `§16.4` requires boundary validation and compatibility/deprecation policy; the test plan is an ecosystem control, not a missing normative clause. See `TECHNICAL-REVIEW-REPORT-v1.0.0.md`.

Independent reviewer remains unassigned; G2 is not accepted.

## 5. G3 — Pilot conformance

| Slot | Actual candidate | State |
|---|---|---|
| Audit / Evaluation | `software-levels.level-6-security-gate@1.0.1` (separate Quality Gate package) | Preliminary static screen; Not Assessed |
| Design / Specification | `software-construction.data-architecture-engineer@0.1.0` | Preliminary static screen; Not Assessed |
| Construction / Implementation | `software-construction.backend-construction-engineer@0.1.0` | Preliminary static screen; Not Assessed |
| Transformation / Migration | No candidate in v0.5.0 archive | Blocked — no package |
| Orchestration / Workflow | `software-construction.software-construction-orchestrator@0.1.0` | Preliminary static screen; Not Assessed |

The names `security-auditor`, `architecture-designer`, `code-builder`, `framework-migrator` and `workflow-coordinator` in the earlier draft were not actual package IDs and have been replaced with identities present in the archive where possible. No Transformation skill is present; it has not been invented or misclassified.

**Pilot result:** `INCOMPLETE — NOT ACCEPTED`. Four candidates have preliminary static records; none has completed full clause-level behavioral assessment or independent review. The Transformation slot blocks completion.

## 6. Findings and exceptions

- `TR-01-F01`: clarify the authority class for “authorized owner” in §34.3 item 3; locally mitigated by GOV-06, independent confirmation open.
- `TR-01-R01`: automated validation matrix is a recommendation, not a normative defect.
- `TR-03-R01`: compatibility test plan is an implementation control and is now included.
- `TR-05-R01`: independent security testing is an implementation evidence gap, not a defect in §33.7.
- `TR-08-R01`: authoring burden must be measured during pilot.

`G0-CONFLICT-01`, `G2-EX-01`, and `G3-EX-01` are disclosed controls/open exceptions, not approved waivers. They cannot be self-approved by the conflicted role-holder.

## 7. Source freeze and provenance

| Field | Value |
|---|---|
| Standard path | `standards/SKL-STD-001-v1.2.0.md` |
| Standard SHA-256 | `e575245c04376a4b09b19fb448c8fac8b1f074bea08398d5e82c671777ea2af3` |
| Input archive | `software-construction-ecosystem-v0.5.0(1).zip` |
| Input archive SHA-256 | `669c55d0a590fb2179169e8fc67e95c3fa989851cb50dc976429ef65ae073f75` |
| Git commit/tag | Not supplied in ZIP; not invented |
| Immutable source identifier | Input archive SHA-256 + exact standard-file SHA-256 |

## 8. Dates and transition

| Field | Value |
|---|---|
| Approval date | Not assigned; must be actual date of signed G5 decision |
| Proposed effective date | `2027-04-15`, only if G5 approval precedes it |
| Transition period | 90 calendar days, through `2027-07-14` inclusive |
| Conflict review | `2027-03-31` |
| Dual-role arrangement expiry | `2027-12-30` |

## 9. Gate status

| Gate | State | Remaining closure evidence |
|---|---|---|
| G0 | `CONDITIONALLY RECORDED` | Signed role authorization; independent review arrangement |
| G1 | `DECISIONS SELECTED` | Ratify decision register and linked policy |
| G2 | `IN PROGRESS — NOT ACCEPTED` | Independent technical reviewer and signed report |
| G3 | `INCOMPLETE — BLOCKED` | Transformation candidate; full five assessments; independent pilot review |
| G4 | `PARTIAL` | Complete final source package, signed reports and publication location |
| G5 | `OPEN` | Authorized approval against exact standard hash after G2/G3/G4 closure |
| G6 | `OPEN` | Effective date reached; publish notice and set status Effective |

## 10. Critical path

1. Ratify GOV-01…GOV-08 and role assignment record.
2. Appoint independent technical reviewer and pilot evaluator; record their qualifications, scope and conflict declarations.
3. Complete independent G2 review and disposition TR-01-F01.
4. Supply a real Transformation / Migration skill package or formally amend the pilot scope through an authorized decision.
5. Execute five pilot assessments, including adversarial, negative, out-of-scope, permissions and failure/recovery scenarios; obtain independent review.
6. Complete G4 index and verify hashes/manifest.
7. Obtain signed G5 approval with immutable reference and actual approval date.
8. On or after the approved effective date, publish notice and change status to `Effective`.

## 11. Final readiness statement

**`NOT READY FOR FORMAL APPROVAL`**. Policy choices have been prepared and source hashes are available, but independent review, pilot completion and formal approval remain outstanding. The standard remains `Proposed — For Adoption`.
