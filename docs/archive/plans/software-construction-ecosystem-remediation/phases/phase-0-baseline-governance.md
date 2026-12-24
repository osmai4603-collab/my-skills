# المرحلة 0 (`P0`): تثبيت خط الأساس وإزالة موانع الاعتماد والحوكمة

- **الهدف:** إصلاح تناقضات الإصدار والمعمارية وحزمة `software-levels` وتثبيت الأدوار المستقلة وحسم نطاق Pilot قبل أي توسع.
- **المتطلبات المغطاة:** `REQ-001`, `REQ-002`, `REQ-003`, `REQ-004`, `REQ-005`, `REQ-006`, `REQ-007`
- **شروط الدخول:** توفر مستودع `software-construction-ecosystem` وتقرير التدقيق المرجعي.
- **شروط الخروج:** اتساق `VERSION/CHANGELOG/IMPLEMENTATION_STATUS/MANIFEST`، إزالة تكرار `ADR-SCE-006`، تصحيح رسم DAG، اجتياز `software-levels` لفحص الروابط، توثيق قرار `Transformation/Migration` وتعيين الأدوار المستقلة.

---

## المهام

### `P0-01` — توحيد بيانات الإصدار وإعادة توليد `MANIFEST.sha256`

- **المشكلة/الفجوة:** تضارب الإصدار بين `README.md`/`VERSION` (`0.6.1`) و`CHANGELOG.md`/`IMPLEMENTATION_STATUS.md` (`0.6.0`)، وعدم تطابق بصمة `CHANGELOG.md` في `MANIFEST.sha256` (`INT-06`, `INT-07`, `INT-08`).
- **المتطلبات:** `REQ-001`, `REQ-002`
- **المخرجات المتوقعة:**
  - `software-construction-ecosystem/CHANGELOG.md` (إدخال `0.6.1` مع scope/risks/evidence لـDME `v0.2.0`)
  - `software-construction-ecosystem/docs/IMPLEMENTATION_STATUS.md`
  - `software-construction-ecosystem/MANIFEST.sha256`
- **خطوات التنفيذ:**
  1. مراجعة الفروقات بين `0.6.0` و`0.6.1` وإضافة سجل `0.6.1` في `CHANGELOG.md`.
  2. تحديث `docs/IMPLEMENTATION_STATUS.md` وتقارير QA المرتبطة لتعكس `0.6.1`.
  3. إعادة توليد `MANIFEST.sha256` والتحقق منه عبر `sha256sum -c MANIFEST.sha256`.
- **معايير القبول:**
  - `AC-001`: تطابق رقم الإصدار `0.6.1` ونطاق `Domain Modeling v0.2.0` في جميع ملفات الإصدار.
  - `AC-002`: نجاح `sha256sum -c MANIFEST.sha256` بنسبة `100%`.
- **المالك/الدور:** `Release Owner` | **التوازي:** `PARALLEL_CANDIDATE` (`WAVE-001`)

### `P0-02` — إصلاح ADR المكرر ورسم المعمارية (`Orchestrator` و`Security`)

- **المشكلة/الفجوة:** وجود عنوانين مكررين لمعرف `ADR-SCE-006` في `ARCHITECTURE_DECISIONS.md` (`INT-03`)، ووضع `OBS --> ORCH` في نهاية DAG وتمثيل `SEC` متصلاً بـ`BE`/`FE` فقط (`INT-04`, `INT-05`).
- **المتطلبات:** `REQ-003`, `REQ-004`
- **المخرجات المتوقعة:**
  - `software-construction-ecosystem/architecture/ARCHITECTURE_DECISIONS.md`
  - `software-construction-ecosystem/architecture/SOFTWARE_CONSTRUCTION_SKILLS_ARCHITECTURE.md`
- **خطوات التنفيذ:**
  1. إعادة ترقيم `ADR-SCE-006` الثاني إلى رقم فريد وتحديث كافة الإحالات إليه في المستودع.
  2. إعادة رسم مخطط Mermaid في `SOFTWARE_CONSTRUCTION_SKILLS_ARCHITECTURE.md` لإظهار `Orchestrator` كطبقة تحكم فوق DAG و`Security` كمسؤولية عابرة للمراحل.
- **معايير القبول:**
  - `AC-003`: خلو `ARCHITECTURE_DECISIONS.md` من أي معرف ADR مكرر.
  - `AC-004`: إظهار `Orchestrator` كطبقة إشراف فوق DAG و`Security` كضابط عابر للمراحل.
- **المالك/الدور:** `Standard Owner / Architect` | **التوازي:** `PARALLEL_CANDIDATE` (`WAVE-001`)

### `P0-03` — إصلاح روابط حزمة `software-levels` المضمنة

- **المشكلة/الفجوة:** مدقق المنظومة يسجل `9` أخطاء `BROKEN_LINK` داخل `integration/software-levels/` (`README.md`, `EXECUTION_PLAN.md`, `SHARED_CONTRACTS.md`) (`INT-10`).
- **المتطلبات:** `REQ-005`
- **المخرجات المتوقعة:**
  - `software-construction-ecosystem/integration/software-levels/README.md`
  - `software-construction-ecosystem/integration/software-levels/EXECUTION_PLAN.md`
  - `software-construction-ecosystem/integration/software-levels/SHARED_CONTRACTS.md`
- **خطوات التنفيذ:**
  1. حصر المراجع الـ9 المكسورة في `integration/software-levels/`.
  2. تضمين الملفات المرجعية المطلوبة أو تحديث الإحالات لتشير إلى مسارات صحيحة ومكتفية ذاتياً داخل الحزمة.
  3. تشغيل `python3 validation/validate_ecosystem.py` للتحقق من اختفاء أخطاء `BROKEN_LINK`.
- **معايير القبول:**
  - `AC-005`: صفر أخطاء `BROKEN_LINK` في `integration/software-levels/` عند تشغيل `validate_ecosystem.py`.
- **المالك/الدور:** `Integration Owner` | **التوازي:** `PARALLEL_CANDIDATE` (`WAVE-001`)

### `P0-04` — حسم `Transformation/Migration` وتعيين السلطات المستقلة

- **المشكلة/الفجوة:** توقف قبول Pilot بسبب غياب مرشح `Transformation/Migration` (`INT-11`)، ووجود تعارض مصالح في سجل الاستثناءات وغياب المراجعين المستقلين (`INT-01`).
- **المتطلبات:** `REQ-006`, `REQ-007`
- **المخرجات المتوقعة:**
  - `software-construction-ecosystem/governance/PILOT-ACCEPTANCE-REPORT.md`
  - `software-construction-ecosystem/governance/EXCEPTIONS-REGISTER.md`
  - `software-construction-ecosystem/governance/GOVERNANCE-DECISIONS-SKL-STD-001-v1.2.0.md`
- **خطوات التنفيذ:**
  1. حسم `OPEN-001`: إما إضافة مهارة مرشحة لـ`Transformation/Migration` أو تعديل نطاق Pilot رسمياً مع تحديد حدود المسؤولية بين `Data/Backend/Platform`.
  2. حسم `OPEN-002`: تعيين وتكليف الأدوار المستقلة (`Technical Reviewer`, `Independent Evaluator`, `Security Reviewer`, `Release Approver`) دون أي `self-approval`.
- **معايير القبول:**
  - `AC-006`: قرار موثق وموقع يحسم `Transformation/Migration`.
  - `AC-007`: جدول تعيينات وتفويضات خالٍ من تضارب المصالح.
- **المالك/الدور:** `Governance Owner` | **التوازي:** `PARALLEL_CANDIDATE` (`WAVE-001`)
