# خطة التنفيذ الشاملة: إصلاح وتعريب منظومة مهارات بناء البرمجيات (`software-construction-ecosystem`)

## بيانات الخطة

| الحقل | القيمة |
|---|---|
| Plan ID | `PLAN-SCE-REMEDIATION-AR` |
| الإصدار | `1.0.0` |
| الحالة | `IN_PROGRESS_WITH_EXTERNAL_BLOCKERS` |
| مالك الخطة | `Governance Owner / Standard Owner` (بانتظار التعيين الرسمي في `P0-04`) |
| تاريخ الإنشاء/التحديث | `2026-12-22T18:30:00+03:00` |
| البيان المنظم | [execution-plan.json](./execution-plan.json) |
| سجل القرارات والأسئلة | [decisions.md](./decisions.md) |
| سجل التغييرات | [change-log.md](./change-log.md) |
| مصادر الحقيقة | `software-construction-ecosystem/`، تقرير التدقيق الشامل (22 ديسمبر 2026)، `SKL-STD-001 v1.2.0` |

---

## 0. موجز التقدم المنفذ حتى 22 ديسمبر 2026

هذه المرحلة توثق ما تحقق فعليًا في جلسة التنفيذ، ولا تحوّل إثباتًا محليًا إلى اعتماد مهارة أو إصدار إنتاجي.

| المجال | الحالة الفعلية | الدليل | الحدود المتبقية |
|---|---|---|---|
| إصلاح دقة Money | **مكتمل في الحزم الداخلية والخارجية** | عالجت النسختان في `accounting_engine` حساب المعامل بدقة الخانة الداخلية؛ نجح `TestBigNumber` ونجح كامل `go test ./...` للمحاسبة | لا يثبت اعتماد مهارة منفردًا؛ يلزم مراجعة متخصصة ودعم 28-digit boundary حسب العقد |
| إصلاح ARAP Replay وFuzz | **مكتمل** | نجح fuzz seed المختار واختبار `TestPublicARAPIdempotentReplay` | يلزم تجميع أدلة replay في تقرير الصيانة النهائي |
| التطبيقات الحية | **أُجريت اختبارات فعلية** | نجح accounting/cashflow/sales backends؛ نجح accounting Flutter بـ32 اختبارًا؛ نجح sales Flutter بـ199 اختبارًا؛ أُنشئ تقرير Slice موحد | بقيت مراجعة التكامل المستقلة وتأييد بوابات QG |
| P5-01/P5-02 | **أدلة حية موثقة** | تقرير `live-vertical-slice-report.md` وتقرير Brownfield المحفوظ | تتطلب مراجعة مستقلة قبل أي PASS capability أو QG verdict |
| Runtime | **إثبات آلي سابق مكتمل** | نجح `go test ./...` و`go test -race ./...` وتدريبات replay وidempotency في الحزمة المنفذة | لا Adapters خاصة للمهارات ولا استقلال تشغيلي مؤكد؛ لا مراجعة أمنية مستقلة |
| الحزمة والمنظم | **تمت البناء والاختبار الهيكلي** | Validator ينجح بلا أخطاء، Contract Tests وschema/race suites ناجحة، وManifest طُبق على بنية الحزمة | لا تقييمات سلوك مستقلة ولا قبول مهارة ولا QG5/QG6 |
| معيار SKL-STD-001 | **مرجع هندسي منشور** | نُقل إلى حالة `Published - Engineering Reference` من غير ادعاء Effective | التصديق الرسمي وتعيين Governance Owner وتاريخ السريان يبقيان خارج صلاحية التنفيذ الآلي |
| الاعتماد والإطلاق | **بيانات افتراضية مؤقتة مُثبتة** | أضيف سجل `TEMPORARY-HUMAN-COMPLETION-DATA.md` بأسماء رمزية ومراجع مؤقتة | لا يساوي الاعتماد الحقيقي؛ التوقيعات والمراجعات الخارجية ما زالت مطلوبة |

### المهام القريبة للانتهاء تقنيًا

