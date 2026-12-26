# P4 — قدرات مضيف المحرر وسلامة الاستدعاء

**الهدف:** إثبات الإمكانات الفعلية لمسارات Editor-Native وتسجيل الأدلة دون Runtime مستقل.

**المتطلبات:** REQ-012, REQ-013, REQ-015, REQ-024, REQ-017, REQ-019, REQ-014

## شروط الدخول
- اكتمال P1-02 وتحديد بيئات المحرر المستهدفة مبدئياً (OPEN-001/002 للحسم قبل P4-02)

## المهام
### P4-01 — جرد قدرات مضيفي المحرر وإصداراتهم الفعلية
- المشكلة: التأهيل السابق سجل ENV-01 وENV-02 كبيئتين PARTIAL ولم تتوفر أداة استدعاء أصلية؛ إصدارات المضيف الحالية غير معروفة.
- الهدف: جمع وصف قابل للتكرار لقدرات VS Code وAntigravity والوكيل والإضافات والأدوات المسموحة.
- المالك: `platform-engineer`؛ الحجم: `M` (0.5–1.5 days (relative pre-baseline range; excludes external wait))؛ المخاطر: RISK-001, RISK-007
- المسارات المملوكة: `working-copy/host-qualification/host-capability-matrix.md`
- المدخلات: مخرجات P1-02
- المتطلبات المسبقة: اكتمال واعتماد مخرجات P1-02
- المستبعدات: بناء Runtime مستقل أو خدمة خلفية أو محاكاة PASS عند غياب قدرة المضيف
- شرط الإتمام: تسليم Host capability matrix, Reproducible environment capture checklist ومراجعتها واستيفاء جميع معايير القبول المرتبطة بهذه المهمة.
- المخرجات:
  - Host capability matrix
  - Reproducible environment capture checklist
- معايير القبول:
  - `AC-060` (REQ-012): مصفوفة قدرات المضيف توثق الإصدار الدقيق لـVS Code وAntigravity والوكيل والإضافات والأدوات المتاحة، وتسجل UNKNOWN/BLOCKED لأي قدرة غير مثبتة. طريقة التحقق: فحص فعلي لبيئتي المحرر وتسجيل مخرجات الإصدار والأدوات. الدليل: ملف host-capability-matrix.md وقائمة الفحص القابلة للتكرار.
  - `AC-061` (REQ-013): تثبت مصفوفة قدرات المضيف الالتزام بنموذج Editor-Native دون إدخال Runtime مستقل أو خدمة خلفية أو Worker Pool. طريقة التحقق: مراجعة تصميم المسار ومقارنته بسياسة EDITOR_NATIVE_ORCHESTRATION_MODEL. الدليل: تأكيد الالتزام في host-capability-matrix.md.
  - `AC-062` (REQ-015): تحدد قائمة فحص البيئة البيانات الإلزامية القابلة للتدقيق (معرف الجلسة، المضيف، النموذج، الأدوات، نسخة المهارة) لكل تشغيل L2. طريقة التحقق: مراجعة حقول قائمة الفحص مقابل متطلبات L2-01..L2-14. الدليل: قائمة Environment capture checklist.
- الاعتماديات: P1-02
### P4-02 — تصميم مسار استدعاء مهارة متوافق مع Editor-Native
- المشكلة: الغياب السابق لمسار invocation منع اختبارات L2؛ لا يجوز علاج المشكلة بإنشاء Runtime مستقل مخالف لتوجه v2.4.0.
- الهدف: اختيار مسار استدعاء قابل للتدقيق يستند إلى إمكانات المضيف الفعلية أو وضع بديل مصرح به يعلن حدوده.
- المالك: `platform-engineer`؛ الحجم: `L` (1.5–3 days (relative pre-baseline range; excludes external wait))؛ المخاطر: RISK-001, RISK-007
- المسارات المملوكة: `working-copy/host-qualification/editor-native-invocation-design.md`
- المدخلات: مخرجات P4-01
- المتطلبات المسبقة: اكتمال واعتماد مخرجات P4-01
- المستبعدات: بناء Runtime مستقل أو خدمة خلفية أو محاكاة PASS عند غياب قدرة المضيف
- شرط الإتمام: تسليم Editor-native invocation design, Decision record and blocked-path behavior ومراجعتها واستيفاء جميع معايير القبول المرتبطة بهذه المهمة.
- المخرجات:
  - Editor-native invocation design
  - Decision record and blocked-path behavior
