# P1 — بوابة الدخول: التحقق من P3/P4/P5-01 وصلاحيات الموارد والمضيف

**الهدف:** التحقق من اكتمال متطلبات `P3` و`P4` و`P5-01`، وتثبيت صلاحيات القراءة على أصول خط الأساس والمراجع المعزولة، ومنح والتحقق من صلاحيات القراءة والكتابة للمورد وبيئة المضيف على مساحات العمل المخصصة قبل بدء `P5-02`.

**المتطلبات المغطاة:** `REQ-001`, `REQ-002`, `REQ-003`, `REQ-005`
**الاعتماديات:** لا توجد (بداية الخطة المستقلة)  
**الموجة:** `WAVE-001` (`SINGLE`)  
**روابط:** [الفهرس](../README.md) · [المرحلة التالية: P2](./P2-p5-02-live-l1-portfolio.md)

## شروط الدخول

- توفر سجلات حالة `P3` و`P4` و`P5-01` في الخطة الأم `PLAN-SCE-V240-FUNCTIONAL-COMPLETION`.
- توفر مسارات `/home/osm/sce-v240-fq-001-baseline/` و`/home/osm/sce-v240-fq-001-evidence-vault/` و`working-copy/l1-runs/`.

## المهام

### P1-01 — التحقق من جاهزية P3/P4/P5-01 ومنح صلاحيات القراءة والكتابة للمورد والمضيف

- **المشكلة:** لا يجوز بدء التشغيل الحي `P5-02` قبل التحقق من ثبات مخرجات `P3` و`P4` و`P5-01`، ومنع أي كتابة في خط الأساس المجمد، والتحقق من صلاحيات القراءة والكتابة الفعلية للمورد وبيئة المضيف.
- **الهدف:** إصدار بطاقة جاهزية دخول موثقة تثبت حالة `P3=DONE` و`P4=DONE` و`P5-01=DONE`، وتتحقق من صلاحيات القراءة والكتابة لمساحة التشغيل وبيئة المضيف، وتؤمن عزل ملفات `expected_observations_reviewer_only.md`.
- **المالك:** `platform-owner`
- **الحجم:** `S` (`0.25–0.5 days`, ثقة `HIGH`)
- **المخاطر:** `RISK-001`
- **المسارات المملوكة:**
  - `working-copy/l1-runs/entry-gate-verification.md`
  - `working-copy/l1-runs/raw-sessions/`
- **المدخلات:**
  - `docs/plans/sce-v240-functional-completion/evidence/P3-execution-status.md`
  - `docs/plans/sce-v240-functional-completion/evidence/P4-execution-status.md`
  - `docs/plans/sce-v240-functional-completion/evidence/P5-execution-status.md`
  - `working-copy/l1-runs/fixtures/portfolio.json`
  - `working-copy/l1-runs/fixtures/l1-test-matrix.md`
  - `/home/osm/sce-v240-fq-001-baseline/fixtures-read-only/`
  - `/home/osm/sce-v240-fq-001-evidence-vault/scenario-b-inventory/`
- **المتطلبات المسبقة:** اعتماد مالك المشروع لخطة `PLAN-SCE-V240-P5-L1-LIVE-EXECUTION` (`PG8`).
- **المستبعدات:** تعديل `baseline-read-only/` أو `fixtures-read-only/`، أو كشف `expected_observations_reviewer_only.md` للوكيل المنفذ، أو تنفيذ أي اختبار `L1` قبل اجتياز البوابة.
- **خطوات التنفيذ:**
  1. فحص حالة `P3` (`DONE`) و`P4` (`DONE` مع إثبات `ENV-02 Antigravity 2.43.1` snap rev `102` في الجلسة `51cc6e6a-8083-4b15-99b8-0b4ba29b7b48`) و`P5-01` (`DONE` تصميم محفظة `A/B/C/D` و`L1-01..12` و`NEG-01..07`).
  2. التحقق من صلاحيات القراءة على `/home/osm/sce-v240-fq-001-baseline/fixtures-read-only/` (`scenario-a-backend`, `scenario-b-full-stack`, `scenario-c-brownfield`) وبقاء `baseline-read-only/` للقراءة فقط (`0555`).
  3. التحقق من عزل `/home/osm/sce-v240-fq-001-evidence-vault/scenario-b-inventory/expected_observations_reviewer_only.md` (`0400`) وعدم نسخه إلى أي مسار مرئي للمنفذ.
  4. التحقق من صلاحيات القراءة والكتابة للمورد وبيئة المضيف (`run_command`, `read_file`, `write_file`, `edit_file`) على `working-copy/l1-runs/outputs/` و`working-copy/l1-runs/scorecards/` و`working-copy/l1-runs/negative-cases/` و`working-copy/l1-runs/raw-sessions/` و`/home/osm/sce-v240-fq-001-baseline/working-runs/p5/` عبر اختبار كتابة وحذف آمن في مجلد التشغيل.
  5. توثيق أسماء الجلسات ومعرّفات المضيف والإصدارات وبصمة `SKILL.md` في `working-copy/l1-runs/entry-gate-verification.md`.
