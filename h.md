# الخطة التنفيذية لمعالجة فجوات المنظومة ومطابقة `SKL-STD-001 v1.2.0`

**المنظومة المستهدفة:** `software-construction-ecosystem` (`v2.3.0`)  
**المعيار المرجعي:** `SKL-STD-001 v1.2.0`  
**الهدف:** معالجة الفجوات البنيوية والتكاملية المرصودة على مستوى الأدوار والمهارات ووقت التشغيل، ورفع المهارات من حالة `NOT_ASSESSED` إلى مطابقة موثقة بالأدلة والمراجعات المستقلة.

---

## ملخص المراحل والجدول المنطقي للتنفيذ

```mermaid
flowchart LR
    P1["المرحلة 1: الإصلاحات البنيوية وسلامة الحزمة"] --> P2["المرحلة 2: مواءمة العقود والهويات والأنماط"]
    P2 --> P3["المرحلة 3: ترقية المهارات الذرية لبنود §15"]
    P3 --> P4["المرحلة 4: توثيق الأدلة والمراجعات G1-G6"]
    P4 --> P5["المرحلة 5: التأهيل السلوكي وجاهزية Runtime"]
```

---

## المرحلة 1: الإصلاحات البنيوية الفورية وسلامة الحزمة (Integrity & Quick Fixes)

**الهدف:** إزالة التناقضات الساكنة المباشرة وإعادة سلامة التحقق التشفيري للحزمة.

| المهمة | الملف / المسار المستهدف | الإجراء المطلوب | المخرج |
|---|---|---|---|
| **1.1** إصلاح إحالات مهارة النمذجة | `skills/domain-modeling-engineer/SKILL.md` | إنشاء `references/reference-loading-lifecycle.md` و`references/ownership-boundaries.md` أو تصحيح الإحالات في السطرين 71 و95 إلى الملفات الفعلية المعتمدة. | إحالات سليمة دون مسارات مفقودة |
| **1.2** إزالة التكرار النصي | `roles/backend-engineer/skills/service-and-handler-implementation/SKILL.md` | حذف السطر المكرر (السطران 32–33). | ملف `SKILL.md` نظيف |
| **1.3** تحديث أنماط Go Runtime | `orchestrator-runtime/internal/registry/registry.go` | إضافة `"Authoring / Generation"` إلى خريطة `archetypes` (الأسطر 90–94) مع اختبار وحدة يغطي الأنماط الثمانية في `SKL-STD-001` §2.3. | دعم كامل للأنماط الـ8 في Runtime |
| **1.4** تحديث مصفوفة الملكية | `architecture/SKILL_OWNERSHIP_AND_BOUNDARY_MATRIX.md` | تحديث بند `transformation-migration-engineer` ليعكس تسجيل دور `migration-evolution-engineer` في `role-registry.json` وربط الأسماء القديمة بالأدوار الـ16. | وثيقة معمارية محدثة ومتسقة |
| **1.5** إعادة توليد البصمات | `MANIFEST.sha256` | إعادة توليد `MANIFEST.sha256` بعد تثبيت تعديلات `v2.3.0` والمرحلة 1. | `sha256sum -c MANIFEST.sha256` ناجح بنسبة 100% |

**بوابة القبول للمرحلة 1:**

- نجاح `sha256sum -c MANIFEST.sha256` دون أي تحذير أو فشل.
- نجاح `python3 validation/test_runner.py` و`go test ./...` و`go vet ./...`.

---

## المرحلة 2: مواءمة العقود والهويات والأنماط التشغيلية (Contracts, Identities & Archetypes)

**الهدف:** حسم قرارات الملكية والهوية والأنماط التي رصدها جرد المطابقة (`conformance/skill-inventory.json`).

