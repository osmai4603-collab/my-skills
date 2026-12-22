# الخطة التنفيذية الرئيسية: إعادة بناء منظومة بناء البرمجيات وفق نموذج الأدوار الهندسية

## بيانات الخطة

| الحقل | القيمة |
| --- | --- |
| **Plan ID** | `PLAN-SCE-ROLE-REBUILD` |
| **الإصدار** | `1.0.0` |
| **الحالة** | `BASELINED` (معتمدة من صاحب الشركة بتاريخ `2026-12-22`؛ بانتظار أمر بدء التنفيذ) |
| **مالك الخطة** | `delivery-orchestrator` (بتفويض من صاحب الشركة) |
| **تاريخ الإنشاء/التحديث** | `2026-12-22T04:28:00+03:00` |
| **البيان المنظم** | [`execution-plan.json`](execution-plan.json) |
| **المرجع التحليلي** | [`ROLE_BASED_ECOSYSTEM_ARCHITECTURE_ANALYSIS.md`](../../../software-construction-ecosystem/docs/analysis/ROLE_BASED_ECOSYSTEM_ARCHITECTURE_ANALYSIS.md) |
| **ملفات المراحل التفصيلية** | [`phases/`](phases/) (`P1` إلى `P5`) |

---

## 1. الملخص والنتيجة المستهدفة

- **المشكلة/الحاجة:** تعاني منظومة `software-construction-ecosystem` (`v0.6.1`) من هيكل مسطح تحت `skills/` يخلط بين "الدور الهندسي" و"المهارة الفردية"، ويفتقر إلى دور `product-manager`، وإلى تفعيل دور `migration-evolution-engineer` ومسارات التعديل والصيانة (`Brownfield & Feature Evolution`)، وإلى تعريف آلي لخصائص الدور وحدود كتابته.
- **النتيجة النهائية القابلة للتحقق:** منظومة متكاملة من **16 دورًا هندسيًا** في `roles/<role-slug>/` (4 طبقات + طبقة التدقيق المستقلة `software-levels` `QG-1..QG-7`)، يمتلك كل دور فيها مجلده المستقل، وملف `ROLE.yaml` موثق، ومهاراته الفرعية الدنيا اللازمة (`3–5` مهارات لكل دور)، وأساليبه المعيارية (`SOPs`)، وعقوده، مع تكامل كامل مع `orchestrator-runtime/` والمدقق الآلي `validate_ecosystem.py`.
- **مؤشرات النجاح:**
  1. تغطية 100% من المتطلبات (`REQ-001`..`REQ-018`) بمهام ومعايير قبول.
  2. نجاح `validate_ecosystem.py` (`TOTAL_ERRORS=0`) و`go test -race ./...`.
  3. اجتياز المحاكاة الرأسية للسيناريوهات الثلاثة (`Greenfield`, `Brownfield`, `Feature Evolution`) دون أي انتهاك لاستقلالية `QG-1..QG-7`.

---

## 2. النطاق

### داخل النطاق

- تصميم واعتماد مخطط `role-manifest.schema.json`، وعقد `ProductBrief@1.0.0`، ومعيار `ROLE-PACKAGE-STANDARD-v1.0.0.md`، وقوالب الأدوار.
- بناء مجلدات `roles/<role-slug>/` للأدوار الـ 16 وتجزئة المهارات الـ 15 الحالية مع استحداث `product-manager` وتفعيل `migration-evolution-engineer`.
- تحديث `orchestrator-runtime/` (السجل وعزل `write_scope`) ومدقق `validate_ecosystem.py`.
- تنفيذ اختبارات المحاكاة الرأسية للسيناريوهات الثلاثة والتحقق من استقلالية بوابات الجودة.
- توفير طبقة التوافق المرحلية لمجلد `skills/` وتحديث الوثائق الرئيسية و`MANIFEST.sha256`.

### خارج النطاق

- تعديل معايير أو أحكام بوابات الجودة السبع `software-levels` (`QG-1..QG-7`).
- حذف مجلد `skills/` نهائيًا قبل موافقة صاحب الشركة في المرحلة `P5`.
- ربط نماذج LLM خارجية أو نشر المحرك في بيئة إنتاجية حية.

---

## 3. سجل المصادر (`Sources`)

