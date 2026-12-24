# المرحلة 3 (`P3`): ترقية طبقة التحقق الدلالي والاختبارات الآلية

- **الهدف:** الانتقال من مجرد فحص وجود الملفات والروابط إلى مدقق دلالي متعدد المستويات (`Package`, `Rule`, `Profile`, `Contract`, `Evidence`, `Release Integrity`)، وتحويل سيناريوهات القبول إلى اختبارات قابلة للتشغيل الآلي.
- **المتطلبات المغطاة:** `REQ-018`, `REQ-019`, `REQ-020`
- **الاعتماديات:** تعتمد على `P1-05` و`P2-06`.

---

## المهام

### `P3-01` — ترقية `validate_ecosystem.py` إلى مدقق دلالي متعدد المستويات

- **المتطلبات:** `REQ-018`
- **الاعتماديات:** `P1-05` (`CONTRACT`), `P2-06` (`TECHNICAL`)
- **المخرجات المتوقعة:** `software-construction-ecosystem/validation/validate_ecosystem.py`
- **خطوات التنفيذ:**
  1. توسيع فحص `Package Validator` ليشمل المهارات الـ14 كافة دون استثناء المهارات التجريبية سابقاً.
  2. إضافة `Rule Validator` للتحقق من فرادة ID، الإصدار، النوع، الانطباق، المصدر، الدليل، وطريقة التحقق.
  3. إضافة `Profile Validator` للتحقق من تطابق جميع `Profiles` مع `context-profile.schema.json`.
  4. إضافة `Evidence & Release Integrity Validator` لفحص التطابق بين `VERSION`, `CHANGELOG`, `MANIFEST`, والروابط.
- **معايير القبول:** `AC-018`.
- **المالك:** `Integration Owner / QE Owner` | **الموجة:** `WAVE-009` (`PARALLEL_CANDIDATE`)

### `P3-02` — ربط `Output Templates` بالعقود المشتركة وبناء `Contract Tests`

- **المتطلبات:** `REQ-019`
- **الاعتماديات:** `P1-05` (`CONTRACT`)
- **المخرجات المتوقعة:**
  - `software-construction-ecosystem/contracts/fixtures/`
  - `software-construction-ecosystem/validation/test_contracts.py`
- **خطوات التنفيذ:**
  1. ربط كل `Output Template` في المهارات الـ14 بمعرف وإصدار عقد مشترك.
  2. إنشاء `Positive/Negative fixtures` لكل عقد، وكتابة `Contract Tests` بين المنتج والمستهلك (`Handoff`, `Evidence`, `Owner`, `Traceability`).
- **معايير القبول:** `AC-019`.
- **المالك:** `Integration Owner` | **الموجة:** `WAVE-009` (`PARALLEL_CANDIDATE`)

### `P3-03` — بناء `Test Runner` موحد وتوفير بيئة `pytest`/`jsonschema`

- **المتطلبات:** `REQ-020`
- **الاعتماديات:** `P2-06` (`TECHNICAL`)
- **المخرجات المتوقعة:**
  - `software-construction-ecosystem/validation/requirements-dev.txt`
  - `software-construction-ecosystem/validation/test_runner.py`
- **خطوات التنفيذ:**
  1. تثبيت `pytest` و`jsonschema` في بيئة افتراضية معزولة وتوثيقها في `requirements-dev.txt`.
  2. بناء `Test Runner` يحوّل سيناريوهات القبول المعربة في `skills/*/tests/` إلى حالات اختبار قابلة للتشغيل الآلي والتكرار.
- **معايير القبول:** `AC-020`.
- **المالك:** `QE Owner` | **الموجة:** `WAVE-009` (`PARALLEL_CANDIDATE`)
