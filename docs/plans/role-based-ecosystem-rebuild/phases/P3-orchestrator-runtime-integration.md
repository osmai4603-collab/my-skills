# المرحلة 3 (`P3`): تكامل محرك التشغيل (`Runtime`) والمدقق الآلي

- **Plan ID:** `PLAN-SCE-ROLE-REBUILD` · **Phase:** `P3` · **Wave:** `WAVE-005`, `WAVE-006`
- **الهدف:** ربط `orchestrator-runtime/` و`validation/validate_ecosystem.py` بهيكلة `roles/` الجديدة وفرض حدود `write_scope` وصلاحية العقود آليًا.
- **المتطلبات المغطاة:** `REQ-012`, `REQ-013`, `REQ-014`.
- **شروط الدخول:** توفر `ROLE.yaml` للأدوار الـ 16 واكتمال `P2-07`.
- **شروط الخروج:** نجاح `go test -race ./...` و`go vet ./...` ونجاح `validate_ecosystem.py` بأخطاء = `0`.

---

## بطاقات المهام

### `P3-01` — تحديث سجل محرك التشغيل (`Runtime Registry`) لدعم الأدوار
- **المشكلة/الفجوة:** سجل Go الحالي (`orchestrator-runtime/config/skill-registry.json`) يقرأ قائمة مسطحة بـ 13 مهارة فقط.
- **الهدف/النتيجة:** إضافة `orchestrator-runtime/config/role-registry.json` وتحديث `orchestrator-runtime/internal/registry/` لدعم `RoleRegistryEntry` وقراءة خصائص الدور الـ 16 (مع بقائها `disabled/draft` افتراضيًا).
- **المتطلبات:** `REQ-012` · **الاعتماديات:** `P2-07` (`CONTRACT`)
- **معيار القبول (`AC-012`):** يحمل المحرك سجل الأدوار الـ 16 ويفشل بأمان عند أي معرف دور غير صالح أو غير مرخص (`go test ./internal/registry/...`).
- **المالك:** `backend-engineer` · **التوازي:** `PARALLEL_CANDIDATE` (`WAVE-005`)

### `P3-02` — فرض عزل `write_scope` ومنع تعارض الكتابة في `Runtime`
- **المشكلة/الفجوة:** يجب أن يترجم المحرك حدود `write_scope` في `ROLE.yaml` إلى قواعد منع تداخل فعلية عند الجدولة المتوازية.
- **الهدف/النتيجة:** تحديث المجدول في `orchestrator-runtime/internal/scheduler/` لفرض `write_scope` وإضافة `write_scope_test.go`.
- **المتطلبات:** `REQ-013` · **الاعتماديات:** `P3-01` (`TECHNICAL`)
- **معيار القبول (`AC-013`):** تمنع اختبارات السباق جدولة دورين بمسارات `write_scope` متقاطعة في نفس الوقت وتنجح `go test -race ./...` و`go vet ./...`.
- **المالك:** `backend-engineer` · **التوازي:** `SEQUENTIAL_REQUIRED` (`WAVE-006`)

### `P3-03` — تحديث مدقق المنظومة (`validate_ecosystem.py`) لهيكلة الأدوار
- **المشكلة/الفجوة:** المدقق الحالي يفحص `skills/` المسطحة ولا يتحقق من `roles/` أو `ROLE.yaml` أو `_index.yaml`.
- **الهدف/النتيجة:** تحديث `validation/validate_ecosystem.py` وإضافة `validation/test_roles_ecosystem.py` للتحقق من وجود 16 دورًا، صلاحية `ROLE.yaml`، الحد الأدنى للمهارات، وجود `SOPs`، وسلامة الروابط.
- **المتطلبات:** `REQ-014` · **الاعتماديات:** `P2-07` (`TECHNICAL`)
- **معيار القبول (`AC-014`):** يعمل `python validation/validate_ecosystem.py` بنجاح مع `TOTAL_ERRORS=0`.
- **المالك:** `quality-engineer` · **التوازي:** `PARALLEL_CANDIDATE` (`WAVE-005`)
