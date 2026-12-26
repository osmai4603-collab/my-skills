# P3 — العقود المنظمة والتوافق

**الهدف:** تحويل قرارات المشروع والحل والمهارات إلى عقود مهيكلة قابلة للتحقق والتطور بأمان.

**المتطلبات:** REQ-006, REQ-007, REQ-022, REQ-002, REQ-003, REQ-004, REQ-005, REQ-008, REQ-009, REQ-010, REQ-019, REQ-021, REQ-023

## شروط الدخول
- اكتمال P2-05 واعتماد نماذج القرارات المعمارية والتقنية والتوافق

## المهام
### P3-01 — مراجعة عقد اكتشاف المشروع وتحديد فجوات المخرجات
- المشكلة: العقد موجود لكن مخرجات L1 السابقة لم تسلم كملفات JSON مطابقة.
- الهدف: تحديد الحد الأدنى لإكمال ProjectDiscoveryRecord دون تغيير متسرع للعقد.
- المالك: `api-contract-architect`؛ الحجم: `M` (0.5–1.5 days (relative pre-baseline range; excludes external wait))؛ المخاطر: RISK-003
- المسارات المملوكة: `working-copy/contracts/project-discovery-record-conformance.md`
- المدخلات: مخرجات P1-04
- المتطلبات المسبقة: اكتمال واعتماد مخرجات P1-04
- المستبعدات: تعديل أرشيف v2.4.0 الأصلي أو كسر التوافق الخلفي دون تحليل أثر SemVer
- شرط الإتمام: تسليم ProjectDiscoveryRecord conformance checklist, L1 structured output requirements ومراجعتها واستيفاء جميع معايير القبول المرتبطة بهذه المهمة.
- المخرجات:
  - ProjectDiscoveryRecord conformance checklist
  - L1 structured output requirements
- معايير القبول:
  - `AC-037` (REQ-006): قائمة التحقق لعقد ProjectDiscoveryRecord تحدد الحقول الإلزامية لتمثيل المجهولات والقيود غير المحسومة دون تحويلها لافتراضات. طريقة التحقق: مراجعة schema project-discovery-record.schema.json مقابل REQ-006. الدليل: قائمة الفحص الدلالي في project-discovery-record-conformance.md.
  - `AC-038` (REQ-007): تحدد وثيقة المطابقة متطلبات تسليم مخرجات L1 كملف JSON صالح للتحقق مقابل ProjectDiscoveryRecord@1.0.0 بدلاً من الجداول المحادثية. طريقة التحقق: التحقق من أمثلة JSON الصالحة مقابل المخطط الحالي. الدليل: ملف project-discovery-record-conformance.md ونتيجة التحقق من الأمثلة.
  - `AC-039` (REQ-022): تثبت المراجعة عدم كسر التوافق الخلفي لعقد ProjectDiscoveryRecord@1.0.0 وتحدد ما إذا كان يكفي كما هو أو يحتاج تحديثاً مبرراً. طريقة التحقق: مقارنة حقول العقد مع مستهلكيه وتوثيق أثر SemVer. الدليل: تقرير أثر التوافق في project-discovery-record-conformance.md.
- الاعتماديات: P1-04
### P3-02 — تحديد الفجوات البنيوية في SolutionCapabilityMap
- المشكلة: الخريطة الحالية تمثل قرارات المكونات، لكنها لا تُظهر بشكل صريح كافٍ نظاماً كلياً ورسم توافق عابر للمكونات.
- الهدف: تقييم خيارات الحل: إبقاء العقد الحالي مع artifact companion، أو تحديث major، أو إبقاء بعض البيانات في ADR، مع تحليل أثر المستهلكين.
- المالك: `api-contract-architect`؛ الحجم: `L` (1.5–3 days (relative pre-baseline range; excludes external wait))؛ المخاطر: RISK-003, RISK-004
- المسارات المملوكة: `working-copy/contracts/solution-capability-map-gap-analysis.md`
- المدخلات: مخرجات P2-05, P3-01
- المتطلبات المسبقة: اكتمال واعتماد مخرجات P2-05, اكتمال واعتماد مخرجات P3-01
- المستبعدات: تعديل أرشيف v2.4.0 الأصلي أو كسر التوافق الخلفي دون تحليل أثر SemVer
- شرط الإتمام: تسليم Contract gap analysis, Options paper: companion contract vs schema revision vs linked ADR artifacts ومراجعتها واستيفاء جميع معايير القبول المرتبطة بهذه المهمة.
- المخرجات:
  - Contract gap analysis
  - Options paper: companion contract vs schema revision vs linked ADR artifacts
