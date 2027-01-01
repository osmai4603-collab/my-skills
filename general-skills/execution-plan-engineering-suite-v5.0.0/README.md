# Execution Plan Engineering Suite v5.0.0

**الإصدار:** `5.0.0`  
**الحالة:** `DRAFT / NOT QUALIFIED`  
**التصنيف:** Major functional + contract integration release  
**المهارتان:** `execution-plan-engineering@5.0.0` و`execution-safety@5.0.0`

## الغرض

منظومة لإدارة دورة العمل كاملة: تحليل المصادر والمتطلبات، بناء الخطة والعقود، اعتماد خط الأساس، تنسيق الأدوار، تسليم حزم العمل، التنفيذ الآمن، تسجيل الوقائع والأدلة، التحقق المستقل، قرار القبول المنفصل، الاستعادة، إعادة التخطيط، والإغلاق ومراجعة ما بعد التنفيذ.

## التحسينات الجوهرية في v5.0.0

1. **توحيد هوية حزمة العمل:** `work_package_id` و`work_package_revision` هما المرجع الحالي في الاعتماديات والتسليم والتنفيذ والتحقق؛ `task_id` لم يعد جزءًا من العقد الحالي.
2. **قرار إكمال مستقل وفعلي:** Verification Record 2.0.0 يحتوي أدلة التحقق فقط، وCompletion Decision مستقل إلزامي للإغلاق ويرتبط ببصمة SHA-256 لسجل التحقق المحدد.
3. **بروتوكول تنسيق محايد للمضيف:** عقود Session وAssignment وEvent Journal وResource Lease وHost Capability Profile وRecovery Snapshot، مع أداة تحقق للهوية وتسلسل الأحداث وتعارض الأقفال وإعادة المحاولة.
4. **إدارة حالة قابلة للاستئناف:** تسلسل أحداث append-only، مفاتيح idempotency، نقاط استعادة، وتسوية الآثار الجانبية غير المؤكدة قبل إعادة المحاولة.
5. **تأهيل أقوى:** فصل اختبارات الأدوات ومحاكاة الأدوار عن تأهيل Agent Host الحقيقي، ومشروع واقعي، والتزامن، والاستعادة، والتصديق الأمني.
6. **معالجة المسارات والإصدارات:** توحيد جذر الحزمة ومراجع المهارات والعقود وإصدارات المخططات، مع إبقاء السجلات القديمة مؤرشفة وغير مرجعية.
7. **لا Runtime مخصص:** لا يتضمن الإصدار Scheduler أو Agent Runtime. يستخدم الوكلاء ومضيف الوكلاء (Agent Host) البروتوكولات والملفات والعقود؛ يجب أن يوفر المضيف بنفسه قدرات dispatch والأقفال والعزل والتدقيق التي يُراد ادعاؤها.

## البنية

- `execution-plan-engineering/`: تحليل المتطلبات، هندسة الخطة، WorkPackages، العقود، lifecycle، قرار الإكمال، ومدققات التخطيط.
- `execution-safety/`: preflight، التفويض، سلامة المستودع، التنفيذ، الاستعادة، الأدلة، وضمان السلامة.
- `shared/`: سجل العقود المركزي وبروتوكول التنسيق المشترك.
- `qualification/`: بروتوكول المضيف، متطلبات التأهيل، وسجلات الإطلاق.
- `qualification-evidence/`: أدلة تاريخية غير معاد اعتمادها تلقائيًا.

## المرجعية الحالية للعقود

المرجع الوحيد هو `shared/CONTRACT-REGISTRY-v5.0.0.json`. ومن أهم العقود:

| العقد | الإصدار الحالي | الغرض |
|---|---:|---|
| Plan Manifest | 2.0.0 | الخطة المنظمة وWorkPackages |
| Inter-Skill Handoff | 3.0.0 | تسليم صريح مرتبط بمراجعة WorkPackage |
| WorkPackage | 1.0.0 | حدود العمل والقبول |
| Execution Contract | 1.0.0 | التفويض وخطوات التنفيذ |
| Verification Contract | 1.0.0 | تغطية التحقق |
| Execution Record | 1.0.0 | وقائع التنفيذ |
| Verification Record | 2.0.0 | أدلة تحقق مستقلة فقط |
| Completion Decision | 1.0.0 | قرار قبول/رفض/تأجيل منفصل |
| Security Assurance Record | 1.0.0 | ربط التنفيذ بأدلة السلامة |
| Coordination Session | 1.0.0 | حالة التنسيق |
| Agent Assignment | 1.0.0 | تعيين الوكلاء والأدوار والنطاق |
| Coordination Event | 1.0.0 | سجل أحداث مترابط بالبصمة |
| Resource Lease | 1.0.0 | إثبات ملكية مورد/مسار ومدة الحجز |
| Host Capability Profile | 1.0.0 | قياس قدرات المضيف بالأدلة |
| Recovery Snapshot | 1.0.0 | نقطة استعادة وتسوية الآثار غير المؤكدة |

## التثبيت والتحقق المحلي

من جذر الحزمة:

```bash
python -m pip install -r execution-plan-engineering/requirements.txt
python -m unittest discover -s execution-plan-engineering/validation -p 'test_*.py' -v
python execution-plan-engineering/validation/run_behavioral_qualification.py --output-dir qualification-evidence/v5.0.0-controlled-role-simulation --clean
python execution-plan-engineering/validation/validate_reproducibility.py
python shared/validation/validate_coordination.py session shared/orchestration-contracts/coordination-session.example.json --host-profile shared/orchestration-contracts/host-capability-profile.example.json
python shared/validation/validate_coordination.py recovery path/to/recovery-snapshot.json --session path/to/coordination-session.json
python execution-plan-engineering/validation/validate_bundle.py
```

قرار الإكمال:

```bash
python execution-plan-engineering/validation/validate_completion_decision.py records/completion-decision.json \
  --evidence-root records/verification \
  --evidence-artifacts-root evidence \
  --work-package records/work-packages/P1-01.json
```

إغلاق الخطة يتطلب ملفات Completion Decision مستقلة وسجلات Verification Record الدقيقة التي تشير إليها.

**ملاحظة حول الأمثلة:** ملفات `*.example.json` قوالب توضيحية وليست سجلات بيئة حقيقية. ملف Host Capability Profile الفعلي يجب أن يحمل أدلة المضيف نفسه، ولا يجوز فتح Coordination Session للتنفيذ اعتمادًا على الملف المثال.

## حدود الادعاء والتأهيل

نتائج الاختبارات المحلية تثبت سلوك المخططات والمدققات فقط. لا تثبت تشغيل وكلاء مستقلين أو وجود Scheduler أو أقفال نظامية أو Sandbox أو OS Audit. حالة Agent Host وReal Project وMulti-Agent وHIGH Assurance تبقى `NOT_ASSESSED` حتى تُنفذ حملة خارجية بأدلة حقيقية ومراجع مستقلين وموافقة إصدار مخولة.

## مراجع الأدوات الأساسية

- `execution-plan-engineering/validation/validate_plan.py`
- `execution-plan-engineering/validation/run_behavioral_qualification.py`
- `execution-plan-engineering/templates/contracts/execution-record.schema.json`
- `execution-plan-engineering/validation/lifecycle_control.py`

## مرجع التشغيل

ابدأ من `AGENT-HOST-INTEGRATION-PROTOCOL-v5.0.0.md`، ثم اقرأ `execution-plan-engineering/SKILL.md` و`execution-safety/SKILL.md` وسجل العقود المركزي.
