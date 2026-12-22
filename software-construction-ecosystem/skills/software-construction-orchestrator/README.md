# منسّق بناء البرمجيات (Software Construction Orchestrator)

- **الإصدار:** `0.1.0`
- **الحالة:** `Draft — Not Approved`
- **التقييم:** `NOT ASSESSED`

ينسّق سير عمل بناء البرمجيات متعدد المهارات. يختار المهارات المتخصصة، ويحل اعتماديات المخرجات وContext Profiles، وينشئ WorkPackages، ويدير Handoffs، ويتتبع حالة التشغيل، ويوجّه Quality Gates المستقلة، وينتج تقارير إكمال قابلة للتتبع.

لا ينفذ عمل المهارات المتخصصة ولا يصدر أحكام QG. هذه مواصفة مهارة وليست Runtime تنفيذي لسير العمل.

## خريطة الحزمة

- `SKILL.md` — نقطة الدخول وعقد التشغيل.
- `references/` — القواعد، سير العمل، نموذج الرسم/الحالة، الملكية، Profiles، المراجع، والتعافي.
- `security/` — الثقة، الصلاحيات، والموافقات.
- `contracts/` — عقود تنسيق محلية قابلة للقراءة آلياً وأمثلة.
- `templates/` — قوالب الخطة وتقرير الإكمال.
- `tests/` — سيناريوهات القبول.
- `evaluations/` — خطة التقييم المستقل.
- `tools/validate_orchestration_plan.py` — مدقق حتمي لـ schema/DAG؛ بدون dispatch أو تنفيذ.

حمّل `SKILL.md` أولاً. لا تدّعِ دعماً تشغيلياً قبل تنفيذ خطة التقييم ومراجعتها.

## التحقق من خطة

يتطلب Python و`jsonschema`:

```bash
python tools/validate_orchestration_plan.py contracts/examples/orchestration-plan.example.json
```

يتحقق المساعد من schema والخطة ومرجعيات الاعتماديات ويكتشف الدورات (cycles). ولا يقوم بجدولة أو إرسال المهارات.