- معايير القبول:
  - `AC-040` (REQ-002): ورقة تحليل الفجوات تحدد بدقة مواضع قصور SolutionCapabilityMap@1.0.0 في تمثيل قرار معمارية النظام الكامل. طريقة التحقق: فحص schema الحالي مقابل متطلبات نموذج P2-01. الدليل: ملف solution-capability-map-gap-analysis.md.
  - `AC-041` (REQ-003): تقيم ورقة الفجوات كفاية تمثيل خيارات المعمارية المكونية (المستوى، النطاق، المعايير، الأدلة) في العقد الحالي. طريقة التحقق: مقارنة حقول architecture_options الحالية مع نموذج P2-02. الدليل: قسم الفجوات المكونية في solution-capability-map-gap-analysis.md.
  - `AC-042` (REQ-004): تقيم ورقة الفجوات كفاية حقول التقنية (الإصدار، دورة الدعم، الترخيص، متطلبات التشغيل) في العقد الحالي. طريقة التحقق: مقارنة حقول technology_options الحالية مع نموذج P2-04. الدليل: قسم فجوات التقنية في solution-capability-map-gap-analysis.md.
  - `AC-043` (REQ-005): تقيم ورقة الفجوات غياب تمثيل رسم التوافق العابر للمكونات وتحدد خيارات المعالجة (عقد مرافق مقابل MAJOR revision مقابل ADR مهيكل). طريقة التحقق: مقارنة الخيارات الثلاثة من حيث أثر المستهلكين والتعقيد والتوافق. الدليل: جدول مفاضلة الخيارات في solution-capability-map-gap-analysis.md.
  - `AC-044` (REQ-022): تحدد ورقة الفجوات تصنيف التوافق (MAJOR/MINOR/PATCH) وأثر المستهلكين لكل خيار معالجة مقترح وفق سياسة SemVer. طريقة التحقق: مراجعة تصنيف SemVer لكل خيار مع CONTRACTS_OVERVIEW.md. الدليل: قسم تصنيف SemVer في solution-capability-map-gap-analysis.md.
- الاعتماديات: P2-05, P3-01
### P3-03 — تصميم العقود المهيكلة للقرارات النظامية والمكونية والتقنية
- المشكلة: تحتاج المخرجات أن تكون قابلة للاستهلاك والتحقق دون ضياع ترابط القرار النظامي والمكونات.
- الهدف: إعداد العقود/الأغلفة الهيكلية اللازمة لتسليم system architecture, component decisions, technology decisions, compatibility results.
- المالك: `api-contract-architect`؛ الحجم: `XL` (3–6 days (relative pre-baseline range; excludes external wait))؛ المخاطر: RISK-003, RISK-004
- المسارات المملوكة: `working-copy/contracts/json-schema/`, `working-copy/contracts/examples/`
- المدخلات: مخرجات P3-02
- المتطلبات المسبقة: اكتمال واعتماد مخرجات P3-02
- المستبعدات: تعديل أرشيف v2.4.0 الأصلي أو كسر التوافق الخلفي دون تحليل أثر SemVer
- شرط الإتمام: تسليم Draft JSON Schemas, Examples and contract ownership map, Versioning/migration note ومراجعتها واستيفاء جميع معايير القبول المرتبطة بهذه المهمة.
- المخرجات:
  - Draft JSON Schemas
  - Examples and contract ownership map
  - Versioning/migration note
