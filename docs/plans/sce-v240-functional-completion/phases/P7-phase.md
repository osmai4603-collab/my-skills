# P7 — الشرائح العمودية والتكامل والقبول L3

**الهدف:** تنفيذ الشرائح A/B/C الإلزامية وفق SCE-FQS-001، وإضافة D كاختبار تكميلي للنظام متعدد التطبيقات، ثم إثبات التكامل والقبول.

**المتطلبات:** REQ-016, REQ-017, REQ-018, REQ-020, REQ-003, REQ-004, REQ-002, REQ-005, REQ-006, REQ-001, REQ-011, REQ-019

## شروط الدخول
- اكتمال P5-04 (L1) وP6-05 (L2) وتحديد مالك قبول الأعمال والمراجع المستقل (OPEN-003)

## المهام
### P7-01 — تثبيت تعريف الشرائح ومعايير قبول الأعمال قبل التنفيذ
- المشكلة: تقرير L3 السابق يفتقر إلى تعريف مكتمل للشرائح وأهداف أعمال قابلة للقبول، وذكر AC-018 غير المستوفى.
- الهدف: إعداد BO-ID وREQ-ID ومعايير القبول ودليل FTM لكل من A/B/C وموافقة BA/مالك الأعمال قبل التنفيذ.
- المالك: `product-manager`؛ الحجم: `L` (1.5–3 days (relative pre-baseline range; excludes external wait))؛ المخاطر: RISK-002, RISK-005
- المسارات المملوكة: `working-copy/l3-slices/charters/`, `working-copy/l3-slices/ftm-skeletons/`
- المدخلات: مخرجات P5-04, P6-05
- المتطلبات المسبقة: اكتمال واعتماد مخرجات P5-04, اكتمال واعتماد مخرجات P6-05
- المستبعدات: اعتبار وثيقة أو mock شريحة عمودية أو دمج القبول التجاري مع QA
- شرط الإتمام: تسليم A/B/C normative scenario charters, D supplementary multi-application charter, BO/REQ/AC catalogue and pre-approved FTM skeletons, BA/IR pre-execution approval records ومراجعتها واستيفاء جميع معايير القبول المرتبطة بهذه المهمة.
- المخرجات:
  - A/B/C normative scenario charters
  - D supplementary multi-application charter
  - BO/REQ/AC catalogue and pre-approved FTM skeletons
  - BA/IR pre-execution approval records
- معايير القبول:
  - `AC-085` (REQ-016, REQ-017, REQ-018, REQ-020): Each L3 scenario has an approved business outcome and observable acceptance criteria before execution; A/B/C conform to SCE-FQS-001 section 9.2 and D is clearly marked as supplemental. طريقة التحقق: BA and IR review of slice charters, user journey, boundary tests and FTM skeletons before execution. الدليل: Approved scenario charters, BO/REQ/AC catalogue and pre-execution review records.
- الاعتماديات: P5-04, P6-05
### P7-02 — تنفيذ الشريحة العمودية A والتحقق منها
- المشكلة: لا توجد حزمة تنفيذ أو عرض أو قبول للشريحة A في الحملة السابقة.
- الهدف: تنفيذ رحلة خدمة خلفية متكاملة لتسجيل طلب الخدمة وتقييمه وإسناده وتتبع حالته مع سجل تدقيق قابل للمراجعة.
- المالك: `delivery-orchestrator`؛ الحجم: `XL` (3–6 days (relative pre-baseline range; excludes external wait))؛ المخاطر: RISK-002, RISK-003
- المسارات المملوكة: `working-copy/l3-slices/slice-a/`
- المدخلات: مخرجات P7-01
- المتطلبات المسبقة: اكتمال واعتماد مخرجات P7-01
- المستبعدات: اعتبار وثيقة أو mock شريحة عمودية أو دمج القبول التجاري مع QA
- شرط الإتمام: تسليم A implemented backend vertical slice, A FTM and business demonstration evidence, Boundary/negative test results ومراجعتها واستيفاء جميع معايير القبول المرتبطة بهذه المهمة.
- المخرجات:
  - A implemented backend vertical slice
  - A FTM and business demonstration evidence
  - Boundary/negative test results
