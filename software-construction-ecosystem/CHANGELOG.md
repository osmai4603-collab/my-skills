# سجل تغييرات منظومة إنشاء البرمجيات

## 2.4.0 — 2026-12-24

- استبدال Orchestrator Runtime المكتوب بـGo بنموذج Editor-Native، وحذف مجلد runtime من الحزمة دون إجراء إصلاحات على مشروع Go.
- إضافة سياسة تنفيذ موحدة للمهارات داخل محررات الأكواد وسجل تقدم `EditorWorkflowLedger@1.0.0`.
- إضافة `ProjectDiscoveryRecord@1.0.0` و`SolutionCapabilityMap@1.0.0` و`FunctionalTraceabilityMatrix@1.0.0`.
- تحسين اكتشاف طبيعة المشروع واشتقاق المكونات والمعماريات والتقنيات واختيار المهارات وفق القدرات والتغطية.
- تعزيز التحقق الوظيفي على مستويات التصميم والتنفيذ والتكامل/القبول.
- إبقاء حالات الاعتماد والتقييم المستقلة دون تغيير؛ لا يُدعى اعتماد تشغيلي أو إنتاجي.


## 2.3.0 — 2026-12-23

- إضافة إطار تقييم فردي لمطابقة كل ملف مهارة مقابل `SKL-STD-001 v1.2.0` مع الفصل بين Static Inventory وEvidence-based Conformance Review وBehavioral/Operational Qualification.
- جرد 87 تعريف مهارة: 65 مهارة ذرية ضمن الأدوار، و15 حزمة توافق قديمة محفوظة، و7 مهارات بوابات جودة بمعرفات محلية معلنة لا تستخدم كمعرفات Runtime.
- إنشاء كتالوج من 47 ضابطاً مجمعاً مع مستوى الإلزام ومراجع المعيار، ومصفوفة 4,089 صفاً تغطي كل مهارة وكل ضابط.
- إنشاء مصفوفة تتبع لـ116 عنواناً/بنداً معيارياً مرقماً: 82 ربطاً مباشراً و34 ربطاً موروثاً؛ لا توجد بنود غير مرتبطة في هذه الخريطة.
- إضافة سجلات خط أساس وسجلات عمل منفصلة لكل مهارة، مع ترقية توافقية تحفظ بيانات المراجعين عند إضافة حقول المخطط الجديدة.
- إضافة التحقق من هوية المهارة وإصدارها وبصمتها، ومن دليل SHA-256 ومسار الدليل ونطاق الضوابط، ومن مراجعات Domain وQA والأمن/الخصوصية وبوابات G1–G6.
- ربط قرارات المطابقة بتمييز `MUST` و`SHOULD`، واشتراط مراجع بوابات مناسبة؛ لا يمكن تسجيل المطابقة الكاملة اعتماداً على مؤشرات الملفات أو متوسط الدرجات.
- توثيق مواءمات Archetype غير المحسومة وأوجه نقص Skill ID المضمنة دون اختلاق هوية Runtime أو تعديل بيانات المصدر بصمت.
- الحالة عند الإصدار: كل سجلات المهارات الـ87 `NOT_ASSESSED`؛ لا تُعلن أي مهارة متوافقة أو معتمدة. لا يزال التأهيل السلوكي الفعلي محجوباً لعدم وجود Adapter موثوق.
- حالة التحقق: مدقق المنظومة 0 أخطاء؛ 86 اختبار Python ناجحاً واختبار Race واحد مؤجل من مجموعة Python ويُشغّل منفصلاً؛ `go test ./...` و`go vet ./...` ناجحان؛ تشغيل `go test -race ./...` تجاوز المهلة المتاحة ولم يُسجل نجاحه.
- يظل `SKL-STD-001 v1.2.0` مرجعاً هندسياً منشوراً (`Published — Engineering Reference`) وليس شهادة اعتماد تلقائية للمنظومة أو مهاراتها.

## 2.2.0 — 2026-12-23

- إصدار تعريب عربي لتعريفات المهارات الأساسية في المنظومة.
- ترجمة جميع ملفات `SKILL.md` وعددها 80: خمسة عشر تعريفاً علوياً وخمسة وستون تعريفاً تخصصياً تابعاً للأدوار.
- الحفاظ على معرّفات المهارات وأسماء الملفات ومساراتها وإصدارات العقود ومفاتيح JSON/YAML ومعرفات القواعد والقيم البرمجية وحالات دورة الحياة دون تغيير.
- إضافة سجل توطين عربي يربط معرّفات المهارات بعناوينها العربية ومسارات ملفاتها.
- ترجمة README الرئيسي وإضافة بيان واضح لنطاق التعريب وحدوده.
- لم يتغير أي مخطط عقد أو ملف JSON/YAML تشغيلي أو شيفرة Runtime بسبب التعريب.
- لا يغير هذا الإصدار حالات Draft / NOT ASSESSED ولا يمنح اعتماداً سلوكياً أو تشغيلياً أو إنتاجياً.
- ملفات المراجع والقوالب والأمثلة والاختبارات والسياسات والمعايير المضمنة ليست كلها مترجمة في هذا الإصدار؛ يظل هذا النطاق موثقاً ضمن بيان التعريب.

