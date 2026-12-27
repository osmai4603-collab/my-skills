# Rules Catalog — Delivery Orchestrator

**Catalog version:** `1.0.0`
**Applicability:** Coordination decisions only. Specialist and independent gate rules remain authoritative.

| Rule ID | Normative rule | Verification / evidence |
|---|---|---|
| `DO-01-minimum-sufficient-owners` | MUST select the smallest available specialist owner set that can provide requested outputs; explain material exclusions. | Selection rationale and ownership map |
| `DO-02-single-primary-owner` | MUST preserve exactly one primary owner per specialist artifact or authoritative decision. | WorkPackage/ownership uniqueness check |
| `DO-03-contract-derived-dag` | MUST derive dependencies from versioned contracts, explicit decisions, or user constraints; label hard/soft/synchronization edges. | Edge rationale and contract refs |
| `DO-04-cycle-stop` | MUST stop affected scheduling on dependency cycles; MUST NOT silently remove or reorder an edge. | DAG check and cycle path |
| `DO-05-ready-before-dispatch` | MUST NOT dispatch a consumer until mandatory inputs are present, compatible, fresh, and at required status/approval. | Readiness decision and inventory snapshot |
| `DO-06-safe-parallelism` | MUST parallelize only ready work with bounded WIP and no unresolved shared write/resource/decision/version conflict; otherwise serialize. | Schedule rationale, WIP and conflict checks |
| `DO-07-explicit-handoff` | MUST require explicit receiver accept/reject/block response; dispatch or silence is not acceptance. | Handoff status, response and transition evidence |
| `DO-08-status-separation` | MUST keep workflow, implementation, verification, handoff, artifact, and QG statuses distinct. | Record/schema check and report |
| `DO-09-audit-independence` | MUST route to the named independent gate owner and copy returned verdict/status without recalculation; MUST NOT issue a QG verdict. | Gate owner and source report refs |
| `DO-10-human-authority` | MUST route product, business, architecture, security-risk, scope, and release decisions to an authorized owner. | Decision/approval reference |
| `DO-11-scope-containment` | MUST dispatch only within explicit scope and action-specific authority. | WorkPackage scope, profile and approval refs |
| `DO-12-version-freshness` | MUST pin artifact/contract versions and flag stale or incompatible inputs. | Inventory snapshot and compatibility result |
| `DO-13-bounded-retry` | MUST retry only after explicit retryability, attempt bounds, idempotency/side-effect reconciliation, and required baseline recheck. | Attempt record and recovery evidence |
| `DO-14-partial-failure-preservation` | MUST preserve completed work, partial execution, blocked branches, failures, and cancellations distinctly. | Run/WorkPackage states and completion report |
| `DO-15-brownfield-baseline` | MUST require executor-owned baseline and protected/dirty-path inventory before a Brownfield write; stop on unclassified drift. | Baseline, ChangeSet, diff and status refs |
| `DO-16-no-inferred-completion` | MUST claim completion only against declared acceptance checks and supplied evidence; MUST NOT infer QG pass, release readiness, or production support. | Completion matrix and source records |
| `DO-17-wip-enforcement` | MUST keep active work within explicit WIP limits; when a limit is reached, surface queue/blocker status rather than silently adding work. | WIP ledger and limit rationale |
| `DO-18-coordination-only` | MUST NOT author or modify specialist artifacts, issue specialist findings, or assume specialist permission. | Changed-path/owner review |

## Authority and sources
Rules are grounded in role 1 of `docs/analysis/ROLE_BASED_ECOSYSTEM_ARCHITECTURE_ANALYSIS.md`; the current `skills/software-construction-orchestrator/references/rules-catalog.md` (`ORCH-01`–`ORCH-16`); the shared `ROLE-PACKAGE-STANDARD-v1.0.0.md`; and `SKL-STD-001 v1.2.0`. Where these sources conflict, stop and refer the matter to the owning authority; this role catalog does not override a specialist or gate rule.

Any exception requires a recorded rationale and authorized decision, and must not waive statutory, security, privacy, or independent-audit constraints. Change rule meaning only through a versioned package change and regression review.