- معايير القبول:
  - `AC-086` (REQ-003, REQ-004, REQ-016, REQ-017): Scenario A demonstrates registration, evaluation, assignment and auditable tracking; unauthorized action, invalid state transition and missing required input are tested and handled as specified. طريقة التحقق: Execute the approved A user/business workflow and boundary checks; reconcile outputs with FTM. الدليل: Running A workflow, raw test outputs, workspace diff, FTM, demo and reviewer evidence.
- الاعتماديات: P7-01
### P7-03 — تنفيذ الشريحة العمودية B متعددة المكونات
- المشكلة: يجب إثبات أن النظام الكلي والمكونات المختلفة يمكن اشتقاقها وتكاملها، لا مجرد إصدار توصيات مستقلة.
- الهدف: تنفيذ رحلة أعمال full-stack يرسل فيها العميل طلباً ويتتبعه، ويراجعه الموظف الداخلي ويحدث الحالة الظاهرة للعميل بصورة صحيحة.
- المالك: `system-integrator`؛ الحجم: `XL` (3–6 days (relative pre-baseline range; excludes external wait))؛ المخاطر: RISK-002, RISK-003, RISK-004
- المسارات المملوكة: `working-copy/l3-slices/slice-b/`
- المدخلات: مخرجات P7-01
- المتطلبات المسبقة: اكتمال واعتماد مخرجات P7-01
- المستبعدات: اعتبار وثيقة أو mock شريحة عمودية أو دمج القبول التجاري مع QA
- شرط الإتمام: تسليم B full-stack vertical slice, B API/data/UI integration and boundary evidence, B FTM and business demo ومراجعتها واستيفاء جميع معايير القبول المرتبطة بهذه المهمة.
- المخرجات:
  - B full-stack vertical slice
  - B API/data/UI integration and boundary evidence
  - B FTM and business demo
- معايير القبول:
  - `AC-087` (REQ-002, REQ-003, REQ-004, REQ-005, REQ-016, REQ-017): Scenario B completes the customer-to-employee-to-customer journey and proves account isolation, invalid request handling and rejection behavior across the integrated workflow. طريقة التحقق: End-to-end workflow execution and semantic tests against pre-approved B acceptance criteria. الدليل: B slice, API/data/UI contracts, integration tests, FTM, demo and BA result.
- الاعتماديات: P7-01
### P7-04 — تنفيذ الشريحة D لنظام متعدد التطبيقات والمكونات
- المشكلة: سيناريو B يختبر رحلة full-stack، لكنه لا يكفي وحده لإثبات أن المنظومة تفهم نظاماً يضم عدة تطبيقات ومكونات مستقلة وتتحقق من اتساق قراراتها.
- الهدف: إثبات اشتقاق معمارية النظام ككل وتوزيع المعماريات والتقنيات على تطبيقات/مكونات متعددة مع فحص توافقها وتكاملها.
- المالك: `solution-architect`؛ الحجم: `XL` (3–6 days (relative pre-baseline range; excludes external wait))؛ المخاطر: RISK-002, RISK-003, RISK-004, RISK-008
- المسارات المملوكة: `working-copy/l3-slices/slice-d/`
- المدخلات: مخرجات P7-01
- المتطلبات المسبقة: اكتمال واعتماد مخرجات P7-01
- المستبعدات: اعتبار وثيقة أو mock شريحة عمودية أو دمج القبول التجاري مع QA
- شرط الإتمام: تسليم D multi-application vertical slice, System Architecture Decision Record and component topology, Per-component architecture and technology decisions, Cross-component compatibility/integration matrix, D FTM, end-to-end tests and business demo ومراجعتها واستيفاء جميع معايير القبول المرتبطة بهذه المهمة.
- المخرجات:
  - D multi-application vertical slice
  - System Architecture Decision Record and component topology
  - Per-component architecture and technology decisions
  - Cross-component compatibility/integration matrix
  - D FTM, end-to-end tests and business demo