# Changelog — Software Construction Skills Ecosystem

## 2.1.0 — 2026-12-23

- Upgraded the Product Manager role package to 1.1.0 and all four Product Manager skills to 1.1.0 (Draft).
- Added role-local versioned control/evidence contracts, semantic validation, examples, and skill-specific acceptance, negative, and evaluation cases.
- Formalized ProductBrief single-writer ownership, sidecar revision/approval control, product-level slicing and batch semantics, independent Product Backlog lifecycle, feedback/outcome follow-up, business acceptance, and separate release authorization.
- Reconciled the requirements-analyst ProductBrief consumer with the exact shared ProductBrief@1.0.0 schema; removed the obsolete ambiguous ProductBrief alias.
- Kept shared ProductBrief@1.0.0 unchanged for compatibility.
- No skill behavioral approval, QG verdict, release authorization, or production readiness is claimed; behavioral adapters and independent evaluation remain external prerequisites.


## 2.0.0 — 2026-12-22

- Added 16 role packages under `roles/`, with role manifests, atomic skill
  indexes, SOPs, contracts, policies, profiles and acceptance evidence.
- Added role-registry loading and startup wiring in the Go runtime; registry
  entries remain disabled/draft until separate approval and trusted adapter
  evaluation.
- Added runtime enforcement for role `write_scope`, fail-closed path
  containment, and role-scope conflict serialization.
- Extended ecosystem validation for role packages and role manifests.
- Added Greenfield, Brownfield/Evolution and QG-independence vertical-slice
  evidence. These are local fixture and documentary checks, not independent
  quality-gate verdicts or production approval.
- Added `skills/DEPRECATION_INDEX.md` as a compatibility-only migration map;
  legacy `skills/` files are retained and not deleted.
- Refreshed the package manifest for v2.0.0. No production, behavioral,
  security, release or QG approval is claimed by this reconstruction.

## 0.8.0 — 2026-12-22

- Added a Gold Dataset qualification runner that freezes all 126 scenario fixtures and skill package hashes, supports a trusted adapter command without shell invocation, and records `BLOCKED_NO_ADAPTER` or `CAPTURED_PENDING_REVIEW` evidence states without mutating source cases.
- Hardened qualification evidence integrity with path-safe immutable run IDs, single execution per run ID, queue re-derivation against current fixture/package hashes, run-record schema validation and adapter argument redaction.
- Added independent evaluator record schema and adjudication logic requiring two distinct reviewers, all nine cases, evidence hashes, assertion agreement, critical-failure review, per-dimension floors and the pre-registered weighted threshold.
- Added static qualification for all 110 local Context Profiles, including 105 singleton and all 5,460 pairwise resolver combinations; generated a 110-row domain-owner review queue.
- Fixed three local/shared-registry Profile incompatibility drifts and incremented their draft pre-activation Profile patch versions.
- Corrected Domain Modeling Profile documentation so aliases and discovery-only guidance are not represented as operationally active or automatically resolved.
- Hardened Runtime API authorization-scheme parsing and cancellation request validation; malformed or unknown cancellation JSON now returns 400 without a side effect.
- Added Runtime fixture integration tests for a three-stage requirements → domain → architecture workflow and fail-closed downstream blocking after a non-retryable prerequisite failure.
- Added API boundary tests for trailing JSON, oversized payloads and malformed/unknown cancellation fields.
- Added qualification runner tests for run-ID traversal/reuse protection, frozen-queue tampering, run-record schema conformance and evidence-preserving adapter protocol capture.
- Bumped Runtime to `0.1.2` and documented the remaining RBAC, identity, tenant-isolation, backup/restore, telemetry and independent security-review blockers.
- Kept all skill and Profile behavioral capability states unassessed/disabled. Gold executions are blocked because no trusted skill adapter/model gateway is connected; no synthetic pass or 10/10 claim is manufactured.

## 0.7.0 — 2026-12-22

- Repaired the positive-example contract test so examples are actually collected and verified; added count assertions to prevent vacuous success.
- Made the package validation runner reproducible from an extracted archive using the active Python interpreter and package-local inputs only.
- Introduced a strict ContextProfile v2.0.0 schema/registry and deterministic fail-closed resolver; unknown, ambiguous, malformed, duplicate, multi-version and incompatible selections are blocked or left unresolved.
- Normalized 110 local Profile files and consolidated ownership in the shared registry; retained all operational Profile claims as `NOT ASSESSED`.
- Expanded the Gold Dataset to 126 structured synthetic scenario specifications (14 roles × 9 behavior/risk classes); all remain `NOT_RUN` / `NOT_ASSESSED` pending real execution and independent review.
- Hardened Runtime defaults and configuration validation: loopback listener by default, explicit non-loopback opt-in, bounded poll interval and worker count.
- Added an executable check that Runtime registry skill IDs and versions match the package inventory; corrected the Solution Architecture registry version to `0.2.0`.
- Reconciled current architecture and release documentation with ecosystem `0.7.0`, Runtime `0.1.1`, and the policy that `SKL-STD-001 v1.2.0` is a Published Engineering Reference only.
- Preserved all skills as draft/unassessed/disabled and Runtime as a technical preview; no behavioral approval or production readiness is claimed.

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