- معايير القبول:
  - `AC-063` (REQ-012): يحدد تصميم مسار الاستدعاء مساراً فعلياً مثبتاً لاستدعاء SKILL.md داخل كل مضيف، ويفرض حالة BLOCKED الصريحة عند غيابه دون محاكاة. طريقة التحقق: مراجعة التصميم وتجربة مسار الاستدعاء على قدرة مضيف حقيقية. الدليل: وثيقة editor-native-invocation-design.md.
  - `AC-064` (REQ-013): يخلو تصميم مسار الاستدعاء تماماً من أي خدمة dispatch خلفية أو runtime مستقل خارج قدرات المضيف الأصلية. طريقة التحقق: مراجعة معمارية التصميم مقابل قيود DEC-002 وREQ-013. الدليل: مراجعة التوافق مع Editor-Native في editor-native-invocation-design.md.
  - `AC-065` (REQ-015): يضمن تصميم الاستدعاء التقاط دليل الاستدعاء وتطبيق المهارة ومخرجاتها ونتائج فحصها بصيغة قابلة للتدقيق. طريقة التحقق: مراجعة مخرجات التسجيل المقترحة في التصميم. الدليل: نموذج سجل الاستدعاء في editor-native-invocation-design.md.
  - `AC-066` (REQ-024): يثبت التصميم أن التشغيل يظل محصوراً في بيئات الاختبار المعزولة دون أي نشر إنتاجي أو تشغيل خلفي متعدد الوكلاء. طريقة التحقق: مراجعة ضوابط الحدود في التصميم. الدليل: قسم حدود التشغيل في editor-native-invocation-design.md.
- الاعتماديات: P4-01
### P4-03 — استكمال نموذج سير العمل والأدلة داخل المحرر
- المشكلة: إثبات L2/L3 يتطلب تسجيل host context والمهارة المستدعاة والمخرجات والفحوص والموانع والتسليمات.
- الهدف: تحديد البيانات الإلزامية في EditorWorkflowLedger والحد الأدنى للأدلة الخام وربطها بالعقود.
- المالك: `delivery-orchestrator`؛ الحجم: `M` (0.5–1.5 days (relative pre-baseline range; excludes external wait))؛ المخاطر: RISK-001, RISK-007
- المسارات المملوكة: `working-copy/host-qualification/editor-workflow-ledger-spec.md`
- المدخلات: مخرجات P4-02
- المتطلبات المسبقة: اكتمال واعتماد مخرجات P4-02
- المستبعدات: بناء Runtime مستقل أو خدمة خلفية أو محاكاة PASS عند غياب قدرة المضيف
- شرط الإتمام: تسليم EditorWorkflowLedger completion checklist, Evidence capture conventions ومراجعتها واستيفاء جميع معايير القبول المرتبطة بهذه المهمة.
- المخرجات:
  - EditorWorkflowLedger completion checklist
  - Evidence capture conventions