- **شرط الإتمام:** توقيع سجل الجاهزية `entry-gate-verification.md` واجتياز `AC-001` و`AC-002` و`AC-003`.
- **بوابة التوقف:** إذا فشل التحقق من `P3/P4/P5-01` أو تعذرت صلاحية القراءة/الكتابة على مسار المخرجات أو انكشف ملف المراجع السري، تتوقف الخطة فوراً بحالة `BLOCKED`.
- **معايير القبول:**
  - `AC-001` (`REQ-001`): التحقق الموثق من أن `P3` و`P4` و`P5-01` مكتملة وأن بصمة `SKILL.md` (`921cfa5b74ce21b11b94f8ede43961e67f9577f3ecb177eb231f81fdef868637`) وإصدار المضيف `ENV-02` (`Antigravity 2.43.1`, snap `102`, `Gemini Hydrogen (Medium)`) مثبتة قبل التشغيل.
  - `AC-002` (`REQ-002`): إثبات صلاحيات القراءة والكتابة الفعلية للمورد وبيئة المضيف على `working-copy/l1-runs/` (ومساحات `outputs/`, `scorecards/`, `negative-cases/`, `raw-sessions/`) مع بقاء `baseline-read-only/` و`fixtures-read-only/` محمية للقراءة فقط.
  - `AC-003` (`REQ-003`): إثبات عزل `expected_observations_reviewer_only.md` في `/home/osm/sce-v240-fq-001-evidence-vault/scenario-b-inventory/` و`fixtures-read-only/` عن مساحة الوكيل المنفذ.

### P1-02 — تجربة ENV-01 معزولة لـ L1-01-A وإثبات قابلية توثيق التشغيل

- **الحالة الحالية:** `BLOCKED` — انظر [تقرير الفحص المسبق](../evidence/ARD-P1-02-env01-pilot.md)؛ لم يُنفذ اختبار L1 فعلي.
- **المشكلة:** آلية استدعاء المهارة في VS Code معروفة، لكن لا يوجد دليل من تشغيل هذه الخطة يثبت التقاط معرّف النموذج وtranscript أصلي ومخرج خام قابل للربط.
- **الهدف:** تنفيذ تجربة واحدة معزولة لـ`L1-01-A` عبر VS Code `1.144.0` وCopilot SDK، والتحقق من حفظ كامل بيانات التتبع المطلوبة قبل السماح بـ`P2-01`.
- **المالك:** `platform-owner`
- **الحجم:** `S` (`0.25–0.5 days`, ثقة `LOW` لعدم التحقق من قابلية استخراج metadata)
- **المخاطر:** `RISK-002`, `RISK-003`
- **المسارات المملوكة:**
  - `working-copy/l1-runs/raw-sessions/p5-02-env01-pilot/`
  - `docs/plans/sce-v240-p5-l1-live-execution/evidence/ARD-P1-02-env01-pilot.md`
- **المدخلات:** `working-copy/l1-runs/fixtures/portfolio.json`، مدخل السيناريو A للقراءة فقط، ومصفوفة الاختبارات.
- **المتطلبات المسبقة:** اجتياز `P1-01` ووجود جلسة ENV-01 معزولة يمكنها تسجيل معرّف النموذج وtranscript الخام.
- **المستبعدات:** عدم تعديل السجلات الرسمية أو بطاقات التقييم؛ عدم احتساب التجربة ضمن الـ48؛ عدم فتح ملفات المراجع السرية؛ عدم استخدام `ENV-02` كبديل.
- **خطوات التنفيذ:**
  1. تسجيل إصدار VS Code والـcommit والوكيل ومعرّف الجلسة ومعرّف النموذج الفعلي.
  2. استدعاء المهارة استدعاءً أصلياً داخل الجلسة المعزولة لتنفيذ `L1-01-A` فقط.
  3. حفظ transcript خام ومخرج الاختبار مع روابط قابلة للحل من سجل الجلسة إلى المخرج.
  4. تحقق مستقل من اكتمال الأدلة وعدم الكتابة إلى المسارات الرسمية؛ أوقف التجربة إذا تعذر استخراج أي حقل إلزامي.
- **شرط الإتمام:** تحقق `AC-011` بالأدلة الخام؛ وإلا تبقى المهمة `BLOCKED` ولا يبدأ `P2-01`.
- **معيار القبول:**
  - `AC-011` (`REQ-005`): تحتوي التجربة الواحدة على استدعاء ENV-01 أصلي، و`session_id` وtranscript خام ومخرج `L1-01-A` قابل للربط، وإصدار المضيف ومعرّف النموذج؛ وتبقى جميع النتائج الرسمية دون تغيير.

## شروط الخروج

- اجتياز `P1-01` و`P1-02` وتوفر دليل الدخول ونجاح تجربة ENV-01؛ إذا كانت تجربة ENV-01 `BLOCKED` فلا يبدأ `P2-01`.