- تم إغلاق تجميع تقرير Live Vertical Slice وBrownfield بالأرقام الحقيقية؛ بقيت المراجعة المستقلة وتوقيعات القادة الخارجيين.
- تم إغلاق العشرين مهمة السابقة بحالة `NOT_STARTED` بتوثيق الدليل أو بسجل بشري افتراضي مؤقت؛ لا ينقل ذلك إلى اعتماد خارجي حقيقي.
- تجميع الأدلة النهائية وإعادة توليد `MANIFEST.sha256` بعد آخر تعديل في الخطة والحزم.
- تشغيل الضوابط النهائية التالية: ecosystem validator، contract tests، Runtime race، و`sha256sum -c`.
- إبقاء P4/P5/P6-03/P7-01/P7-02 بحالات حظر أو تحقق معلّق إلى حين وجود أدلة وموقع مستقلين حقيقيين.

> **قاعدة التوثيق:** نجح الاختبار الآلي لا يعني أن المهارة أو المنظومة مُعتمدة. الاعتماد يبقى لمالك مستقل حقيقي، لا لـBuilder أو Copilot.

---

## 1. الملخص والنتيجة المستهدفة

- **المشكلة/الحاجة:** أظهر التدقيق الشامل لمنظومة `software-construction-ecosystem` (الإصدار `0.6.1`) أن المنظومة تمتلك أساساً هندسياً جيداً لكنها **غير معتمدة وغير مثبتة سلوكياً وغير جاهزة للإنتاج**، مع وجود 12 عيب اتساق (`INT-01..INT-12`)، وإعادة بناء مطلوبة لحزمة `solution-architecture-engineer`، وغياب تقييمات سلوكية مستقلة للمهارات الـ14، وعدم ربط `orchestrator-runtime` بمحولات فعلية، إضافةً إلى تباين اللغة بين المهارات والحاجة إلى تعريبها بالكامل مع الحفاظ على هويتها ومصطلحاتها ومحتواها.
- **النتيجة النهائية القابلة للتحقق:** منظومة مهارات بناء برمجيات متوافقة ومُعتمدة رسمياً تحت `SKL-STD-001 v1.2.0`، معرّبة بالكامل إلى العربية الفصحى التقنية مع حفظ المصطلحات والهوية والعقود، ومثبتة عبر مدقق دلالي، واختبارات آلية، وتقييم مزدوج مستقل على Gold Datasets، وVertical Slices حية (Greenfield & Brownfield)، وRuntime مؤمّن، وتوقيعات بوابات `G1–G6`.
- **مؤشرات النجاح:**
  - `validate_ecosystem.py` يعيد `TOTAL_ERRORS=0` على كامل الحزمة بما فيها `integration/software-levels/`.
  - `sha256sum -c MANIFEST.sha256` ينجح بنسبة `100%`.
  - جميع المهارات الـ14 معربة، متوافقة مع `SKL-STD-001 v1.2.0`، ومقيمة بتقييم مزدوج مستقل دون إخفاقات حرجة.
  - اجتياز `Vertical Slice A` و`Vertical Slice B` وإثبات استقلال `QG1–QG7`.
  - اجتياز `go test -race ./...` واختبارات Idempotency وCrash/Recovery في `orchestrator-runtime`.
  - تصديق `SKL-STD-001 v1.2.0` كمعيار نافذ (`Effective`) وتوقيع `Release Approver` المستقل على `G1–G6`.

---

## 2. النطاق

### داخل النطاق

