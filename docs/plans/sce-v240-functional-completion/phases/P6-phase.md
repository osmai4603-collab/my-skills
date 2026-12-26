# P6 — تأهيل التنفيذ الوظيفي L2

**الهدف:** اختبار استدعاء المهارات وتطبيقها في مضيفي المحرر ضمن عينة مبررة بالأدلة.

**المتطلبات:** REQ-009, REQ-019, REQ-021, REQ-012, REQ-013, REQ-015, REQ-018

## شروط الدخول
- حزمة baseline ومخرجات المرحلة السابقة متاحة

## المهام
### P6-01 — تحديد عينة تأهيل L2 وفق المخاطر والتغطية
- المشكلة: 87 مهارة موجودة في الجرد وجميعها NOT_ASSESSED؛ تشغيل عشوائي أو عينة صغيرة غير مبررة لا يدعم الاستنتاج.
- الهدف: إعداد مصفوفة عينة شفافة تربط المهارة بالقدرة والحرجية والاعتماديات ومستوى التغطية.
- المالك: `quality-engineer`؛ الحجم: `M`؛ المخاطر: RISK-005
- المخرجات:
  - Risk-based L2 sample plan
  - Per-skill inclusion/defer decision for all 87 entries
  - Critical skill list per scenario and claimed host environment
- معايير القبول:
  - `AC-080`: The selected sample includes every skill used by the chosen scenarios and every critical skill, while every non-selected skill receives an explicit defer rationale; no sample result is generalized to all 87. طريقة التحقق: Cross-check the sample against the skill inventory, scenario needs and SCE-FQS-001 section 8.2. الدليل: Skill-level risk sampling matrix and independent approval of sample scope.
- الاعتماديات: P3-04
### P6-02 — التحقق العملي من استدعاء المهارات في مضيف مؤهل
- المشكلة: لا تبدأ اختبارات L2 قبل إثبات مسار invocation داخل المضيف المحدد والاحتفاظ بأثره الخام.
- الهدف: إجراء smoke test blind discovery and invocation في كل بيئة؛ وتحديد PASS أو BLOCKED على مستوى البيئة.
- المالك: `platform-engineer / quality-engineer`؛ الحجم: `L`؛ المخاطر: RISK-001, RISK-007
- المخرجات:
  - VS Code invocation proof
  - Antigravity invocation proof
  - Environment qualification decision
- معايير القبول:
  - `AC-081`: Each claimed environment has an exact environment record and an actual invocation proof; if either editor cannot meet the required host workflow, that environment remains BLOCKED/NOT_ASSESSED and is excluded from claims. طريقة التحقق: Execute the SCE-FQS-001 host/environment prerequisites and L2-01/L2-02 checks in the actual editor session. الدليل: Environment inventory, raw transcript/session metadata, invocation proof and environment gate decision.
- الاعتماديات: P4-04, P6-01
### P6-03 — تنفيذ عينة L2 داخل VS Code
- المشكلة: تأهيل L2 السابق حُجب في ENV-01؛ يجب تشغيل تجربة جديدة نظيفة دون كشف أسماء المهارات في اختبار الاكتشاف.
- الهدف: تنفيذ العينة المعتمدة داخل إصدار VS Code ووكيل مضيف محددين وجمع دليل كل بعد L2 مطلوب.
- المالك: `quality-engineer / skill owners`؛ الحجم: `XL`؛ المخاطر: RISK-001, RISK-005, RISK-006
- المخرجات:
  - VS Code per-skill and per-dimension run records
  - L2-01..L2-14 evidence and results
  - Raw outputs, workspace diffs, verification reports and human intervention logs
- معايير القبول:
  - `AC-082`: In VS Code, all required cases L2-01..L2-14 are assessed for every sampled skill; critical skills are repeated at least twice; every result is linked to a captured session and exact skill/host version. طريقة التحقق: Review per-skill execution matrix against SCE-FQS-001 sections 8.1, 8.3, 8.4 and 8.5; inspect raw evidence and workspace diffs. الدليل: VS Code evidence package, skill qualification matrix, test transcripts and independent reviewer report.
- الاعتماديات: P6-02
### P6-04 — تنفيذ عينة L2 داخل Antigravity
- المشكلة: تأهيل L2 السابق حُجب في ENV-02 ولم يتوفر تفريغ خام للجلسة؛ يجب إنتاج دليل مباشر.
- الهدف: تنفيذ العينة ذاتها أو عينة متكافئة في Antigravity لضمان المقارنة عبر مضيفين.
- المالك: `quality-engineer / skill owners`؛ الحجم: `XL`؛ المخاطر: RISK-001, RISK-005, RISK-007
- المخرجات:
  - Antigravity per-skill and per-dimension run records
  - L2-01..L2-14 evidence and results
  - Raw outputs, workspace diffs, verification reports and human intervention logs
- معايير القبول:
  - `AC-083`: In Antigravity, all required cases L2-01..L2-14 are assessed for every sampled skill; critical skills are repeated at least twice; every result is linked to a captured session and exact skill/host version. طريقة التحقق: Review per-skill execution matrix against SCE-FQS-001 sections 8.1, 8.3, 8.4 and 8.5; inspect raw evidence and workspace diffs. الدليل: Antigravity evidence package, skill qualification matrix, test transcripts and independent reviewer report.
- الاعتماديات: P6-02
### P6-05 — تحليل نتائج L2 وتقرير التغطية والقرار
- المشكلة: قد تظهر حالات blocker أو نجاح جزئي أو اختلافات بين المضيفين؛ يجب منع تعميمات غير مدعومة.
- الهدف: إصدار تقرير يحدد نطاق L2 المؤهل فعلياً، المهارات المختبرة، المؤجلة، والفجوات، وقرار التوسعة.
- المالك: `quality-engineer`؛ الحجم: `L`؛ المخاطر: RISK-001, RISK-005
- المخرجات:
  - L2 consolidated report
  - Skill qualification matrix update proposal
  - G4 decision package
- معايير القبول:
  - `AC-084`: The L2 decision is made per skill, dimension, host environment and scenario; only critical skills with passing mandatory tests may support a successful scenario claim, and all others remain explicit limitations. طريقة التحقق: Compare consolidated skill matrix and host results with SCE-FQS-001 section 8.5 and gate rules. الدليل: L2 consolidated report, QD-06-compatible skill matrix, independent G4 recommendation and QA decision.
- الاعتماديات: P6-03, P6-04

## شروط الخروج
- جميع مهام المرحلة مكتملة وفق AC وأدلتها أو تم تسجيل blocker/limitation بقرار صريح؛ لا تحول NOT_ASSESSED إلى PASS.