| المهمة | النطاق المستهدف | الإجراء المطلوب | المخرج |
|---|---|---|---|
| **2.1** مواءمة عقود `ux-ui-designer` | `roles/ux-ui-designer/contracts/produces.yaml` و`skills/_index.yaml` | حسم العلاقة بين `DesignArtifact@1.0.0` (العقد العام للدور) والمخرجات الثمانية الفرعية في `_index.yaml` (إما ربط `DesignArtifact@1.0.0` كحاوية رسمية أو تفصيلها في `produces.yaml` وتحديث `ROLE_INTERACTION_MATRIX.md`). | تطابق 100% بين مخرجات الدور ومهاراته |
| **2.2** توثيق مخرجات `requirements-analyst` الفرعية | `roles/requirements-analyst/contracts/produces.yaml` | توثيق وضع `StakeholderMap@1.0.0` و`ElicitationEvidenceRegister@1.0.0` و`RequirementsTraceabilityMatrix@1.0.0` (مخرجات فرعية أو إضافتها إلى `produces.yaml`). | مصفوفة عقود واضحة دون التباس |
| **2.3** تثبيت `Skill ID` داخل `SKILL.md` | 4 مهارات في `roles/product-manager/skills/` + `skills/solution-architecture-engineer/SKILL.md` | تضمين `Skill ID` الصريح (`software-construction.skill.*`) داخل ملفات `product-manager` الأربع، وتوحيد المعرف الكامل في `solution-architecture-engineer`. | اختفاء حالات `INDEX_AUTHORITATIVE_EMBEDDED_MISSING` و`CANONICALIZED` |
| **2.4** توحيد `Primary Archetype` | 9 مهارات (`quality-engineering`، `software-construction-orchestrator`، و`QG-1`..`QG-7`) | اعتماد المالك لتحويل القيم التسع غير المعيارية إلى القيم القياسية في §2.3 (`Audit / Evaluation` و`Orchestration / Workflow`) وتحديث الملفات وإعادة توليد الجرد. | 87/87 مهارة بأنماط قياسية معتمدة |

**بوابة القبول للمرحلة 2:**

- `skill_conformance.py generate && skill_conformance.py validate` يُظهر `0` فجوات هوية في مهارات الأدوار و`0` أنماط غير معيارية.

---

## المرحلة 3: ترقية المهارات الذرية الـ61 لاستيفاء بنود §15 من `SKL-STD-001 v1.2.0`

**الهدف:** سد الفجوة الهيكلية والمضمونية في المهارات الذرية الـ61 (متوسط 47 سطراً حالياً) لترقى إلى مستوى مهارات `product-manager` (~128 سطراً) وتستوفي جميع بنود §15 المنطبقة.

1. **اعتماد قالب الترقية الموحد (§15):** استخدام القالب المرفق في حزمة المخرجات الذي يغطي البنود الـ20 (`Skill Identity`, `When to Use`, `When Not to Use`, `Primary Responsibility`, `Scope & Non-Goals`, `Supported Context Profiles`, `Inputs`, `Execution Workflow`, `Reference Loading Policy`, `Evidence & Verification Rules`, `Output / Finding Rules`, `Ownership & Referral`, `Output Format`, `Limitations`, `Validation`, `Tool & Permission Policy`, `Profile Resolution`, `Change & Recovery Policy`, `Evaluation & Calibration`, `Operational Signals`).
2. **تنفيذ الترقية على دفعات حسب الطبقات المعمارية:**
   - **الدفعة A (التخطيط والمعمارية — 19 مهارة):** `requirements-analyst`, `domain-architect`, `solution-architect`, `data-architect`, `api-contract-architect`.
   - **الدفعة B (التنفيذ والتكامل — 18 مهارة):** `ux-ui-designer`, `backend-engineer`, `frontend-engineer`, `system-integrator`.
   - **الدفعة C (الجودة والأمن والمنصة والتشغيل والترحيل والتنسيق — 24 مهارة):** `quality-engineer`, `security-engineer`, `platform-engineer`, `sre-observability-engineer`, `migration-evolution-engineer`, `delivery-orchestrator`.
3. **ربط المراجع والاختبارات:** إحالة صريحة داخل كل مهارة إلى ملفات `tests/` و`policies/` و`profiles/` التابعة للدور الأب (أو إنشاء `tests/` محلية عند الحاجة كما في `product-manager`) مع توثيق عدم الانطباق حيثما يلزم.

**بوابة القبول للمرحلة 3:**

- تغطية ≥ 18/20 من بنود §15 في كل مهارة من المهارات الذرية الـ65 (مع توثيق مبرر لأي بند غير منطبق).
- عدم كسر أي اختبار في `test_arabic_localization.py` أو `validate_ecosystem.py`.

---

## المرحلة 4: توثيق الأدلة والمراجعات المستقلة وبوابات القبول (`G1–G6`)

**الهدف:** نقل المهارات من `NOT_ASSESSED` إلى قرار مطابقة موثق (`COMPLIANT` / `PARTIALLY_COMPLIANT` / `CONDITIONALLY_COMPLIANT`) وفق `conformance/ASSESSMENT_METHOD.md`.

