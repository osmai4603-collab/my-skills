# المرحلة 4 (`P4`): التحقق الرأسي الشامل عبر السيناريوهات التشغيلية الثلاثة

- **Plan ID:** `PLAN-SCE-ROLE-REBUILD` · **Phase:** `P4` · **Wave:** `WAVE-007`, `WAVE-008`
- **الهدف:** اختبار تكامل الأدوار الـ 16 عبر محاكاة ثلاثية: البناء الجديد (`Greenfield`)، التعديل على نظام قائم (`Brownfield`)، وتطوير الميزات (`Feature Evolution`)، والتحقق من استقلالية `QG-1..QG-7`.
- **المتطلبات المغطاة:** `REQ-015`, `REQ-016`, `REQ-017`.
- **شروط الدخول:** جاهزية الأدوار الـ 16 ونجاح اختبارات `Runtime` والمدقق الآلي في `P3`.
- **شروط الخروج:** نجاح اختبارات العقود والتسليمات في السيناريوهات الثلاثة، وإثبات عدم إصدار أي دور بناء لحكم `QG`.

---

## بطاقات المهام

### `P4-01` — اختبار المحاكاة الرأسية لمسار البناء الجديد (`Greenfield Vertical Slice`)

- **الهدف/النتيجة:** تنفيذ تجربة محاكاة كاملة في `tests/vertical-slices/greenfield-fixtures/` من `ProductBrief@1.0.0` حتى `ImplementationArtifact` و`ValidationResult` وتوثيقها في `tests/vertical-slices/greenfield-slice-report.md`.
- **المتطلبات:** `REQ-015` · **الاعتماديات:** `P3-02`, `P3-03` (`INTEGRATION`)
- **معيار القبول (`AC-015`):** تمر جميع العقود المنتجة عبر السلسلة بالتحقق من JSON Schema مع توثيق كل `Handoff` بحالة `ACCEPTED`.
- **المالك:** `quality-engineer` · **التوازي:** `PARALLEL_CANDIDATE` (`WAVE-007`)

### `P4-02` — اختبار المحاكاة الرأسية لمساري التعديل (`Brownfield`) وتطوير الميزات (`Evolution`)

- **الهدف/النتيجة:** تنفيذ محاكاة `Brownfield` (اختبار رفض التعديل عند غياب `Workspace Baseline` واختبار خطة `Rollback`) ومحاكاة `Feature Evolution` (التوافق الخلفي `Backward Compatibility` والدفعات الصغيرة) في `tests/vertical-slices/brownfield-evolution-report.md`.
- **المتطلبات:** `REQ-016` · **الاعتماديات:** `P3-02`, `P3-03` (`INTEGRATION`)
- **معيار القبول (`AC-016`):** يثبت الاختبار رفض التعديل بدون Baseline ونجاح خطة التراجع والتوافق الخلفي.
- **المالك:** `migration-evolution-engineer` · **التوازي:** `PARALLEL_CANDIDATE` (`WAVE-007`)

### `P4-03` — التحقق من استقلالية بوابات الجودة السبع (`QG-1..QG-7`)

- **الهدف/النتيجة:** مطابقة مخرجات الأدلة في `P4-01` و`P4-02` مع متطلبات التوجيه في `SKILL_OWNERSHIP_AND_BOUNDARY_MATRIX.md` وتوثيق النتيجة في `tests/vertical-slices/qg-independence-audit.md`.
- **المتطلبات:** `REQ-017` · **الاعتماديات:** `P4-01`, `P4-02` (`SECURITY`)
- **معيار القبول (`AC-019`):** تطابق جميع حزم الأدلة متطلبات التوجيه دون أي حكم ذاتي من أدوار البناء أو التنسيق.
- **المالك:** `security-engineer` · **التوازي:** `SEQUENTIAL_REQUIRED` (`WAVE-008`)