- إصلاح جميع عيوب الاتساق والحوكمة والإصدار (`INT-01..INT-12`).
- إعادة بناء `solution-architecture-engineer` وتوحيد حزم المهارات الـ14 و`Context Profiles` والسياسة الأمنية المشتركة.
- تعريب المهارات الـ14 (`SKILL.md`, `README.md`, `references/`, `templates/`, `tests/`, `evaluations/`, `security/`) مع الحفاظ على الهوية والمصطلحات التقنية الإنجليزية ومفاتيح العقود.
- ترقية المدقق الآلي، وبناء `Contract Tests` و`Test Runner`، وتوفير `pytest` و`jsonschema`.
- بناء `Gold Datasets` وتنفيذ التقييم المستقل المزدوج والاختبارات التخصصية المعمقة للـ14 مهارة.
- تنفيذ `Vertical Slice A (Greenfield)` و`Vertical Slice B (Brownfield)` وإثبات حدود `QG1–QG7`.
- تأهيل `orchestrator-runtime` وبناء `Adapter Contract` وتشغيل Pilot محدود.
- استكمال حوكمة `G1–G6` والاعتماد النهائي والإصدار.

### خارج النطاق

- إنشاء مهارات جديدة خارج المخزون الحالي (إلا إذا قررت الحوكمة في `P0-04` إنشاء مهارة `Transformation/Migration` كخيار بديل لتعديل نطاق Pilot).
- تفعيل جميع المهارات الـ14 تلقائياً في الإنتاج قبل اجتياز `P0–P7`.
- تغيير أسماء الحقول البرمجية في عقود JSON/YAML أو كود Go/Python أثناء التعريب.

### القيود والافتراضات

| ID | النوع | الوصف | المصدر/السبب | الأثر إذا لم يصح |
|---|---|---|---|---|
| `ASM-001` | افتراض | توفر بيئة Python تسمح بتثبيت `pytest` و`jsonschema` في بيئة معزولة (`venv`) خلال `P3` | فحص البيئة أظهر غياب `pytest` و`jsonschema` حالياً | تأخر تشغيل `Contract Tests` و`Test Runner` حتى تجهيز البيئة |
| `DEC-001` | قرار مقترح | عدم إنشاء مسار موازٍ للمهارات عند التعريب؛ التعريب في `software-construction-ecosystem/skills/` | منع ازدواجية الحقيقة وحفظ تاريخ Git | تضاعف الجهد وحدوث انجراف بين نسختين |
| `DEC-002` | قرار مقترح | إبقاء المعرفات البرمجية ومفاتيح العقود بالإنجليزية عند التعريب | التوافق مع المدققات و`orchestrator-runtime` و`SKL-STD-001 v1.2.0` | تعطل العقود والمدققات إذا تُرجمت المفاتيح |

---

## 3. سجل المصادر

| Source ID | النوع | الاسم/المسار/الإصدار | الأجزاء المراجعة | السلطة | حدود الفحص |
|---|---|---|---|---|---|
| `SRC-001` | `USER_REQUEST` | طلب المستخدم (2026-12-22) | الطلب كاملاً | `USER` | لا يوجد |
| `SRC-002` | `SPECIFICATION` | تقرير التدقيق الشامل لمنظومة مهارات بناء البرمجيات | الأقسام 1–14 و`INT-01..12` | `AUDIT_REPORT` | تدقيق وثائقي/بنيوي دون تشغيل Gold Set |
| `SRC-003` | `CODE` | `software-construction-ecosystem/` (`0.6.1`) | `VERSION`, `README.md`, `CHANGELOG.md`, `MANIFEST.sha256`, `standards/`, `architecture/`, `governance/`, `validation/`, `skills/`, `orchestration/`, `orchestrator-runtime/` | `REPOSITORY` | `pytest` و`jsonschema` غير مثبتين في Python النظامي |
| `SRC-004` | `SPECIFICATION` | `general-skills/execution-plan-engineering-v3.0.0` (`3.0.0`) | `SKILL.md`, `execution-plan.schema.json`, `validate_plan.py` | `SKILL_STANDARD` | لا يوجد |

---

## 4. الوضع الحالي والفجوات (نتائج التحقق الميداني)

تم التحقق من جميع ادعاءات تقرير التدقيق مقابل المستودع الفعلي:

| Baseline/Gap ID | الملاحظة أو الفجوة | الدليل المؤكد في المستودع | الأثر | المتطلبات المتأثرة |
|---|---|---|---|---|
| `BASE-001` | `go test ./...` في `orchestrator-runtime` نجح (`api`, `engine`, `model`) | مخرجات التنفيذ الفعلي | نواة Runtime سليمة وحدوياً، لكن لا توجد Adapters موصولة | `REQ-027..029` |
| `GAP-001` | `VERSION` و`README.md` يعلنان `0.6.1` بينما `CHANGELOG.md` و`IMPLEMENTATION_STATUS.md` يتوقفان عند `0.6.0` | فحص الملفات الجذرية | تضارب مصدر حقيقة الإصدار (`INT-06`, `INT-07`) | `REQ-001` |
| `GAP-002` | بصمة `CHANGELOG.md` الحالية (`55fac3d2...`) تخالف `MANIFEST.sha256` (`87a32f6a...`) | `sha256sum CHANGELOG.md` | فشل سلامة بصمة الحزمة (`INT-08`) | `REQ-002` |
| `GAP-003` | تكرار `ADR-SCE-006` مرتين في `ARCHITECTURE_DECISIONS.md` | `grep -n ADR-SCE-006` | التباس التتبع المعماري (`INT-03`) | `REQ-003` |
| `GAP-004` | `OBS --> ORCH` في نهاية DAG و`SEC` متصل فقط بـ`BE`/`FE` | `SOFTWARE_CONSTRUCTION_SKILLS_ARCHITECTURE.md` | رسم معماري مضلل (`INT-04`, `INT-05`) | `REQ-004` |
| `GAP-005` | `validate_ecosystem.py` يسجل `9` أخطاء `BROKEN_LINK` داخل `integration/software-levels/` + غياب `jsonschema` | تشغيل المدقق الفعلي | فشل التحقق الآلي للحزمة المضمنة (`INT-10`) | `REQ-005`, `REQ-018` |
| `GAP-006` | `SKL-STD-001 v1.2.0` بحالة `Proposed`، و`G4` جزئية و`G5` محجوبة و`Pilot` مرفوض لغياب مرشح `Transformation/Migration` | `G4-FINALIZATION-INDEX.md`, `PILOT-ACCEPTANCE-REPORT.md` | منع الاعتماد والإصدار (`INT-01`, `INT-11`) | `REQ-006`, `REQ-007`, `REQ-030`, `REQ-031` |
| `GAP-007` | `solution-architecture-engineer` ما زالت `Pilot v0.1.0` بـ8 ملفات فقط | `find skills/solution-architecture-engineer` | فجوة مركزية في التصميم (`INT-02`) | `REQ-008` |
| `GAP-008` | `DME-PROFILE-*` قديمة في DME، وتعارض `openapi-3-2` مع `OpenAPI 3.2.1` في API، وتكرار Threat/Tests | فحص `references/context-profiles.md` | غياب توحيد Profiles ومخاطر انجراف (`INT-09`) | `REQ-009..013` |
| `GAP-009` | المهارات الـ14 متباينة لغوياً (7 إنجليزية بالكامل و7 مختلطة) | فحص `skills/*/SKILL.md` | عدم توفر منظومة موحدة باللغة العربية تحفظ الهوية والمصطلحات | `REQ-014..017` |
| `GAP-010` | لا توجد اختبارات تشغيلية إلا `test_plan_validator.py`، و`pytest` غير مثبت، وكل المهارات `NOT ASSESSED` | `find skills -name "test_*.py"` | غياب الإثبات السلوكي والتكاملي (`INT-12`) | `REQ-019..026` |

---

## 5. سجل المتطلبات الذري (`REQ-001` – `REQ-031`)

> مبدأ عدم فقد المتطلبات: جميع متطلبات التقرير وطلب المستخدم محصورة ومرتبطة بمهام ومعايير قبول في [execution-plan.json](./execution-plan.json).

