# `execution-safety` (`v5.0.0`)

مهارة مستقلة (`deployment_mode: standalone`) لحماية المستودع والتنفيذ الآمن وضبط المخاطر والأدلة والاستعادة والمراجعة المستقلة، متوافقة مع `SKL-STD-001 v1.2.0` وتطبق فصل بيئة التشغيل عن التطوير والتأهيل وفق `SCE-SKL-SEP-001 v1.0.0`.

## الهوية السريعة

| الحقل | القيمة |
|---|---|
| Skill ID | `execution-safety` |
| Version | `5.0.0` |
| Primary Archetype | `Construction / Implementation` |
| Secondary Archetypes | `Audit / Evaluation`, `Orchestration / Workflow` |
| Governing Standard | `SKL-STD-001@1.2.0` |
| Separation Specification | `SCE-SKL-SEP-001@1.0.0` |
| Contract Registry | `shared/CONTRACT-REGISTRY-v5.0.0.json` |
| Release / Qualification State | `DRAFT_NOT_QUALIFIED` (`INTERNAL_TEST_ONLY` للـ Runtime عند البناء المحلي) |

## فصل التشغيل عن التطوير (`SCE-SKL-SEP-001`)

- **Runtime Artifact:** يُبنى آلياً من المصدر عبر `development/build/build_runtime.py` إلى `dist/runtime/` وفق `packaging/file-classification.yaml` و`packaging/runtime-allowlist.yaml`.
- **لا يُعدّل `dist/` يدوياً.** أي تعديل يعود إلى المصدر ثم يُعاد البناء والتحقق.
- **المستبعد من Runtime:** ملفات `shared/legacy/`, ومجلدات `packaging/` و`development/`.

## الاستخدام والتحقق (للمطورين)

```bash
# بناء حزمة Runtime الحتمية
python3 development/build/build_runtime.py --check-reproducible

# التحقق من حزمة Runtime (الاكتمال + الاستبعاد + فحص التسرب المنقّح + Smoke Test في بيئة نظيفة)
python3 development/validation/validate_runtime.py

# اختبارات سياسة الفصل والبناء السلبية والإيجابية
python3 -m unittest discover -s development/tests -p 'test_*.py' -v
```

## القيود وحالة التأهيل

- نجاح بناء Runtime أو نجاح اختبارات الحزمة لا يساوي التأهيل السلوكي (`BEHAVIORALLY_QUALIFIED`) أو اعتماد الإصدار (`RELEASE_APPROVED`).
- حملة التأهيل على مضيفين مستقلين (`Q4`) غير منفذة بعد في هذه البيئة؛ راجع `development/evaluation/evaluation-plan.md`.
- لا يمنح `handoff-contract` أو `TCA Intake` صلاحية تنفيذ (`execution_authorized=false`, `authority_expansion_permitted=false`).
