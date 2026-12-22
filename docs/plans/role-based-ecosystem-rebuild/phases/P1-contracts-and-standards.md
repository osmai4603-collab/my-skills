# المرحلة 1 (`P1`): تأسيس العقود والمعايير وقوالب الأدوار

- **Plan ID:** `PLAN-SCE-ROLE-REBUILD` · **Phase:** `P1` · **Wave:** `WAVE-001`, `WAVE-002`
- **الهدف:** بناء الأساس المعياري والتعاقدي لهيكلة الأدوار (`role-manifest.schema.json`, `ProductBrief@1.0.0`, `ROLE-PACKAGE-STANDARD-v1.0.0.md`, `templates/roles/`) دون المساس بالمنظومة القائمة.
- **المتطلبات المغطاة:** `REQ-001`, `REQ-002`, `REQ-003`, `REQ-004`.
- **شروط الدخول:** اعتماد تحليل [`ROLE_BASED_ECOSYSTEM_ARCHITECTURE_ANALYSIS.md`](../../../../software-construction-ecosystem/docs/analysis/ROLE_BASED_ECOSYSTEM_ARCHITECTURE_ANALYSIS.md).
- **شروط الخروج:** صلاحية جميع مخططات JSON Schema الجديدة ضد Draft 2020-12، وجاهزية قوالب توليد الأدوار.

---

## بطاقات المهام

### `P1-01` — تصميم واعتماد مخطط `role-manifest.schema.json`

- **المشكلة/الفجوة:** لا يوجد مخطط آلي يضبط خصائص الدور (`SFIA`, `Team Topologies`, `Permissions`, `write_scope`, `interaction_modes`).
- **الهدف/النتيجة:** إنشاء [`contracts/json-schema/role-manifest.schema.json`](../../../../software-construction-ecosystem/contracts/json-schema/role-manifest.schema.json) ومثال إيجابي وسلبي لاختباره.
- **المتطلبات:** `REQ-001`
- **النطاق المشمول:** تعريف الحقول الإلزامية في `ROLE.yaml` (بما فيها `can_issue_verdict: false`).
- **النطاق المستبعد:** تعديل المخططات الـ 14 القائمة.
- **خطوات التنفيذ:**
  1. تحويل نموذج `ROLE.yaml` من التحليل المرجعي إلى مخطط JSON Schema Draft 2020-12.
  2. إضافة مثال إيجابي (`role-manifest.example.json`) ومثال سلبي يختبر رفض `can_issue_verdict: true`.
  3. تشغيل التحقق الآلي لـ `Draft202012Validator`.
- **الاعتماديات:** لا توجد (`WAVE-001` متوازية).
- **معيار القبول (`AC-001`):** يجتاز `role-manifest.schema.json` التحقق البنيوي لـ Draft 2020-12 وينجح المثال الإيجابي ويفشل السلبي.
- **المالك:** `solution-architect` · **تصنيف التوازي:** `PARALLEL_CANDIDATE`

### `P1-02` — إصدار ملحق معيار حزم الأدوار (`ROLE-PACKAGE-STANDARD-v1.0.0.md`)

- **المشكلة/الفجوة:** معيار `SKL-STD-001 v1.2.0` يعرّف المهارة الفردية ولا يعرّف غلاف الدور المجمع (`Role Package`).
- **الهدف/النتيجة:** توثيق قواعد بنية `roles/<role-slug>/` وعلاقة الدور بالمهارات الفرعية والأساليب في `standards/ROLE-PACKAGE-STANDARD-v1.0.0.md`.
- **المتطلبات:** `REQ-002`
- **النطاق المشمول:** مواصفة هيكل المجلد، قواعد `skills/_index.yaml`، وفصل الدور عن المهارة.
- **النطاق المستبعد:** تعديل نص `SKL-STD-001-v1.2.0.md` نفسه.
- **خطوات التنفيذ:**
  1. صياغة البنية القياسية (`ROLE.yaml`, `skills/`, `methods/`, `contracts/`, `policies/`, `profiles/`, `tests/`).
  2. تحديد الحد الأدنى الإلزامي للمهارات الفرعية والأساليب الثلاثة (`Greenfield`, `Brownfield`, `Feature Evolution`).
- **الاعتماديات:** لا توجد (`WAVE-001` متوازية).
- **معيار القبول (`AC-002`):** يوثق المعيار كافة مكونات `Role Package Blueprint` بوضوح وتطابق مع `SKL-STD-001 v1.2.0`.
- **المالك:** `solution-architect` · **تصنيف التوازي:** `PARALLEL_CANDIDATE`

### `P1-03` — إنشاء عقد `ProductBrief@1.0.0`

- **المشكلة/الفجوة:** يبدأ التدفق الحالي بالمتطلبات مباشرة دون عقد رسمي لمدير المنتج (`product-manager`).
- **الهدف/النتيجة:** إضافة `contracts/json-schema/product-brief.schema.json` ومثال له وتحديث `contracts/CONTRACTS_OVERVIEW.md`.
- **المتطلبات:** `REQ-003`
- **النطاق المشمول:** مخطط `ProductBrief` (الرؤية، فرضيات القيمة، تجزئة الدفعات الصغيرة `Small Batches`) وربطه بعقد `Requirement@2.0.0`.
- **النطاق المستبعد:** تعديل `Requirement@1.0.0` أو `Requirement@2.0.0`.
- **الاعتماديات:** لا توجد (`WAVE-001` متوازية).
- **معيار القبول (`AC-003`):** يجتاز `product-brief.schema.json` التحقق من Draft 2020-12 ويرتبط بحقول المخرجات نحو `requirements-analyst`.
- **المالك:** `api-contract-architect` · **تصنيف التوازي:** `PARALLEL_CONDITIONAL` (تحديث `CONTRACTS_OVERVIEW.md` حصري لهذه المهمة).

### `P1-04` — بناء حزمة القوالب المعيارية للأدوار (`templates/roles/`)

- **المشكلة/الفجوة:** إنشاء 16 دورًا يدويًا دون قوالب موحدة يسبب تباينًا في الهيكل والخصائص.
- **الهدف/النتيجة:** توفير قوالب `ROLE.template.yaml`, `skills-index.template.yaml`, وقوالب `methods/` (`sop-greenfield.md`, `sop-brownfield.md`, `sop-feature-evolution.md`, `sop-blocker-escalation.md`) و`contracts/` (`consumes.yaml`, `produces.yaml`, `handoffs.md`).
- **المتطلبات:** `REQ-004`
- **الاعتماديات:** `P1-01` (`CONTRACT`), `P1-02` (`TECHNICAL`).
- **معيار القبول (`AC-004`):** تطابق القوالب جميع الحقول الإلزامية في `role-manifest.schema.json` ومعيار `ROLE-PACKAGE-STANDARD`.
- **المالك:** `delivery-orchestrator` · **تصنيف التوازي:** `SEQUENTIAL_REQUIRED` (`WAVE-002`).