1. **تحويل القرائن المرشحة إلى أدلة متحققة (`evidence_register`):** فحص الملفات الفعلية لكل مهارة وتسجيل `evidence_id` و`sha256` و`verified_by` و`verified_at` في `conformance/assessments/<skill>.json`.
2. **حسم قابلية التطبيق ونتائج الضوابط الـ47 (`SCL-001`..`SCL-047`):** لكل مهارة، تحديد `APPLICABLE` / `NOT_APPLICABLE` (بمبرر وموافقة) وتسجيل `COMPLIANT` أو الفجوة الفعلية.
3. **إجراء المراجعات المستقلة:** تسجيل `Domain Review` و`QA Review` (و`Security/Privacy Review` عند انطباقه) بـ `reviewer_id` مختلف و`independent=true`.
4. **تحكيم بوابات `G1–G6` وتشغيل `adjudicate`:** إكمال بوابات `G1, G2, G3, G4, G6` (و`G5` أو `N/A` بمبرر)، ثم تشغيل:
   `python3 validation/skill_conformance.py adjudicate --skill-id '<id>'`

---

## المرحلة 5: التأهيل السلوكي وجاهزية `orchestrator-runtime`

**الهدف:** إثبات القدرة الفعلية (§4.7 و§36) والتحقق من أمان وقت التشغيل قبل أي تفعيل.

1. **بناء/ربط Adapter موثوق:** ربط بوابة تنفيذ معزولة (`idempotent`, دون أسرار إنتاجية) لتشغيل الـ126 حالة في `evaluations/` (Gold Dataset) وإزالة حالة `BLOCKED_NO_ADAPTER`.
2. **مراجعة نتائج السلوك:** إجراء مراجعتين مستقلتين لنتائج السيناريوهات وتحديث `capability_status`.
3. **حسم اختبار Go Race:** تشغيل `(cd orchestrator-runtime && go test -race ./...)` على بيئة بموارد/مهلة كافية وتسجيل النتيجة الفعلية (PASS أو العائق).
4. **تفعيل انتقائي في السجلات:** لا يُفعّل أي دور في `role-registry.json` (`enabled: true`) إلا بعد اجتياز المراحل 1–5 واعتماد `RELEASE_APPROVER`.

# حزمة مخرجات تنفيذ خطة الإصلاح والمطابقة

تضم هذه الوثيقة المخرجات العملية وقوالب التنفيذ اللازمة لتطبيق مراحل [الخطة التنفيذية]

---

## 1. مصفوفة المخرجات ومعايير القبول (Deliverables Matrix)

| المرحلة | المخرج المستهدف | المسار في المستودع | المالك المقترح | أمر التحقق المباشر |
|---|---|---|---|---|
| **M1** | ملفات المراجع الناقصة لمهارة النمذجة | `skills/domain-modeling-engineer/references/` | مالك `domain-architect` | `python3 validation/validate_ecosystem.py` |
| **M1** | إزالة التكرار في مهارة `backend-engineer` | `roles/backend-engineer/skills/service-and-handler-implementation/SKILL.md` | مالك `backend-engineer` | فحص بصري / `git diff` |
| **M1** | دعم النمط الثامن في Go Runtime | `orchestrator-runtime/internal/registry/registry.go` | مالك `orchestrator-runtime` | `(cd orchestrator-runtime && go test ./...)` |
| **M1** | تحديث مصفوفة الملكية | `architecture/SKILL_OWNERSHIP_AND_BOUNDARY_MATRIX.md` | مالك المعمارية | `python3 validation/validate_ecosystem.py` |
| **M1** | ملف بصمات محدث وصالح | `MANIFEST.sha256` | مدير الإصدار | `sha256sum -c MANIFEST.sha256` |
| **M2** | عقود `ux-ui-designer` متطابقة | `roles/ux-ui-designer/contracts/produces.yaml` و`skills/_index.yaml` | مالك `ux-ui-designer` | `pytest -q validation/test_roles_ecosystem.py` |
| **M2** | هويات وأنماط قياسية موحدة | `roles/product-manager/skills/*/SKILL.md`، `skills/*/SKILL.md`، `integration/software-levels/*/SKILL.md` | ملاك الأدوار والحوكمة | `python3 validation/skill_conformance.py generate && python3 validation/skill_conformance.py validate` |
| **M3** | 61 ملف `SKILL.md` مرقّى وفق §15 | `roles/*/skills/*/SKILL.md` | ملاك الأدوار الـ15 | فحص تغطية بنود §15 + `pytest -q validation/test_arabic_localization.py` |
| **M4** | 87 سجل مطابقة بأدلة متحققة وبوابات G1–G6 | `conformance/assessments/*.json` | مراجعو Domain + QA + Security + `RELEASE_APPROVER` | `python3 validation/skill_conformance.py report` |
| **M5** | تقارير تأهيل سلوكي + سجل Go Race | `evaluations/` و`orchestrator-runtime/` | فريق التأهيل والمنصة | `SCE_RUN_RUNTIME_RACE=1 pytest -q validation/test_remediation_completion.py` |

