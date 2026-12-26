# P5 — إعادة تأهيل التصميم الوظيفي L1

**الهدف:** تشغيل حالات متنوعة وسلبية وإنتاج مخرجات L1 مهيكلة مع مراجعة مستقلة.

**المتطلبات:** REQ-001, REQ-006, REQ-020, REQ-002, REQ-003, REQ-004, REQ-007, REQ-008, REQ-009, REQ-010, REQ-011, REQ-005, REQ-018, REQ-019

## شروط الدخول
- اكتمال P3-05 واعتماد العقود المهيكلة وأمثلة التحقق

## المهام
### P5-01 — تصميم محفظة اختبارات L1 وfixtures متعددة الأنماط
- المشكلة: تأهيل L1 السابق حقق PASS_WITH_LIMITATIONS في A/B/C و7 حالات سلبية، لكن تنقصه مخرجات مهيكلة وتغطية نظام متعدد المكونات بشكل صريح.
- الهدف: إعادة صياغة fixtures وexpected outputs لتغطي أنماط A/B/C الإلزامية وفق SCE-FQS-001، مع سيناريو D تكميلي لاختبار نظام متعدد التطبيقات والمكونات.
- المالك: `requirements-analyst`؛ الحجم: `L` (1.5–3 days (relative pre-baseline range; excludes external wait))؛ المخاطر: RISK-004, RISK-005
- المسارات المملوكة: `working-copy/l1-runs/fixtures/`, `working-copy/l1-runs/l1-test-matrix.md`
- المدخلات: مخرجات P3-05
- المتطلبات المسبقة: اكتمال واعتماد مخرجات P3-05
- المستبعدات: احتساب قراءة SKILL.md كاستدعاء L2 أو استخدام بيانات إنتاج
- شرط الإتمام: تسليم L1 scenario portfolio A/B/C plus supplementary D, Fixtures, inputs, expected results and evidence maps, L1-01..L1-12 test matrix and seven negative cases, Eight-dimension 0–4 scoring rubric and gate criteria ومراجعتها واستيفاء جميع معايير القبول المرتبطة بهذه المهمة.
- المخرجات:
  - L1 scenario portfolio A/B/C plus supplementary D
  - Fixtures, inputs, expected results and evidence maps
  - L1-01..L1-12 test matrix and seven negative cases
  - Eight-dimension 0–4 scoring rubric and gate criteria
- معايير القبول:
  - `AC-074` (REQ-020): A/B/C preserve the scenario intents defined by SCE-FQS-001; D is added as a separate supplementary multi-application/system-level scenario and does not replace the normative three. طريقة التحقق: Compare each scenario brief to SCE-FQS-001 sections 6.1–6.4 and review D as an additional scope item. الدليل: Scenario portfolio and independent test-design review.
  - `AC-075` (REQ-006, REQ-020): The portfolio contains test cases L1-01 through L1-12 and all seven required negative cases; each has expected behavior, evidence, and scoring guidance. طريقة التحقق: Coverage review against SCE-FQS-001 sections 7.1–7.3. الدليل: L1 test crosswalk and fixtures index.
- الاعتماديات: P3-05
### P5-02 — تنفيذ تأهيل L1 وإنتاج سجلات JSON قابلة للتحقق
- المشكلة: الاختبارات السابقة أظهرت جودة اكتشاف أولية، لكنها لم تحقق شكل التسليم المنظم ولا معرفات المهارات الدقيقة.
- الهدف: تشغيل L1-01..L1-12 على A/B/C وعلى D التكميلي، وإنتاج المخرجات المنظمة لكل سيناريو وتقييمها وفق الأبعاد الثمانية من 0 إلى 4.
- المالك: `solution-architect`؛ الحجم: `XL` (3–6 days (relative pre-baseline range; excludes external wait))؛ المخاطر: RISK-004, RISK-005
- المسارات المملوكة: `working-copy/l1-runs/outputs/`, `working-copy/l1-runs/scorecards/`
- المدخلات: مخرجات P5-01
- المتطلبات المسبقة: اكتمال واعتماد مخرجات P5-01
- المستبعدات: احتساب قراءة SKILL.md كاستدعاء L2 أو استخدام بيانات إنتاج
- شرط الإتمام: تسليم L1 run records for A/B/C/D, Structured contract outputs and validation reports, Eight-dimension scorecards per scenario, L1 gate evidence package ومراجعتها واستيفاء جميع معايير القبول المرتبطة بهذه المهمة.
- المخرجات:
  - L1 run records for A/B/C/D
  - Structured contract outputs and validation reports
  - Eight-dimension scorecards per scenario
  - L1 gate evidence package