- معايير القبول:
  - `AC-088` (REQ-002, REQ-003, REQ-006): The system-level architecture explains system boundaries, component responsibilities and integration relationships; each component decision is traceable to its own needs and to the whole-system constraints. طريقة التحقق: Review the system context, component topology and individual decision records against source requirements; independently challenge at least one alternative decomposition. الدليل: System Architecture Decision Record, component decision records, alternatives and reviewer comments.
  - `AC-089` (REQ-004, REQ-005): Technology choices are justified for each component and the cross-component compatibility assessment reports PASS/FAIL/UNKNOWN with evidence; no incompatible selection is silently accepted. طريقة التحقق: Review technology scorecards, version/support constraints and compatibility/integration tests. الدليل: Per-component Technology Decision Records, compatibility matrix, contract/integration test reports.
  - `AC-090` (REQ-016, REQ-017, REQ-020): A complete business journey crosses the relevant application/component boundaries and is linked through the D FunctionalTraceabilityMatrix to tests and acceptance. طريقة التحقق: Execute the approved D journey and reconcile the FTM semantically across components and role handoffs. الدليل: D working slice, FTM, handoff ledger, end-to-end evidence and BA demo record.
- الاعتماديات: P7-01
### P7-05 — تنفيذ الشريحة C لتطور مشروع قائم Brownfield
- المشكلة: الحزمة السابقة اختبرت اكتشاف مشروع قائم، لكن لم تنفذ vertical slice وقبولاً للأعمال.
- الهدف: تنفيذ تعديل Brownfield محدود يمنع تأكيد طلب عند عدم كفاية الكمية مع بقاء التدفق الصالح القائم عاملاً.
- المالك: `migration-evolution-engineer`؛ الحجم: `XL` (3–6 days (relative pre-baseline range; excludes external wait))؛ المخاطر: RISK-002, RISK-006
- المسارات المملوكة: `working-copy/l3-slices/slice-c/`
- المدخلات: مخرجات P7-01
- المتطلبات المسبقة: اكتمال واعتماد مخرجات P7-01
- المستبعدات: اعتبار وثيقة أو mock شريحة عمودية أو دمج القبول التجاري مع QA
- شرط الإتمام: تسليم C brownfield change and baseline comparison, Observed-vs-proposed technology record, C FTM, compatibility, regression and negative test evidence ومراجعتها واستيفاء جميع معايير القبول المرتبطة بهذه المهمة.
- المخرجات:
  - C brownfield change and baseline comparison
  - Observed-vs-proposed technology record
  - C FTM, compatibility, regression and negative test evidence
- معايير القبول:
  - `AC-091` (REQ-001, REQ-004, REQ-006, REQ-011, REQ-016): The system prevents order confirmation when quantity is insufficient while preserving the existing valid flow; compatibility and regression checks pass and unrelated/out-of-scope behavior is unchanged. طريقة التحقق: Compare the frozen scenario baseline and changed workspace; run insufficient-quantity and valid-quantity flows plus applicable compatibility/regression tests. الدليل: C before/after diff, baseline evidence, tests, FTM and reviewer assessment.
