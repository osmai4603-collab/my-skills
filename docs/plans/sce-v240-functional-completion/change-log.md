# سجل التغييرات

| الإصدار | التاريخ | النوع | الوصف |
|---|---|---|---|
| 1.0.0 | 2026-12-26 | INITIAL_PLAN | بناء أول حزمة تخطيط بعد مراجعة v2.4.0 وحملة SCE-V240-FQ-001 باستخدام execution-plan-engineering-v3.2.0. لم يتم تعديل الحزمة الأصلية. |
| 1.1.0 | 2026-12-27 | AUDIT_REMEDIATION | معالجة ملاحظات التدقيق (EPA-F-001..005): استبدال 82 معيار قبول قالبي بمعايير نوعية، توحيد المالك الفردي وفصل استقلالية المراجعة، تحديد المسارات الفعلية والحدود وشروط الإتمام، وتحديد محفزات حسم الأسئلة المفتوحة. |
| 1.2.0 | 2026-12-27 | BASELINE_APPROVAL | حسم الأسئلة المفتوحة OPEN-001..OPEN-006 بقرارات مالك المشروع، وتحديث بوابة PG8 إلى PASS، وترقية حالة الخطة إلى BASELINED. |

أي تغيير لاحق يجب أن يحافظ على معرفات المتطلبات والمهام والقرارات، وأن يسجل إلغاء/استبدال/تأجيل صريحاً، ويعيد التحقق من DAG والتوازي والتتبع والمخاطر وبوابات PG.

## 2026-12-27 — P5 partial execution
- P5-01: static portfolio and fixtures completed.
- P5-02/P5-03: structured static artifacts created; verification remains pending live or auditable execution.
- P5-04: blocked because independent authorized reviewer evidence was not available.
- P5 phase remains BLOCKED/PENDING_ACCEPTANCE; no live L1 PASS or P6/P7/P8 unblocking is claimed.

## CR-001 (2026-12-27) — ربط الخطة المستقلة لتنفيذ المرحلة P5 (`PLAN-SCE-V240-P5-L1-LIVE-EXECUTION`)
- **السبب:** تفادي تنفيذ المرحلة P5 كعمل غير موثق داخل الخطة الأم، ونقل التنفيذ الحي لـ`P5-02` و`P5-03` والمراجعة المستقلة `P5-04` إلى خطة مستقلة في [خطة تنفيذ P5 المستقلة](../sce-v240-p5-l1-live-execution/README.md) (`1.0.0`).
- **الأثر على الخطة الأم:** تبقى حالة المرحلة `P5` ومهام `P5-02` و`P5-03` و`P5-04` غير محولة إلى `DONE` (`IMPLEMENTED_PENDING_VERIFICATION` / `BLOCKED`) إلى حين اكتمال التنفيذ الحي في الخطة المستقلة وتوقيع بوابة `P5-04` المستقلة.
- **المهام/المراحل المتأثرة:** `P5` (`P5-02`, `P5-03`, `P5-04`)، وتظل `P6`/`P7`/`P8` محجوبة حتى إغلاق بوابة `L1`.
