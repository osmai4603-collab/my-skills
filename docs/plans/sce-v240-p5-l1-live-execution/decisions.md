# القرارات والافتراضات والأسئلة المفتوحة — خطة P5 المستقلة

## 1. القرارات المعتمدة

### DEC-001 — ENTRY_BASELINE_AND_START_POINT

تُعامل مخرجات `P3` و`P4` و`P5-01` (التصميم الثابت لمحفظة `L1` في `working-copy/l1-runs/fixtures/`) كمدخلات مكتملة ومثبتة، وتبدأ هذه الخطة التنفيذية المستقلة فعلياً من `P5-02` بعد اجتياز بوابة الدخول `P1-01`، تليها `P5-03` بالتسلسل ثم `P5-04` في موجة مستقلة.

- **الأساس:** طلب المستخدم وإثبات `P3-execution-status.md` و`P4-execution-status.md` و`P5-execution-status.md`.

### DEC-002 — HOST_AND_VERSION_PINNING

تُثبت بيئات الاستدعاء المرجعية بالنسخ المرصودة فعلياً:

- `ENV-02` (Antigravity): الإصدار `2.43.1` (snap revision `102`)، النموذج `Gemini Hydrogen (Medium)`، نظام التشغيل Linux `7.2.6-76070206-generic` x86_64، Git `2.43.0`، مع مرجع الجلسة المثبتة `51cc6e6a-8083-4b15-99b8-0b4ba29b7b48` وبصمة `SKILL.md` (`921cfa5b74ce21b11b94f8ede43961e67f9577f3ecb177eb231f81fdef868637`).
- `ENV-01` (VS Code): الإصدار `1.144.0` (commit `2c33b50b16c472efe58357d1d2a8a5414bc23fbf`, x64) عبر Copilot SDK (معرّف النموذج والجلسة يُلتقطان آلياً لكل تشغيل أو يبقيان `UNKNOWN` وتُعلّق `ENV-01` كـ`BLOCKED` إذا غاب الاستدعاء الأصلي).

### DEC-003 — CONFIDENTIAL_REVIEWER_ISOLATION

يظل الملف `/home/osm/sce-v240-fq-001-evidence-vault/scenario-b-inventory/expected_observations_reviewer_only.md` وملفات `expected_observations_reviewer_only.md` في `fixtures-read-only/` محجوبة تماماً عن الوكيل المنفذ أثناء `P5-02` و`P5-03`، وتُتاح فقط لـ`independent-reviewer` في `P5-04`.

### DEC-004 — SEQUENTIAL_WAVES_AND_STOP_GATES

تُنفذ جميع موجات هذه الخطة بنمط `SINGLE` وفق سياسة `DEC-005` في الخطة الأم، وتُفرض بوابات التوقف عند غياب الاستدعاء أو غياب المخرج الخام أو غياب المراجع المستقل.

### DEC-005 — CHANGE_REQUEST_LINKAGE_NO_PREMATURE_DONE

ترتبط هذه الخطة بالخطة الأم `PLAN-SCE-V240-FUNCTIONAL-COMPLETION` عبر طلب تغيير موثق (`CR-001`)، ويُحظر تغيير حالة المرحلة `P5` في الخطة الأم إلى `DONE` قبل اكتمال `P5-02` و`P5-03` و`P5-04` بأدلة حية وتوقيع المراجع المستقل.

### DEC-006 — HOST_EXECUTION_SCOPE_ENV02_PRIMARY

تُنفذ اختبارات `P5-02` و`P5-03` حياً على `ENV-02` (`Antigravity 2.43.1`, snap `102`, `Gemini Hydrogen (Medium)`)، وتُسجل `ENV-01` (`VS Code 1.144.0`) بحالة `BLOCKED` ما لم يتوفر لها استدعاء أصلي قابل للتدقيق.
- **الأساس:** قرار مالك المشروع بتاريخ `2026-12-27`.

### DEC-007 — INDEPENDENT_REVIEWER_ISOLATION_AND_OWNER_SIGNOFF

يتولى مراجعة `P5-04` (`P4-01`) وكيل/جلسة مراجع مستقل معزولة تماماً عن جلسة التنفيذ، مع توقيع نهائي من مالك المشروع قبل إغلاق بوابة `L1`.
- **الأساس:** قرار مالك المشروع بتاريخ `2026-12-27`.

## 2. الافتراضات

### ASM-001

تتوفر صلاحية القراءة على `/home/osm/sce-v240-fq-001-baseline/fixtures-read-only/` و`/home/osm/sce-v240-fq-001-evidence-vault/` (للمراجع فقط) وصلاحية القراءة والكتابة على `working-copy/l1-runs/` و`/home/osm/sce-v240-fq-001-baseline/working-runs/p5/` عند تنفيذ `P1-01`.

- **الأثر إن لم يصح:** تتوقف الخطة عند `P1-01` بحالة `BLOCKED`.

### ASM-002

يمتلك المضيف `ENV-02` (`Antigravity 2.43.1`) قدرة تشغيل جلسات جديدة معزولة وحفظ تفريغ `transcript.jsonl` ومسارات المخرجات الخامة لكل سيناريو وحالة سلبية.

- **الأثر إن لم يصح:** تتوقف `P2-01` أو `P3-01` بحالة `BLOCKED` وفق بوابة التوقف.

## 3. الأسئلة المفتوحة

| المعرّف | السؤال | المالك | محفز الحسم | الحالة |
|---|---|---|---|---|
| OPEN-001 | هل يعتمد مالك المشروع خط أساس هذه الخطة المستقلة (`PG8`) لتشغيل `P5-02`..`P5-04` عبر `ENV-02` (و`ENV-01` إن أتيح استدعاؤها)؟ | Project owner | قبل ترقية الخطة إلى `BASELINED` وبدء `P2-01` | RESOLVED (2026-12-27: اعتمد المالك خط الأساس، والتنفيذ على `ENV-02` مع `ENV-01 = BLOCKED` إن غاب الاستدعاء الأصلي، ومراجع مستقل معزول + توقيع المالك في `P5-04`) |