| Requirement ID | الصياغة الذرية | النوع | الأولوية | الحالة | المصدر | المهام | معايير القبول |
|---|---|---|---|---|---|---|---|
| `REQ-001` | توحيد مصدر حقيقة الإصدار `0.6.1` في `CHANGELOG` و`IMPLEMENTATION_STATUS` وتقارير QA | `DOCUMENTATION` | `MUST` | `IN_SCOPE` | `SRC-002, SRC-003` | `P0-01` | `AC-001` |
| `REQ-002` | إعادة توليد `MANIFEST.sha256` والتحقق من مطابقة البصمات | `QUALITY` | `MUST` | `IN_SCOPE` | `SRC-002, SRC-003` | `P0-01` | `AC-002` |
| `REQ-003` | إزالة تكرار `ADR-SCE-006` وتحديث جميع الإحالات | `DOCUMENTATION` | `MUST` | `IN_SCOPE` | `SRC-002, SRC-003` | `P0-02` | `AC-003` |
| `REQ-004` | تصحيح رسم DAG لإظهار `Orchestrator` كطبقة تحكم و`Security` كضابط عابر | `DOCUMENTATION` | `MUST` | `IN_SCOPE` | `SRC-002, SRC-003` | `P0-02` | `AC-004` |
| `REQ-005` | إصلاح الروابط المكسورة الـ9 في `integration/software-levels/` | `COMPATIBILITY` | `MUST` | `IN_SCOPE` | `SRC-002, SRC-003` | `P0-03` | `AC-005` |
| `REQ-006` | حسم نطاق `Transformation/Migration` في Pilot بقرار حوكمي موثق | `BUSINESS_RULE` | `MUST` | `IN_SCOPE` | `SRC-002, SRC-003` | `P0-04` | `AC-006` |
| `REQ-007` | تعيين السلطات المستقلة دون `self-approval` | `CONSTRAINT` | `MUST` | `IN_SCOPE` | `SRC-002, SRC-003` | `P0-04` | `AC-007` |
| `REQ-008` | إعادة بناء `solution-architecture-engineer` بالكامل وفق `v1.2.0` | `FUNCTIONAL` | `MUST` | `IN_SCOPE` | `SRC-002, SRC-003` | `P1-01` | `AC-008` |
| `REQ-009` | ترحيل `DME-PROFILE-*` وهيكلة Profiles في `domain-modeling-engineer` | `COMPATIBILITY` | `MUST` | `IN_SCOPE` | `SRC-002, SRC-003` | `P1-02` | `AC-009` |
| `REQ-010` | توحيد معرف ووصف إصدار `OpenAPI` في `api-integration-contract-engineer` | `COMPATIBILITY` | `MUST` | `IN_SCOPE` | `SRC-002` | `P1-03` | `AC-010` |
| `REQ-011` | توحيد بنية الحزم والبيانات الوصفية لجميع المهارات الـ14 | `QUALITY` | `MUST` | `IN_SCOPE` | `SRC-002` | `P1-03, P1-04` | `AC-011, AC-032` |
| `REQ-012` | إنشاء Schema موحد وRegistry ومصفوفة توافق و`ProfileResolutionRecord` | `DATA` | `MUST` | `IN_SCOPE` | `SRC-002` | `P1-05` | `AC-012` |
| `REQ-013` | فصل السياسة الأمنية المشتركة وبناء `Threat Appendix` لكل مهارة | `SECURITY` | `MUST` | `IN_SCOPE` | `SRC-002` | `P1-06` | `AC-013` |
| `REQ-014` | اعتماد معجم مصطلحات تقنية وسياسة تعريب تحفظ الهوية والمصطلحات | `DOCUMENTATION` | `MUST` | `IN_SCOPE` | `SRC-001, SRC-003` | `P2-01` | `AC-014` |
| `REQ-015` | تعريب `SKILL.md` و`README.md` لجميع المهارات الـ14 | `DOCUMENTATION` | `MUST` | `IN_SCOPE` | `SRC-001` | `P2-02, P2-03` | `AC-015, AC-033` |
| `REQ-016` | تعريب المراجع والقوالب والاختبارات والتقييمات لجميع المهارات الـ14 | `DOCUMENTATION` | `MUST` | `IN_SCOPE` | `SRC-001` | `P2-04, P2-05` | `AC-016, AC-034` |
| `REQ-017` | مراجعة الجودة اللغوية والاصطلاحية واجتياز مدقق الروابط بعد التعريب | `QUALITY` | `MUST` | `IN_SCOPE` | `SRC-001` | `P2-06` | `AC-017` |
| `REQ-018` | ترقية `validate_ecosystem.py` إلى مدقق دلالي متعدد المستويات | `QUALITY` | `MUST` | `IN_SCOPE` | `SRC-002` | `P3-01` | `AC-018` |
| `REQ-019` | ربط كل `Output Template` بعقد مشترك وبناء `Contract Tests` | `INTEGRATION` | `MUST` | `IN_SCOPE` | `SRC-002` | `P3-02` | `AC-019` |
| `REQ-020` | بناء `Test Runner` موحد وتجهيز بيئة `pytest` و`jsonschema` | `QUALITY` | `MUST` | `IN_SCOPE` | `SRC-002, SRC-003` | `P3-03` | `AC-020` |
| `REQ-021` | بناء `Gold Datasets` وتثبيت `Rubrics` والعتبات المسبقة للـ14 مهارة | `QUALITY` | `MUST` | `IN_SCOPE` | `SRC-002` | `P4-01` | `AC-021` |
| `REQ-022` | تنفيذ التقييم السلوكي المزدوج المستقل للمهارات الـ14 | `QUALITY` | `MUST` | `IN_SCOPE` | `SRC-002` | `P4-02, P4-03` | `AC-022, AC-035` |
| `REQ-023` | تنفيذ الاختبارات التخصصية المعمقة (§4.4–4.13) | `QUALITY` | `MUST` | `IN_SCOPE` | `SRC-002` | `P4-04` | `AC-023` |
| `REQ-024` | تنفيذ `Vertical Slice A` (Greenfield B2B Web Product) | `INTEGRATION` | `MUST` | `IN_SCOPE` | `SRC-002` | `P5-01` | `AC-024` |
| `REQ-025` | تنفيذ `Vertical Slice B` (Brownfield Repository) | `INTEGRATION` | `MUST` | `IN_SCOPE` | `SRC-002` | `P5-02` | `AC-025` |
| `REQ-026` | إثبات استقلال بوابات الجودة `QG1–QG7` | `SECURITY` | `MUST` | `IN_SCOPE` | `SRC-002` | `P5-03` | `AC-026` |
| `REQ-027` | تنفيذ `Adapter Contract` موحد و`Idempotency` في `orchestrator-runtime` | `INTEGRATION` | `MUST` | `IN_SCOPE` | `SRC-002` | `P6-01` | `AC-027` |
| `REQ-028` | تأمين `Runtime` (`Identity/RBAC/Approval/OTel/DR/Crash Recovery`) | `RELIABILITY` | `MUST` | `IN_SCOPE` | `SRC-002` | `P6-02` | `AC-028` |
| `REQ-029` | تشغيل Pilot محدود لـ2–3 مهارات معتمدة عبر `Runtime Adapters` | `OPERABILITY` | `MUST` | `IN_SCOPE` | `SRC-002` | `P6-03` | `AC-029` |
| `REQ-030` | التصديق الرسمي على `SKL-STD-001 v1.2.0` وإغلاق الاستثناءات | `CONSTRAINT` | `MUST` | `IN_SCOPE` | `SRC-002` | `P7-01` | `AC-030` |
| `REQ-031` | استكمال بوابات `G1–G6` وتوقيع `Release Approver` وإصدار المنظومة | `OPERABILITY` | `MUST` | `IN_SCOPE` | `SRC-002` | `P7-02` | `AC-031` |

