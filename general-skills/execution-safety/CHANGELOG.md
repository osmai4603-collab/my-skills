# CHANGELOG — `execution-safety`

جميع التغييرات الجوهرية في هذه المهارة تُسجل هنا وفق سياسة Semantic Versioning (`SemVer`).

## [5.0.0] — 2027-01-01 (Standards Alignment Update)

### Added
- تطبيق مواصفة الفصل `SCE-SKL-SEP-001 v1.0.0` (`packaging/file-classification.yaml`, `packaging/runtime-allowlist.yaml`, `packaging/package-contract.schema.json`, `development/build/`, `development/validation/`, `development/tests/`).
- إضافة عقد وسياسة حلّ السياقات `contracts/profile-resolution.schema.json` و`references/profile-resolution-policy.md` (`SKL-STD-001 §34` / الملحق J).
- إضافة سجل دورة حياة المراجع `references/reference-lifecycle.md` (`SKL-STD-001 §10.5 & §37`).
- إضافة خطة التقييم والمعايرة `development/evaluation/evaluation-plan.md` (`SKL-STD-001 §36` / الملحق K).
- إضافة ملفات تعريف الحزمة: `VERSION`, `README.md`, `CHANGELOG.md`.
- توثيق الكلمات المعيارية (`MUST / MUST NOT / SHOULD / SHOULD NOT / MAY`) ومصفوفة تحميل المراجع وحالة التأهيل المنفصلة في `SKILL.md`.

### Fixed
- تصحيح الإحالة المحلية لـ `execution-record.schema.json` إلى `contracts/schemas/execution-record.schema.json` بدل المسار النسبي القديم العابر للمهارات.
- تصحيح الإشارة إلى `validation/run_behavioral_qualification.py` غير الموجود داخل الحزمة المستقلة لهذه المهارة.

### Status
- حالة الإصدار: `DRAFT_NOT_QUALIFIED` — لم تُستكمل حملة التأهيل المستقلة على مضيفين فعليين (`Q4`) أو قرار الاعتماد النهائي.
