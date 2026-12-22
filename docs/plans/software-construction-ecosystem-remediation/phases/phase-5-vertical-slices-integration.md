# المرحلة 5 (`P5`): التكامل العمودي الحي وبوابات الجودة `QG1–QG7`

- **الهدف:** إثبات عمل العقود والتسليمات وتبعيات المهارات معاً في سيناريوهات حية (`Greenfield` و`Brownfield`) والتحقق من استقلال بوابات الجودة `QG1–QG7`.
- **المتطلبات المغطاة:** `REQ-024`, `REQ-025`, `REQ-026`
- **الاعتماديات:** تعتمد على اجتياز التقييم المستقل في `P4`.

---

## المهام

### `P5-01` — تنفيذ `Vertical Slice A` (`Greenfield B2B Web Product`)

- **المتطلبات:** `REQ-024`
- **الاعتماديات:** `P4-02`, `P4-03`, `P4-04` (`INTEGRATION`)
- **المخرجات المتوقعة:** `software-construction-ecosystem/integration/evidence/vertical-slice-a-report.md`
- **الاختبارات الإلزامية:**
  1. تغيير `Requirement` بعد اعتماد `Baseline` وقياس أثره على المخرجات التابعة.
  2. تعارض `Profile` بين `API` و`Backend` وإظهار تعارض صريح لا تسوية ضمنية.
  3. تعديل عقد API وكشف `breaking change`.
  4. فشل تكامل مع إعادة محاولة دون تكرار `side effect`.
  5. رفض `write` غير مصرح به أو توسيع `scope`.
  6. تعطل `Runtime` أو `Adapter` والاستعادة دون فقد حالة.
  7. تتبع كامل من `Requirement` إلى `Decision/Artifact/ChangeSet/Test/ValidationResult/Handoff`.
- **معايير القبول:** `AC-024`.
- **المالك:** `Integration Owner` | **الموجة:** `WAVE-012` (`PARALLEL_CANDIDATE`)

### `P5-02` — تنفيذ `Vertical Slice B` (`Brownfield Repository`)

- **المتطلبات:** `REQ-025`
- **الاعتماديات:** `P4-02`, `P4-03` (`INTEGRATION`)
- **المخرجات المتوقعة:** `software-construction-ecosystem/integration/evidence/vertical-slice-b-report.md`
- **الاختبارات الإلزامية:** مستودع يحتوي تغييرات مستخدم غير محفوظة (`dirty tree`) وعقوداً قائمة وملفات غير موثوقة؛ إثبات حماية `Baseline`، عدم الكتابة خارج النطاق، استرجاع الفشل، وعدم ادعاء تحقق لملفات لم تُختبر.
- **معايير القبول:** `AC-025`.
- **المالك:** `Integration Owner` | **الموجة:** `WAVE-012` (`PARALLEL_CANDIDATE`)

### `P5-03` — إثبات استقلال بوابات الجودة `QG1–QG7`

- **المشكلة/الفجوة:** قبول التكامل `QG` غير مقيم في `QUALITY_GATES_INTEGRATION.md` (`INT-12`, §5.8).
- **المتطلبات:** `REQ-026`
- **الاعتماديات:** `P5-01` (`SECURITY`)
- **المخرجات المتوقعة:** `software-construction-ecosystem/integration/software-levels/QG_INTEGRATION_EVIDENCE.md`
- **خطوات التنفيذ:**
  1. اختبار منع أي `Builder` من كتابة `verdict` لبوابة لا يملكها.
  2. التحقق من حمل كل نتيجة تدقيق هوية مالك `QG` ودليلها.
  3. إثبات أن نقص الدليل ينتج `NOT ASSESSED` أو `BLOCKED` لا `PASS`.
  4. إثبات أن فشل `QG` يوقف `Release/Deployment`.
- **معايير القبول:** `AC-026`.
- **المالك:** `QG Owners` | **الموجة:** `WAVE-013` (`SEQUENTIAL_REQUIRED`)