---

## 2. قالب ترقية `SKILL.md` للمهارات الذرية (متوافق مع `SKL-STD-001 v1.2.0` §15)

يُستخدم هذا الهيكل الموحد لترقية المهارات الذرية الـ61 في المرحلة 3 مع الحفاظ على المعرفات والعقود كما هي:

```markdown
---
name: <skill-slug>
description: "<وصف تشغيلي مختصر: تُستخدم عند ...>"
---

# <العنوان العربي للمهارة>

## 1. الهوية والنمط والملكية (Skill Identity & Ownership)
- **Skill ID:** `software-construction.skill.<skill-slug>`
- **الإصدار:** `1.0.0` · **الحالة:** `Draft — NOT ASSESSED`
- **الدور الأب:** `software-construction.role.<role-slug>`
- **النمط الأساسي (Primary Archetype):** `<أحد الأنماط الثمانية في §2.3>`
- **الأنماط الثانوية (Secondary Archetypes):** `<لا يوجد / أو نمط مبرر بمخرج محدد>`
- **المسؤولية الأساسية (Primary Responsibility):** <ما تملكه المهارة وتصدره وحدها>

## 2. متى تستخدم / متى لا تستخدم (When to Use / When Not to Use)
- **تُستخدم عندما:** <الشروط والحالات الموجبة>
- **لا تُستخدم عندما:** <الحالات المستثناة والمهارات/الأدوار المحال إليها>

## 3. النطاق والأهداف غير المقصودة (Scope & Non-Goals)
- **داخل النطاق (In Scope):** <العناصر المغطاة>
- **خارج النطاق (Out of Scope / Non-Goals):** <ما لا تملكه أو لا تنفذه المهارة>

## 4. ملفات السياق وحل التعارضات (Supported Context Profiles & Profile Resolution)
- **السياقات المدعومة:** <الرجوع إلى `../../profiles/` وسجل `ProjectContext@1.0.0`>
- **قواعد الحل (Profile Resolution):** لا تستنتج الدعم من اسم الملف؛ عند الغموض أو التعارض توقف وسجّل `Profile Not Determined` أو `BLOCKED`.

## 5. المدخلات والشروط المسبقة (Inputs)
- **المدخلات الإلزامية:** <العقد@الإصدار + التحقق من المالك والحالة>
- **المدخلات الاختيارية:** <العقد@الإصدار وشروط قبوله>

## 6. سير عمل التنفيذ (Execution Workflow)
1. إثبات خط الأساس والصلاحيات وحل Profile.
2. فحص المدخلات والأدلة المصدرية.
3. تنفيذ العمل التخصصي ضمن النطاق المصرح به.
4. التحقق الداخلي وتسجيل الأدلة والقيود.
5. التسليم إلى المالك اللاحق أو التصعيد عند العائق.

## 7. سياسة تحميل المراجع (Reference Loading Policy)
- يُحمّل `references/<file>.md` عند نقطة القرار المعنية و`templates/<file>` عند توليد المخرج؛ تُقرأ سياسات الدور في `../../policies/` عند الحاجة.

## 8. الأدلة وقواعد التحقق والمخرجات (Evidence, Verification & Output Rules)
- **المخرج المملوك:** `<Artifact@Version>` (وفق `templates/`).
- **قواعد الأدلة:** فصل `Designed` / `Implemented` / `Tested` / `Verified`؛ التوثيق وحده ليس دليلاً؛ عدم اختلاق قيم مفقودة.
- **الإحالة والملكية (Ownership & Referral):** لا تصدر المهارة أحكام `QG-1..QG-7` ولا تعدّل مخرجات الملاك المجاورين.

## 9. الصلاحيات والتغيير والتعافي (Tool, Permission, Change & Recovery Policy)
- **نطاق الكتابة والصلاحيات:** مقيّد بـ `write_scope` في `../../ROLE.yaml`.
- **التغيير والتعافي:** أصغر تغيير قابل للعكس؛ عند غياب التفويض أو تعارض العقود أو فشل التحقق، أوقف التغيير وصنّفه `BLOCKED` وحافظ على آخر حالة سليمة.

## 10. التقييم والإشارات التشغيلية والقيود (Evaluation, Operational Signals, Validation & Limitations)
- **التقييم والمعايرة (Evaluation & Calibration):** حالات الاختبار المرجعية في `../../tests/` (أو `tests/` المحلية).
- **الإشارات التشغيلية (Operational Signals):** تسجيل المعرّفات والإصدارات، نتيجة `Profile Resolution`، حالة التنفيذ، ونتائج الفحوص.
- **التحقق من الحزمة (Validation):** `python3 validation/validate_ecosystem.py` و`python3 validation/skill_conformance.py validate`.
- **القيود (Limitations):** <الحدود المعروفة وما لا تضمنه المهارة>.
```