- معايير القبول:
  - `AC-067` (REQ-013): تحدد مواصفة EditorWorkflowLedger الحقول الإلزامية لتسجيل الجلسة والمضيف والمهارة والمهمة ونتيجة التحقق مع تمييز unsupported/resume not available. طريقة التحقق: مراجعة مواصفة السجل مقابل EDITOR_NATIVE_ORCHESTRATION_MODEL. الدليل: ملف editor-workflow-ledger-spec.md.
  - `AC-068` (REQ-015): تربط اتفاقيات التقاط الأدلة كل مخرج L2 بالجلسة والمضيف وإصدار المهارة الدقيق ونتائج التحقق. طريقة التحقق: فحص نموذج التتبع داخل editor-workflow-ledger-spec.md. الدليل: اتفاقيات Evidence capture conventions.
  - `AC-069` (REQ-017): يتضمن EditorWorkflowLedger حقول تسليمات الأدوار والمهارات ومالك كل مخرج ومرجع العقد وحالة التحقق والاعتماديات اللازمة لـL3. طريقة التحقق: مراجعة حقول التسليم البيني في مواصفة السجل. الدليل: حقول التسليمات البينية في editor-workflow-ledger-spec.md.
  - `AC-070` (REQ-019): تمنع قواعد السجل وسم أي مخرج بـQUALIFIED دون وجود دليل خام مرتبط به ومستوفٍ لنطاقه. طريقة التحقق: فحص قواعد التحقق من الحالة في السجل. الدليل: قواعد الحالة والحدود في editor-workflow-ledger-spec.md.
- الاعتماديات: P4-02
### P4-04 — تأمين مساحات اختبار المضيف وتجربة القراءة والكتابة
- المشكلة: الخط الأساسي يجب أن يبقى immutable، ويجب أن تعمل التجارب في نسخ عمل منفصلة مع حدود صلاحيات واضحة.
- الهدف: تجهيز مشروع تجريبي ونسخ عمل وأدلة Git/filesystem وسلامة عمليات الوكيل قبل أي اختبار L2.
- المالك: `quality-engineer`؛ الحجم: `M` (0.5–1.5 days (relative pre-baseline range; excludes external wait))؛ المخاطر: RISK-001, RISK-006
- المسارات المملوكة: `working-copy/host-qualification/sandbox-layout/`, `working-copy/host-qualification/preflight-safety-evidence.md`
- المدخلات: مخرجات P4-03
- المتطلبات المسبقة: اكتمال واعتماد مخرجات P4-03
- المستبعدات: بناء Runtime مستقل أو خدمة خلفية أو محاكاة PASS عند غياب قدرة المضيف
- شرط الإتمام: تسليم Host test workspace layout, Preflight and safety evidence ومراجعتها واستيفاء جميع معايير القبول المرتبطة بهذه المهمة.
- المخرجات:
  - Host test workspace layout
  - Preflight and safety evidence
- معايير القبول:
  - `AC-071` (REQ-013): يثبت فحص ما قبل التشغيل (Preflight) أن مساحات اختبار المضيف تلتزم بنموذج Editor-Native وتقيد عمليات الوكيل داخل working-runs. طريقة التحقق: تشغيل اختبار صلاحيات ومسار عمل داخل sandbox-layout. الدليل: تقرير preflight-safety-evidence.md.
  - `AC-072` (REQ-014): تثبت تجربة القراءة والكتابة أن أرشيف v2.4.0 الأصلي محمي كـread-only ولا يقبل أي كتابة أثناء تشغيل الوكلاء. طريقة التحقق: إجراء اختبار محاولة كتابة/فحص صلاحيات والتأكد من ثبات SHA-256 للأصل. الدليل: نتائج اختبار العزل في preflight-safety-evidence.md.
  - `AC-073` (REQ-015): تثبت بيئة الاختبار حفظ الحالة السابقة (Git/filesystem snapshot) قبل كل تشغيل L2 وإمكانية استعادتها. طريقة التحقق: التحقق من أخذ لقطة قبلية وبعدية لمساحة working-runs. الدليل: سجل لقطات الحالة في preflight-safety-evidence.md.
- الاعتماديات: P4-03

## شروط الخروج
- جميع مهام المرحلة (P4-01, P4-02, P4-03, P4-04) مكتملة وفق معايير القبول وأدلتها المباشرة أو مسجلة كـBLOCKED/NOT_ASSESSED بقرار صريح.