- معايير القبول:
  - `AC-045` (REQ-002): مسودات JSON Schema والأمثلة تمثل قرار معمارية النظام الكامل وحدود المكونات وعلاقاتها بشكل قابل للتحقق الآلي. طريقة التحقق: التحقق من صحة مسودات المخطط والأمثلة باستخدام مدقق JSON Schema. الدليل: ملفات المخططات والأمثلة في working-copy/contracts/json-schema/.
  - `AC-046` (REQ-003): تدعم العقود الجديدة تمثيل قرار معماري مستقل لكل مكون مع مستواه وبدائله ومفاضلاته وربطه بقرار النظام. طريقة التحقق: التحقق من أمثلة JSON متعددة المكونات بمعماريات مختلفة. الدليل: أمثلة JSON ناجحة التحقق في working-copy/contracts/examples/.
  - `AC-047` (REQ-004): تدعم العقود الجديدة تمثيل سجل تقييم التقنية لكل مكون مع التمييز بين المرصود والموصى به وحقول الدعم والتكلفة والأمن. طريقة التحقق: فحص الحقول والمثال التطبيقي لتقييم التقنية. الدليل: مخطط وأمثلة Technology Decision Record.
  - `AC-048` (REQ-005): تتضمن العقود الجديدة تمثيلاً مهيكلاً لنتائج التوافق العابر للمكونات وحالة كل تفاعل (PASS/FAIL/UNKNOWN). طريقة التحقق: التحقق الآلي من مثال مصفوفة توافق متعددة المكونات. الدليل: مخطط وأمثلة Cross-Component Compatibility.
  - `AC-049` (REQ-006): تفرض العقود المهيكلة حقولاً صريحة للمجهولات والتعارضات والقيود المفتوحة وحالة الاعتماد. طريقة التحقق: اختبار رفض أمثلة تخفي المجهولات أو تترك حالة الاعتماد فارغة. الدليل: نتائج حالات الرفض السلبية للمخطط.
  - `AC-050` (REQ-008): تحافظ العقود الجديدة أو المرافقة على الترابط مع SolutionCapabilityMap دون ازدواجية متعارضة لمصدر الحقيقة. طريقة التحقق: مراجعة خريطة ملكية العقود (contract ownership map). الدليل: خريطة الملكية ومذكرة الترحيل في working-copy/contracts/.
  - `AC-051` (REQ-022): تلتزم مسودات العقود بسياسة SemVer وتوثق مسار الترحيل والأثر على المستهلكين. طريقة التحقق: مراجعة مذكرة الإصدار والترحيل مقابل CONTRACTS_OVERVIEW.md. الدليل: وثيقة Versioning/migration note.
- الاعتماديات: P3-02
### P3-04 — توحيد تسجيل معرفات المهارات وإصداراتها والتغطية
- المشكلة: مخرجات L1 السابقة استخدمت أدواراً عامة وأرقاماً غير متسقة ولم تبين معرفات المهارات الدقيقة.
- الهدف: تحديد سجل authoritative للمهارة والنسخة والمالك والتغطية وحالة التأهيل وربطها بالقدرة والمكون.
- المالك: `delivery-orchestrator`؛ الحجم: `L` (1.5–3 days (relative pre-baseline range; excludes external wait))؛ المخاطر: RISK-005
- المسارات المملوكة: `working-copy/contracts/skill-coverage-registry.json`, `working-copy/contracts/skill-coverage-schema.json`
- المدخلات: مخرجات P1-03
- المتطلبات المسبقة: اكتمال واعتماد مخرجات P1-03
- المستبعدات: تعديل أرشيف v2.4.0 الأصلي أو كسر التوافق الخلفي دون تحليل أثر SemVer
- شرط الإتمام: تسليم Skill coverage record, Skill ID/version/status matrix, Gap and external expertise fields ومراجعتها واستيفاء جميع معايير القبول المرتبطة بهذه المهمة.
- المخرجات:
  - Skill coverage record
  - Skill ID/version/status matrix
  - Gap and external expertise fields
