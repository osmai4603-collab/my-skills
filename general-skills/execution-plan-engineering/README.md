# `execution-plan-engineering` (`v5.0.0`)

مهارة مستقلة (`deployment_mode: standalone`) لهندسة الخطط التنفيذية القابلة للتتبع قبل التنفيذ، متوافقة مع `SKL-STD-001 v1.2.0` وتطبق فصل بيئة التشغيل عن التطوير والتأهيل وفق `SCE-SKL-SEP-001 v1.0.0`.

## الهوية السريعة

| الحقل | القيمة |
|---|---|
| Skill ID | `execution-plan-engineering` |
| Version | `5.0.0` |
| Primary Archetype | `Design / Specification` |
| Secondary Archetypes | `Orchestration / Workflow` |
| Governing Standard | `SKL-STD-001@1.2.0` |
| Separation Specification | `SCE-SKL-SEP-001@1.0.0` |
| Contract Registry | `shared/CONTRACT-REGISTRY-v5.0.0.json` |
| Release / Qualification State | `DRAFT_NOT_QUALIFIED` (`INTERNAL_TEST_ONLY` للـ Runtime عند البناء المحلي) |

## فصل التشغيل عن التطوير (`SCE-SKL-SEP-001`)

- **Runtime Artifact:** يُبنى آلياً من المصدر عبر `development/build/build_runtime.py` إلى `dist/runtime/` وفق `packaging/file-classification.yaml` و`packaging/runtime-allowlist.yaml`.
- **لا يُعدّل `dist/` يدوياً.** أي تعديل يعود إلى المصدر ثم يُعاد البناء والتحقق.
- **المستبعد من Runtime:** ملفات الاختبار (`validation/test_*.py`), الـFixtures (`validation/fixtures/`), العقود التاريخية (`legacy-contracts/`, `templates/legacy/`, `shared/legacy/`), مشغّل المحاكاة (`validation/run_behavioral_qualification.py`), ومجلدات `packaging/` و`development/`.

## الاستخدام والتحقق (للمطورين)

```bash
# بناء حزمة Runtime الحتمية
python3 development/build/build_runtime.py --check-reproducible

# التحقق من حزمة Runtime (الاكتمال + الاستبعاد + فحص التسرب المنقّح + Smoke Test في بيئة نظيفة)
python3 development/validation/validate_runtime.py

# اختبارات سياسة الفصل والبناء السلبية والإيجابية
python3 -m unittest discover -s development/tests -p 'test_*.py' -v
```

## اعتمادية التشغيل

- `jsonschema>=4.18,<5` لتنفيذ فحص مخططات JSON Schema Draft 2020-12.
- `cryptography>=41,<47` للتحقق التشفيري من التوقيعات والشهادات (`attestation_security.py`).
- أدوات البناء والتحقق التطويرية تستخدم أيضاً `PyYAML`.

## القيود وحالة التأهيل

- نجاح بناء Runtime أو نجاح اختبارات الحزمة لا يساوي التأهيل السلوكي (`BEHAVIORALLY_QUALIFIED`) أو اعتماد الإصدار (`RELEASE_APPROVED`).
- حملة التأهيل على مضيفين مستقلين (`Q4`) غير منفذة بعد في هذه البيئة؛ راجع `development/evaluation/evaluation-plan.md`.
- لا تمنح الخطة أو `handoff-contract` صلاحية تنفيذ (`execution_authorized=false`).