| Source ID | النوع | المسار / المرجع | الإصدار / التاريخ | حالة المراجعة |
|---|---|---|---|---|
| `SRC-001` | `SPECIFICATION` | [`ROLE_BASED_ECOSYSTEM_ARCHITECTURE_ANALYSIS.md`](../../../software-construction-ecosystem/docs/analysis/ROLE_BASED_ECOSYSTEM_ARCHITECTURE_ANALYSIS.md) | `1.0.0` | `REVIEWED` |
| `SRC-002` | `SPECIFICATION` | [`SKL-STD-001-v1.2.0.md`](../../../software-construction-ecosystem/standards/SKL-STD-001-v1.2.0.md) | `1.2.0` | `REVIEWED` |
| `SRC-003` | `ADR` | [`ARCHITECTURE_DECISIONS.md`](../../../software-construction-ecosystem/architecture/ARCHITECTURE_DECISIONS.md) | `0.3.0` | `REVIEWED` |
| `SRC-004` | `API_CONTRACT` | [`CONTRACTS_OVERVIEW.md`](../../../software-construction-ecosystem/contracts/CONTRACTS_OVERVIEW.md) | `1.2.0` | `REVIEWED` |
| `SRC-005` | `CODE` | [`validate_ecosystem.py`](../../../software-construction-ecosystem/validation/validate_ecosystem.py) | `0.6.1` | `REVIEWED` |
| `SRC-006` | `CODE` | [`orchestrator-runtime/README.md`](../../../software-construction-ecosystem/orchestrator-runtime/README.md) | `0.1.0` | `REVIEWED` |
| `SRC-007` | `USER_REQUEST` | طلب المستخدم (صاحب الشركة) لبناء الخطة وتقسيمها والتحقق من مهارات كل دور | `2026-12-22` | `REVIEWED` |

---

## 4. التحقق من الحد الأدنى للمهارات اللازمة لكل دور (`Role Skill Sufficiency Matrix`)

تم تدقيق الأدوار الـ 16 لضمان أن كل دور يمتلك **الحد الأدنى الكافي** من المهارات الفرعية للعمل باستقلالية في مسارات البناء الجديد، التعديل القائم، وتطوير الميزات:

| # | الدور (`roles/<slug>`) | الطبقة | عدد المهارات الدنيا | المهارات الفرعية المعتمدة (`skills/`) | التحقق من الكفاية |
|---|---|---|---|---|---|
| 1 | `delivery-orchestrator` | Control | 5 | `intake-and-scope-framing`, `dag-planning-and-workpackages`, `handoff-and-dependency-control`, `wip-and-baseline-governance`, `audit-routing-and-reporting` | كافٍ (يغطي WIP وBaseline) |
| 2 | `product-manager` | Product | 4 | `product-vision-and-prd`, `feature-slicing-and-batching`, `feedback-and-backlog-evolution`, `business-acceptance-and-release-signoff` | كافٍ (يغطي الدفعات والقبول) |
| 3 | `requirements-analyst` | Product | 4 | `elicitation-and-stakeholder-mapping`, `requirement-specification-and-nfrs`, `baseline-and-traceability-governance`, `requirement-change-impact-analysis` | كافٍ (يغطي تحليل أثر التغيير) |
| 4 | `ux-ui-designer` | Product | 4 | `user-journeys-and-ia`, `interaction-and-state-matrices`, `design-system-and-accessibility`, `design-handoff-and-fidelity-review` | كافٍ (يغطي مراجعة الدقة) |
| 5 | `domain-architect` | Architecture | 3 | `ubiquitous-language-and-glossary`, `bounded-contexts-and-context-map`, `domain-invariants-and-rules` | كافٍ (DDD كامل) |
| 6 | `solution-architect` | Architecture | 4 | `system-views-and-adrs`, `quality-attributes-and-coupling`, `brownfield-discovery-and-debt`, `technology-selection-and-architecture-governance` | كافٍ (يغطي Brownfield والحوكمة) |
| 7 | `data-architect` | Architecture | 4 | `conceptual-logical-physical-modeling`, `transactions-consistency-indexing`, `data-lifecycle-and-migration-design`, `data-classification-and-privacy-design` | كافٍ (يغطي الخصوصية وPII) |
| 8 | `api-contract-architect` | Architecture | 4 | `sync-api-contracts`, `async-event-contracts`, `error-models-and-compatibility`, `api-security-and-rate-limit-contracts` | كافٍ (يغطي أمان العقود) |
| 9 | `backend-engineer` | Construction | 5 | `service-and-handler-implementation`, `persistence-and-migration-coding`, `workers-and-async-processing`, `backend-security-and-error-handling`, `backend-unit-and-integration-tests` | كافٍ (يغطي الأمن والاختبار) |
| 10 | `frontend-engineer` | Construction | 5 | `app-shell-and-routing`, `ui-components-and-design-tokens`, `state-and-api-client-integration`, `responsive-and-a11y-implementation`, `frontend-ui-tests` | كافٍ (يغطي الاستجابة والوصولية) |
| 11 | `system-integrator` | Construction | 4 | `adapters-and-protocol-bridges`, `e2e-flow-composition`, `integration-resilience-and-retries`, `integration-verification` | كافٍ (يغطي الصمود والمحاولات) |
| 12 | `migration-evolution-engineer` | Construction | 4 | `legacy-to-target-mapping`, `cutover-and-rollback-runbooks`, `data-backfill-and-reconciliation`, `brownfield-refactoring-and-strangler-patterns` | كافٍ (يغطي تحديث Brownfield) |
| 13 | `quality-engineer` | Enabling | 4 | `test-strategy-and-planning`, `automated-test-suites-and-fixtures`, `performance-regression-and-contract-testing`, `ci-quality-gates-integration` | كافٍ (يغطي التراجع والأداء) |
| 14 | `security-engineer` | Enabling | 4 | `threat-modeling-and-security-design`, `security-controls-and-secure-coding`, `supply-chain-and-vulnerability-ops`, `security-verification-and-qg6-evidence` | كافٍ (يغطي NIST SSDF وSDL) |
| 15 | `platform-engineer` | Platform | 4 | `ci-cd-and-golden-paths`, `containers-and-iac`, `environment-and-secret-hygiene`, `artifact-provenance-and-release` | كافٍ (يغطي الأسرار والبيئات) |
| 16 | `sre-observability-engineer` | Platform Ops | 3 | `telemetry-and-otel-instrumentation`, `slis-slos-and-error-budgets`, `alerting-runbooks-and-recovery` | كافٍ (يغطي Google SRE الكامل) |

---

## 5. المراحل التنفيذية (كل مرحلة في ملف مستقل)

| Phase ID | المرحلة | ملف المرحلة التفصيلي | المهام | المتطلبات المغطاة | بوابة الخروج |
|---|---|---|---|---|---|
| `P1` | تأسيس العقود والمعايير وقوالب الأدوار | [`P1-contracts-and-standards.md`](phases/P1-contracts-and-standards.md) | `P1-01`..`P1-04` | `REQ-001`..`REQ-004` | `G1/G2 Schema Gate` |
| `P2` | بناء مجلدات الأدوار الـ 16 وترحيل وتجزئة المهارات | [`P2-roles-scaffold-and-migration.md`](phases/P2-roles-scaffold-and-migration.md) | `P2-01`..`P2-07` | `REQ-005`..`REQ-011`, `REQ-017` | `Role Completeness Review` |
| `P3` | تكامل محرك التشغيل (Runtime) والمدقق الآلي | [`P3-orchestrator-runtime-integration.md`](phases/P3-orchestrator-runtime-integration.md) | `P3-01`..`P3-03` | `REQ-012`..`REQ-014` | `Runtime & Validator Gate` |
| `P4` | التحقق الرأسي الشامل عبر السيناريوهات الثلاثة | [`P4-vertical-slice-verification.md`](phases/P4-vertical-slice-verification.md) | `P4-01`..`P4-03` | `REQ-015`..`REQ-017` | `G4/G5 Integration Gate` |
| `P5` | الإيقاف التدريجي للهيكل المسطح وتحديث المرجعيات | [`P5-deprecation-and-cutover.md`](phases/P5-deprecation-and-cutover.md) | `P5-01`..`P5-02` | `REQ-018` | `G6 Release Readiness Gate` |

---

## 6. رسم الاعتماديات وموجات التنفيذ (`DAG & Waves`)