- معايير القبول:
  - `AC-052` (REQ-009): يفرض سجل المهارات المهيكل تسجيل skill_id وإصدارها الدقيق وحالة تأهيلها لكل قدرة مطلوبة بدلاً من الاكتفاء باسم الدور. طريقة التحقق: التحقق الآلي من schema سجل تغطية المهارات. الدليل: ملف skill-coverage-schema.json وskill-coverage-registry.json.
  - `AC-053` (REQ-010): يدعم سجل التغطية تسجيل حالات missing_skill وexternal_expert_required وأداة خارجية مناسبة مع بيان الأثر التشغيلي. طريقة التحقق: اختبار السجل بمثال قدرة غير مغطاة بمهارة داخلية. الدليل: مثال قدرة غير مغطاة ناجح التحقق في skill-coverage-registry.json.
  - `AC-054` (REQ-019): يمنع سجل المهارات منح حالة QUALIFIED لأي مهارة ما لم ترتبط بدليل تأهيل فعلي ونطاق محدد. طريقة التحقق: فحص قيود الحقول لحالة qualification_status في المخطط. الدليل: قواعد التحقق في skill-coverage-schema.json.
  - `AC-055` (REQ-021): تتضمن مصفوفة المهارات بيانات الحرجية والمخاطر والاعتماديات اللازمة لاختيار عينة L2 المبررة. طريقة التحقق: مراجعة حقول الحرجية والمخاطر لجميع الـ87 مهارة. الدليل: مصفوفة المهارات المحدثة في working-copy/contracts/.
- الاعتماديات: P1-03
### P3-05 — التحقق من العقود والتوافق الخلفي والأمثلة
- المشكلة: قد تظل عقود جديدة سليمة منفردة لكنها تتعارض مع المستهلكين أو الأمثلة القديمة.
- الهدف: تنفيذ تحقق آلي لبنى العقود الجديدة والأمثلة السلبية والتوافق الخلفي قبل نشرها في نسخة لاحقة.
- المالك: `quality-engineer`؛ الحجم: `L` (1.5–3 days (relative pre-baseline range; excludes external wait))؛ المخاطر: RISK-003
- المسارات المملوكة: `working-copy/contracts/tests/`, `working-copy/contracts/compatibility-report.md`
- المدخلات: مخرجات P3-03, P3-04
- المتطلبات المسبقة: اكتمال واعتماد مخرجات P3-03, اكتمال واعتماد مخرجات P3-04
- المستبعدات: تعديل أرشيف v2.4.0 الأصلي أو كسر التوافق الخلفي دون تحليل أثر SemVer
- شرط الإتمام: تسليم Contract validation test suite, Compatibility report, Versioned working-copy artifacts ومراجعتها واستيفاء جميع معايير القبول المرتبطة بهذه المهمة.
- المخرجات:
  - Contract validation test suite
  - Compatibility report
  - Versioned working-copy artifacts
- معايير القبول:
  - `AC-056` (REQ-007): تنجح اختبارات التحقق الآلي لعقد ProjectDiscoveryRecord@1.0.0 على الأمثلة الصالحة وترفض الأمثلة المخالفة. طريقة التحقق: تشغيل حزمة اختبارات العقود على الأمثلة الإيجابية والسلبية. الدليل: نتائج اختبارات العقود في working-copy/contracts/compatibility-report.md.
  - `AC-057` (REQ-008): تنجح اختبارات التحقق الآلي لعقود الحل والمعمارية (SolutionCapabilityMap والعقود المرافقة) على الأمثلة الصالحة وترفض المخالفة. طريقة التحقق: تشغيل حزمة اختبارات العقود وتسجيل النتائج الخام. الدليل: تقرير compatibility-report.md وسجل الاختبارات.
  - `AC-058` (REQ-022): يثبت تقرير التوافق عدم كسر المستهلكين الحاليين أو يوثق خطة الترحيل المعتمدة وفق SemVer. طريقة التحقق: تشغيل اختبارات التوافق الخلفي على أمثلة الإصدار السابق. الدليل: قسم التوافق الخلفي في compatibility-report.md.
  - `AC-059` (REQ-023): تُعاد اختبارات الحزمة الثابتة ومطابقة المهارات على نسخة العمل في P3 مع حفظ البصمات دون المساس بأرشيف v2.4.0 الأصلي. طريقة التحقق: تشغيل validate_ecosystem.py وskill_conformance.py وpytest على نسخة العمل ومقارنة بصمة الأرشيف الأصلي. الدليل: نتائج الاختبارات الثابتة وبصمة عدم تغير الأرشيف الأصلي.
- الاعتماديات: P3-03, P3-04

## شروط الخروج
- جميع مهام المرحلة (P3-01, P3-02, P3-03, P3-04, P3-05) مكتملة وفق معايير القبول وأدلتها المباشرة أو مسجلة كـBLOCKED/NOT_ASSESSED بقرار صريح.