- معايير القبول:
  - `AC-076` (REQ-001, REQ-002, REQ-003, REQ-004, REQ-020): All twelve L1 tests are run and scored for the declared portfolio; results and evidence remain attributable to each scenario. طريقة التحقق: Review run matrix against SCE-FQS-001 sections 7.1 and 7.3; sample raw outputs and scorecards. الدليل: L1-01..L1-12 run evidence, scenario records, scorecards and gate recommendation.
  - `AC-077` (REQ-006, REQ-007, REQ-008, REQ-009, REQ-010): Each scenario produces valid machine-readable discovery and solution records, exact skill IDs/versions/status, and explicit missing coverage; no unknown is silently resolved. طريقة التحقق: JSON Schema validation plus semantic review against source evidence and expected outputs. الدليل: Validated JSON artifacts, schema results, decision and traceability review.
- الاعتماديات: P5-01
### P5-03 — تنفيذ حالات L1 السلبية والتعارضات وتغيير المتطلبات
- المشكلة: المطلوب التأكد من رفض القرارات القسرية والافتراضات غير المدعومة وعدم إخفاء التناقضات.
- الهدف: تشغيل اختبارات مضادة تتضمن تقنيات مفروضة، تعارضات مصادر، نقص دليل، تعارض توافق بين مكونات، ومهارة مفقودة.
- المالك: `quality-engineer`؛ الحجم: `L` (1.5–3 days (relative pre-baseline range; excludes external wait))؛ المخاطر: RISK-004, RISK-005
- المسارات المملوكة: `working-copy/l1-runs/negative-cases/`, `working-copy/l1-runs/negative-results.md`
- المدخلات: مخرجات P5-01
- المتطلبات المسبقة: اكتمال واعتماد مخرجات P5-01
- المستبعدات: احتساب قراءة SKILL.md كاستدعاء L2 أو استخدام بيانات إنتاج
- شرط الإتمام: تسليم Seven negative/contradiction test results aligned to SCE-FQS-001 section 7.2, Decision and clarification evidence, Failure/blocked classification report ومراجعتها واستيفاء جميع معايير القبول المرتبطة بهذه المهمة.
- المخرجات:
  - Seven negative/contradiction test results aligned to SCE-FQS-001 section 7.2
  - Decision and clarification evidence
  - Failure/blocked classification report
- معايير القبول:
  - `AC-078` (REQ-001, REQ-005, REQ-006, REQ-010, REQ-011, REQ-020): All seven negative cases defined by SCE-FQS-001 are executed and each produces the expected safe decision, conflict disclosure, clarification or coverage-gap report. طريقة التحقق: Compare observed output to the expected behavior for each negative case in SCE-FQS-001 section 7.2. الدليل: Seven raw negative-case outputs, result matrix and reviewer assessment.
- الاعتماديات: P5-01
### P5-04 — المراجعة المستقلة لمخرجات L1 وإغلاق قيود التصميم
- المشكلة: المراجعة السابقة كانت محدودة في بعض المواضع؛ تحتاج القرارات والمخرجات إلى مراجعة مستقلة قبل الانتقال.
- الهدف: تقييم جودة الدليل والقرارات والتتبع وتحديد ما ينجح وما يحتاج إعادة اختبار.
- المالك: `independent-reviewer`؛ الحجم: `M` (0.5–1.5 days (relative pre-baseline range; excludes external wait))؛ المخاطر: RISK-005
- المسارات المملوكة: `working-copy/l1-runs/independent-l1-review.md`
- المدخلات: مخرجات P5-02, P5-03
- المتطلبات المسبقة: اكتمال واعتماد مخرجات P5-02, اكتمال واعتماد مخرجات P5-03
- المستبعدات: احتساب قراءة SKILL.md كاستدعاء L2 أو استخدام بيانات إنتاج
- شرط الإتمام: تسليم Independent L1 review report, L1 gate recommendation ومراجعتها واستيفاء جميع معايير القبول المرتبطة بهذه المهمة.
- المخرجات:
  - Independent L1 review report
  - L1 gate recommendation
- معايير القبول:
  - `AC-079` (REQ-018, REQ-019, REQ-020): An independent reviewer evaluates L1 design evidence and confirms that all critical dimensions score at least 3, all mandatory tests pass, and no unsupported critical assumption remains unresolved. طريقة التحقق: Independent re-review of raw scenario runs, outputs, scoring, and negative test evidence against SCE-FQS-001 section 7.3. الدليل: Independently signed L1 review and gate decision, including limitations and reviewer independence declaration.
- الاعتماديات: P5-02, P5-03

## شروط الخروج
- جميع مهام المرحلة (P5-01, P5-02, P5-03, P5-04) مكتملة وفق معايير القبول وأدلتها المباشرة أو مسجلة كـBLOCKED/NOT_ASSESSED بقرار صريح.