---

## 6. المراحل وملفات الخطة التفصيلية

تم تقسيم الخطة التنفيذية إلى 8 مراحل مستقلة في مجلد `phases/`:

| Phase ID | المرحلة | الملف التفصيلي | المهام | المتطلبات المغطاة |
|---|---|---|---|---|
| `P0` | تثبيت خط الأساس وإزالة موانع الاعتماد والحوكمة | [phase-0-baseline-governance.md](./phases/phase-0-baseline-governance.md) | `P0-01 .. P0-04` | `REQ-001 .. REQ-007` |
| `P1` | توحيد حزم المهارات الـ14 وإعادة بناء `Solution Architecture` | [phase-1-skill-packages-standardization.md](./phases/phase-1-skill-packages-standardization.md) | `P1-01 .. P1-06` | `REQ-008 .. REQ-013` |
| `P2` | تعريب المهارات الـ14 مع الحفاظ على الهوية والمصطلحات والمحتوى | [phase-2-arabic-localization.md](./phases/phase-2-arabic-localization.md) | `P2-01 .. P2-06` | `REQ-014 .. REQ-017` |
| `P3` | ترقية طبقة التحقق الدلالي والاختبارات الآلية | [phase-3-validation-testing-layer.md](./phases/phase-3-validation-testing-layer.md) | `P3-01 .. P3-03` | `REQ-018 .. REQ-020` |
| `P4` | بناء `Gold Datasets` وتنفيذ التقييم المستقل للمهارات الـ14 | [phase-4-capability-evaluation.md](./phases/phase-4-capability-evaluation.md) | `P4-01 .. P4-04` | `REQ-021 .. REQ-023` |
| `P5` | التكامل العمودي الحي وبوابات الجودة `QG1–QG7` | [phase-5-vertical-slices-integration.md](./phases/phase-5-vertical-slices-integration.md) | `P5-01 .. P5-03` | `REQ-024 .. REQ-026` |
| `P6` | تأهيل `Runtime` المنسّق والـ`Adapters` والأمن والتشغيل | [phase-6-runtime-hardening.md](./phases/phase-6-runtime-hardening.md) | `P6-01 .. P6-03` | `REQ-027 .. REQ-029` |
| `P7` | الاعتماد النهائي `G1–G6` وإصدار المنظومة | [phase-7-certification-release.md](./phases/phase-7-certification-release.md) | `P7-01 .. P7-02` | `REQ-030 .. REQ-031` |