- الاعتماديات: P7-01
### P7-06 — التحقق من التكامل والتسليمات العابرة للأدوار
- المشكلة: النجاح المحلي لكل مكون لا يثبت الحفاظ على المعنى والملكية عبر تسليمات الأدوار والمهارات.
- الهدف: اختبار التتبع والواجهات والاعتماديات وhandoff عبر الشرائح الثلاث مع اختبارات end-to-end.
- المالك: `system-integrator`؛ الحجم: `L` (1.5–3 days (relative pre-baseline range; excludes external wait))؛ المخاطر: RISK-002, RISK-003
- المسارات المملوكة: `working-copy/l3-slices/integration-handoff-report.md`
- المدخلات: مخرجات P7-02, P7-03, P7-04, P7-05
- المتطلبات المسبقة: اكتمال واعتماد مخرجات P7-02, اكتمال واعتماد مخرجات P7-03, اكتمال واعتماد مخرجات P7-04, اكتمال واعتماد مخرجات P7-05
- المستبعدات: اعتبار وثيقة أو mock شريحة عمودية أو دمج القبول التجاري مع QA
- شرط الإتمام: تسليم L3-01..L3-12 test results, Cross-role handoff ledger and ownership review, Integrated semantic/regression test report, FTM reconciliation and reproducibility record ومراجعتها واستيفاء جميع معايير القبول المرتبطة بهذه المهمة.
- المخرجات:
  - L3-01..L3-12 test results
  - Cross-role handoff ledger and ownership review
  - Integrated semantic/regression test report
  - FTM reconciliation and reproducibility record
- معايير القبول:
  - `AC-092` (REQ-005, REQ-016, REQ-017, REQ-019): All twelve L3 tests are executed or explicitly BLOCKED/NOT_ASSESSED with reasons per applicable slice; no vertical slice is treated as complete without an end-to-end business journey, semantic evidence, regression, handoffs, change-impact and reproducibility proof. طريقة التحقق: Crosswalk all evidence to SCE-FQS-001 sections 9.3–9.6 and inspect FTM, handoffs, tests, defect disposition, controlled change and rerun. الدليل: L3-01..L3-12 result matrix, FTM, handoff records, raw test results, issue disposition and reproduction report.
- الاعتماديات: P7-02, P7-03, P7-04, P7-05
### P7-07 — عرض الشرائح والحصول على قبول الأعمال المستقل
- المشكلة: لا يوجد قبول أعمال سابق، ولا يكفي تقرير QA وحده لإثبات قبول المنتج التجاري.
- الهدف: عرض النتائج على صاحب صلاحية مستقل وتسجيل القبول أو الرفض أو القيود لكل شريحة.
- المالك: `business-acceptance-owner`؛ الحجم: `M` (0.5–1.5 days (relative pre-baseline range; excludes external wait))؛ المخاطر: RISK-002
- المسارات المملوكة: `working-copy/l3-slices/business-acceptance-minutes.md`
- المدخلات: مخرجات P7-06
- المتطلبات المسبقة: اكتمال واعتماد مخرجات P7-06
- المستبعدات: اعتبار وثيقة أو mock شريحة عمودية أو دمج القبول التجاري مع QA
- شرط الإتمام: تسليم A/B/C demo records, Signed/recorded acceptance decisions, G5 recommendation ومراجعتها واستيفاء جميع معايير القبول المرتبطة بهذه المهمة.
- المخرجات:
  - A/B/C demo records
  - Signed/recorded acceptance decisions
  - G5 recommendation
- معايير القبول:
  - `AC-093` (REQ-018, REQ-019): For each declared slice, the authorized business authority records ACCEPTED, REJECTED, DEFERRED or NOT_DECIDED for every approved criterion; the independent reviewer separately assesses evidence sufficiency. طريقة التحقق: Review timestamped demo records, criterion-level business decisions and independent review statement as required by SCE-FQS-001 sections 9.3–9.6 and 14. الدليل: Scenario-specific business acceptance minutes, independent slice review and G5 gate decision.
- الاعتماديات: P7-06

## شروط الخروج
- جميع مهام المرحلة (P7-01, P7-02, P7-03, P7-04, P7-05, P7-06, P7-07) مكتملة وفق معايير القبول وأدلتها المباشرة أو مسجلة كـBLOCKED/NOT_ASSESSED بقرار صريح.