```mermaid
flowchart LR
    P1_01["P1-01 Schema"] --> P1_04["P1-04 Templates"]
    P1_02["P1-02 Standard"] --> P1_04
    P1_03["P1-03 ProductBrief"] --> P2_02["P2-02 PM Role"]
    P1_04 --> P2_01["P2-01 Orch"]
    P1_04 --> P2_02
    P1_04 --> P2_03["P2-03 Prod/UX"]
    P1_04 --> P2_04["P2-04 Arch"]
    P1_04 --> P2_05["P2-05 Build"]
    P1_04 --> P2_06["P2-06 Enable"]
    P2_01 & P2_02 & P2_03 & P2_04 & P2_05 & P2_06 --> P2_07["P2-07 Matrix & SOPs"]
    P2_07 --> P3_01["P3-01 Registry"]
    P2_07 --> P3_03["P3-03 Validator"]
    P3_01 --> P3_02["P3-02 WriteScope"]
    P3_02 & P3_03 --> P4_01["P4-01 Greenfield"]
    P3_02 & P3_03 --> P4_02["P4-02 Brownfield"]
    P4_01 & P4_02 --> P4_03["P4-03 QG Audit"]
    P4_03 --> P5_01["P5-01 Deprecation"]
    P5_01 --> P5_02["P5-02 Manifest & Docs"]
```

| Wave ID | المهام | النمط | أقصى تزامن | مالك التكامل |
|---|---|---|---|---|
| `WAVE-001` | `P1-01`, `P1-02`, `P1-03` | `PARALLEL` | 3 | `delivery-orchestrator` |
| `WAVE-002` | `P1-04` | `SINGLE` | 1 | `delivery-orchestrator` |
| `WAVE-003` | `P2-01`, `P2-02`, `P2-03`, `P2-04`, `P2-05`, `P2-06` | `PARALLEL` | 6 | `delivery-orchestrator` |
| `WAVE-004` | `P2-07` | `SINGLE` | 1 | `delivery-orchestrator` |
| `WAVE-005` | `P3-01`, `P3-03` | `PARALLEL` | 2 | `delivery-orchestrator` |
| `WAVE-006` | `P3-02` | `SINGLE` | 1 | `backend-engineer` |
| `WAVE-007` | `P4-01`, `P4-02` | `PARALLEL` | 2 | `quality-engineer` |
| `WAVE-008` | `P4-03` | `SINGLE` | 1 | `security-engineer` |
| `WAVE-009` | `P5-01` | `SINGLE` | 1 | `delivery-orchestrator` |
| `WAVE-010` | `P5-02` | `SINGLE` | 1 | `delivery-orchestrator` |

---

## 7. مصفوفة التتبع والمخاطر وبوابات الجاهزية (`PG0–PG8`)

- **تغطية المتطلبات:** `18 / 18` (`100%` من متطلبات `IN_SCOPE` مربوطة بمهام ومعايير قبول `AC-001..AC-020`).
- **القرارات والأسئلة المفتوحة:** راجع [`decisions.md`](decisions.md).
- **سجل التغييرات:** راجع [`change-log.md`](change-log.md).

| البوابة | الحالة | المرجع / الدليل |
|---|---|---|
| `PG0` Source Sufficiency | `PASS` | `SRC-001`..`SRC-007` مسجلة ومراجعة |
| `PG1` Requirement Integrity | `PASS` | `REQ-001`..`REQ-018` ذرية ومرتبطة بمصادرها |
| `PG2` Current-State & Gap | `PASS` | موثق في `ROLE_BASED_ECOSYSTEM_ARCHITECTURE_ANALYSIS.md` |
| `PG3` Work Decomposition | `PASS` | 5 مراحل، 18 مهمة بمسارات ملكية واضحة |
| `PG4` Dependency Integrity | `PASS` | DAG صالح بدون دورات (مفحوص بـ `validate_plan.py`) |
| `PG5` Parallelism Assessment | `PASS` | 10 موجات مع تحليل عزل المسارات (`owned_paths`) |
| `PG6` Acceptance Traceability | `PASS` | `AC-001`..`AC-020` مرتبطة بطرق تحقق وأدلة |
| `PG7` Risk & Feasibility | `PASS` | `RISK-001`, `RISK-002`, `ASM-001` موثقة |
| `PG8` Baseline Integrity | `PASS` | الخطة معتمدة `BASELINED` بعد حسم `DEC-001`, `DEC-002`, `DEC-003` واجتياز المدقق |