---

## 3. قائمة أوامر التحقق بعد كل مرحلة

```bash
# 1) التحقق من بصمات الملفات (بعد المرحلة 1)
cd /home/osm/my-skills/software-construction-ecosystem
sha256sum -c MANIFEST.sha256

# 2) البوابة الموحدة (جرد المطابقة + المدقق العام + pytest)
.venv/bin/python validation/test_runner.py

# 3) عرض تقرير قرارات المطابقة الحالي
.venv/bin/python validation/skill_conformance.py report

# 4) تحكيم مهارة بعد استكمال مراجعتها وأدلتها في المرحلة 4
.venv/bin/python validation/skill_conformance.py adjudicate --skill-id '<skill-id>'

# 5) اختبارات Go Runtime
(cd orchestrator-runtime && go test ./... && go vet ./...)
# وفي بيئة التحقق النهائية (المرحلة 5):
(cd orchestrator-runtime && go test -race ./...)
```

---

## 4. قائمة فحص تحكيم الأدلة للمرحلة 4 (لكل مهارة من الـ 87)

- [ ] استيفاء جميع الضوابط المنطبقة (`SCL-001` إلى `SCL-047`) بحالة `COMPLIANT` أو `NOT_APPLICABLE` مبررة ومعتمدة.
- [ ] تسجيل كل دليل في `evidence_register` بمسار نسبي داخل الحزمة + `sha256` مطابق + `verification_status: VERIFIED` + `verified_by` + `verified_at`.
- [ ] إغلاق بوابات `G1`, `G2`, `G3`, `G4`, `G6` بحالة `PASS` (و`G5` إما `PASS` أو `N/A` بمبرر ومراجعة).
- [ ] وجود مراجعتين مستقلتين منفصلتين: `Domain Review` و`QA Review` (`independent: true` وبمعرفَي مراجعين مختلفين)، ومراجعة `Security/Privacy` عند الانطباق.
- [ ] توقيع `RELEASE_APPROVER` على بوابة `G6` قبل أي تغيير في حالة الإصدار أو التفعيل في Runtime.

---

## 5. قرار البدء الموصى به ودفعة المنتج التجريبية

البداية الآمنة هي دفعة مهارات `product-manager` الأربع بدل محاولة ملء 87 مهارة دفعة واحدة:

1. `software-construction.skill.product-vision-and-prd`
2. `software-construction.skill.feature-slicing-and-batching`
3. `software-construction.skill.feedback-and-backlog-evolution`
4. `software-construction.skill.business-acceptance-and-release-signoff`

يسبق التنفيذ قرار صريح بالهوية والسلطة، ويفضل اعتماد دفعة تجريبية أولًا باستخدام مراجعين مستقلين حقيقيين. لا يجوز استخدام أدوار مؤقتة أو رمزية كبديل عن الاعتماد الخارجي.

### قواعد التعبئة الآلية

- حساب بصمات الأدلة آليًا، ولا يترجم الحضور الآلي إلى `VERIFIED`.
- تعبئة القرارات الآلية فقط من قائمة انطباق واعتماد موثّق من المالك البشري.
- بقاء `SCL-008` ضمن `BLOCKED` أو `PARTIALLY_COMPLIANT` إلى أن تعمل حالات Gold Dataset فعليًا.
- عدم استخدام نمط أو مبرر أو توقيع افتراضي لإغلاق بوابة.

## 6. حواجز عدم التنفيذ حتى وجود مدخلات بشرية

- أسماء المراجعين الحقيقيين وأدوارهم وتواريخ تفويضهم.
- نية الانطباق لكل ضابط، وبالأخص الحالات الشرطية و`NOT_APPLICABLE`.
- تأكيد الأدلة التي رآها المراجع شخصيًا وقائمة مساراتها وحالاتها.
- موافقة `GOVERNANCE_OWNER` عند وجود حالة مشروطة.
- موافقة `RELEASE_APPROVER` على G6 قبل أي إصدار أو تفعيل دور.

عند اكتمال هذه المدخلات تنفذ الخطوة التالية آليًا دون تزوير: تحديث سجلات الأدلة والقرارات والمراجعات، تشغيل التحكيم، التحقق والتقرير، وإعادة توليد Manifest. الحصة السلوكية تبقى محجوبة حتى توفر `Adapter` معزول وتشغيل فعلي للحالات الـ126.