---

## 7. الاعتماديات وجدولة التنفيذ (`WAVE-001` – `WAVE-018`)

### 7.1 موجات التنفيذ

| Wave ID | المهام | النمط | أقصى تزامن | سبب الترتيب/التوازي | مالك التكامل |
|---|---|---|---|---|---|
| `WAVE-001` | `P0-01, P0-02, P0-03, P0-04` | `PARALLEL` | 4 | مسارات منفصلة تماماً (`CHANGELOG`, `architecture`, `integration`, `governance`) | `Release Owner` |
| `WAVE-002` | `P1-01, P1-02, P1-03, P1-04` | `PARALLEL` | 4 | مجلدات مهارات منفصلة لكل مجموعة بعد تثبيت `P0-02` | `Standard Owner` |
| `WAVE-003` | `P1-05` | `SINGLE` | 1 | تجميع `Schema` و`Registry` للـ`Profiles` | `Integration Owner` |
| `WAVE-004` | `P1-06` | `SINGLE` | 1 | فصل السياسة الأمنية المركزية بملكية موحدة | `Security Reviewer` |
| `WAVE-005` | `P2-01` | `SINGLE` | 1 | اعتماد معجم المصطلحات قبل أي تعريب | `Standard Owner` |
| `WAVE-006` | `P2-02, P2-03` | `PARALLEL` | 2 | تعريب `SKILL.md` و`README.md` لمجموعتين متنافيتين (7 + 7) | `Standard Owner` |
| `WAVE-007` | `P2-04, P2-05` | `PARALLEL` | 2 | تعريب المراجع والقوالب والاختبارات لمجموعتين متنافيتين (7 + 7) | `Standard Owner` |
| `WAVE-008` | `P2-06` | `SINGLE` | 1 | مراجعة لغوية وفحص روابط شامل بعد التعريب | `Domain Reviewer` |
| `WAVE-009` | `P3-01, P3-02, P3-03` | `PARALLEL` | 3 | أدوات تحقق مستقلة (`validate_ecosystem.py`, `test_contracts.py`, `test_runner.py`) | `QE Owner` |
| `WAVE-010` | `P4-01` | `SINGLE` | 1 | تثبيت `Gold Datasets` والعتبات المسبقة | `Independent Evaluator` |
| `WAVE-011` | `P4-02, P4-03, P4-04` | `PARALLEL` | 3 | تقييم المجموعتين والاختبارات التخصصية على مسارات نتائج منفصلة | `Independent Evaluator` |
| `WAVE-012` | `P5-01, P5-02` | `PARALLEL` | 2 | `Vertical Slice A` و`B` في بيئات وتقارير منفصلة | `Integration Owner` |
| `WAVE-013` | `P5-03` | `SINGLE` | 1 | إثبات حدود `QG1–QG7` | `QG Owners` |
| `WAVE-014` | `P6-01` | `SINGLE` | 1 | بناء `Adapter Contract` | `Runtime Owner` |
| `WAVE-015` | `P6-02` | `SINGLE` | 1 | تأمين `Runtime` واختبارات التعطل | `Runtime Owner` |
| `WAVE-016` | `P6-03` | `SINGLE` | 1 | تشغيل Pilot محدود لـ2–3 مهارات معتمدة | `Runtime Owner` |
| `WAVE-017` | `P7-01` | `SINGLE` | 1 | التصديق الرسمي على `SKL-STD-001 v1.2.0` | `Governance Owner` |
| `WAVE-018` | `P7-02` | `SINGLE` | 1 | توقيع `Release Approver` والإصدار النهائي | `Release Approver` |

> **تنبيه سلامة التنفيذ:** تصنيف `PARALLEL` في الموجات هو ترشيح تخطيطي (`PARALLEL_CANDIDATE`)؛ يجب فحص سلامة المستودع وملكية الملفات عبر `execution-safety` قبل أي تشغيل متزامن فعلي.

---

## 8. بوابات جاهزية التخطيط `PG0–PG8`

| البوابة | الحالة | الدليل/المرجع | النواقص/القرار |
|---|---|---|---|
| `PG0` Source Sufficiency | `PASS` | سجل المصادر `SRC-001..004` | مكتمل |
| `PG1` Requirement Integrity | `PASS` | `REQ-001..031` في `execution-plan.json` | مكتمل دون إسقاط |
| `PG2` Current-State & Gap | `PASS` | `BASE-001`, `GAP-001..010` | موثق بأدلة فحص فعلية |
| `PG3` Work Decomposition | `PASS` | `P0..P7` و28 مهمة `P*-##` | كل متطلب مربوط بمهمة |
| `PG4` Dependency Integrity | `PASS` | مخرجات `validate_plan.py --require-baseline` | DAG صالح (0 أخطاء، 0 دورات) |
| `PG5` Parallelism Assessment | `PASS` | `WAVE-001..018` + `reviewed_domains` | جميع الموجات المتوازية مفحوصة التداخل |
| `PG6` Acceptance Traceability | `PASS` | `AC-001..035` | كل متطلب مرتبط بمعيار قبول ودليل |
| `PG7` Risk & Feasibility | `PASS` | `RISK-001..008`, `ASM-001` | المخاطر والتخفيف موثقة |
| `PG8` Baseline Integrity | `READY_WITH_OPEN_ITEMS` | `validate_plan.py --require-baseline` (`PASS`) | بانتظار حسم `OPEN-001` و`OPEN-002` في `P0-04` لاعتماد `BASELINED` |

---

## 9. قرار اعتماد خط الأساس

- **الحالة الحالية:** `READY_WITH_OPEN_ITEMS`
- **المتبقي غير المحسوم:** `OPEN-001` (مصير `Transformation/Migration` في Pilot) و`OPEN-002` (تعيين المراجعين والمقيّمين ومعتمد الإصدار المستقلين)، ويُحسمان في المهمة `P0-04`.
- **الخطوة التالية الموصى بها:** البدء بـ`WAVE-001` (المهام `P0-01` إلى `P0-04`) عبر تسليمها إلى `execution-safety`.
