# دليل مهارات الوكلاء في VS Code

| الحقل | القيمة |
|---|---|
| الغرض | تحديد مواقع Agent Skills وصيغة تعريفها والتحقق من اكتشافها في VS Code |
| النطاق | VS Code Agent Skills؛ تختلف التفاصيل بحسب الـharness والإصدار |
| المراجع الرسمية | [استخدام Agent Skills في VS Code](https://code.visualstudio.com/docs/agent-customization/agent-skills)، [مرجع Agent Skills](https://code.visualstudio.com/docs/agents/reference/agent-skills-reference)، [اختيار Agent Harness](https://code.visualstudio.com/docs/agents/run/agent-harnesses) |
| آخر مراجعة للمراجع | 2026-12-27 |

> يشرح هذا الدليل سلوك VS Code الموثق حاليًا، وليس ضمانًا بأن كل Harness أو إصدار يدعم كل موقع أو ميزة. عند اختلاف السلوك، تحقّق من توثيق الإصدار والـharness الفعليين.

## 1. الخلاصة التنفيذية

المهارة ليست مجرد ملف `SKILL.md` في أي مكان داخل المستودع. يجب أن يكتشفها الـharness من موقع يدعمه، وأن يقرأ ترويسة صالحة تصف اسمها ومتى تستخدم. بعد ذلك يجب التحقق من ظهورها في جلسة جديدة واستدعائها فعليًا.

للمهارات المشتركة داخل مستودع يستخدم **Copilot harness في VS Code**، استخدم افتراضيًا:

```text
.github/skills/<skill-name>/SKILL.md
```

وللمهارات الشخصية في Copilot harness:

```text
~/.copilot/skills/<skill-name>/SKILL.md
```

الموقعان أعلاه هما الموقعان اللذان يحددهما مرجع VS Code لـCopilot. لا تفترض أن مجلدًا تنظيميًا عميقًا مثل `roles/<role>/skills/` سيُكتشف تلقائيًا لمجرد احتوائه على `SKILL.md`.

## 2. اختر الموقع وفق الـharness

يؤثر الـharness في مواقع التخصيصات وآلية تحميلها. وفق جدول مواقع المهارات في توثيق VS Code:

| الـharness في VS Code | مهارات المشروع | المهارات الشخصية |
|---|---|---|
| Copilot | `.github/skills/` | `~/.copilot/skills/` |
| Claude | `.claude/skills/` | `~/.claude/skills/` |
| Codex | `.agents/skills/` | `~/.agents/skills/` |
| Local (قديم/متوقف عن التطوير) | `.github/skills/` | `~/.copilot/skills/` |

ملاحظات مهمة:

- يذكر مرجع المهارات أن جلسات **Local** تقرأ أيضًا مواقع `.claude/skills/` و`.agents/skills/` وبعض مواقع المستخدم المتوافقة، وأن الإعداد القديم `chat.agentSkillsLocations` يضيف مواقع مخصصة إلى جلسات Local. لا تفترض أن عميل Harness مستقل أو Copilot SDK يرث هذا الإعداد؛ توثيق VS Code ينبه إلى أن العملاء المستقلين لا يرثونه.
- دعم `.agents/skills/` في تجربة Copilot أخرى أو في Copilot CLI لا يثبت وحده أن جلسة VS Code Copilot الحالية تكتشف مهارات المشروع من ذلك المسار. استخدم جدول harness الفعلي.
- المهارات التي يوفرها MCP لها إعدادات وموافقة منفصلان؛ يتطلب توفيرها عبر MCP Copilot harness وإعدادًا مفعّلًا، ولا يعمل هذا المسار في Local harness.
- يوصي توثيق VS Code بالتحقق في جلسة جديدة بعد تثبيت المهارة أو تغيير إعداداتها؛ بعض التغييرات لا تؤثر في الجلسات المفتوحة بالفعل.

## 3. صيغة `SKILL.md`

استخدم مجلدًا لكل مهارة، واجعل اسم المجلد مطابقًا لحقل `name`:

```text
.github/skills/intake-and-scope-framing/
├── SKILL.md
├── references/
└── scripts/
```

الحد الأدنى لترويسة Copilot هو `name` و`description`:

```yaml
---
name: intake-and-scope-framing
description: "Use when discovering project scope, classifying a new project, or preparing an evidence-based initial project-discovery record."
---
```

قواعد التعريف:

1. `name` مطلوب، فريد، وبأحرف إنجليزية صغيرة وأرقام وواصلات فقط؛ يجب أن يطابق اسم المجلد. تجنب المسافات والنقاط والشرطات المائلة والبادئات المنمّطة، فقد تمنع الأسماء غير الصالحة أو غير المطابقة تحميل المهارة.
2. `description` مطلوب ولا ينبغي أن يكون فارغًا أو عامًا. اشرح **ما الذي تفعله المهارة ومتى تستخدمها**، وأدرج مفردات الطلبات الفعلية التي تساعد الوكيل على اكتشافها. حد VS Code الموثق هو 1024 حرفًا.
3. يمكن أن يحتوي متن الملف على الهوية المؤسسية أو المعرف المنمّط مثل `software-construction.skill.intake-and-scope-framing`، لكن لا تضع هذا المعرف ذي النقاط في `name`. احتفظ بمعرّف المجال والإصدار والملكية في متن المهارة أو كتالوجها المعتمد.
4. اجعل متن `SKILL.md` خطوات واضحة قابلة للتنفيذ. انقل المراجع والسكربتات إلى ملفات ضمن مجلد المهارة وأشر إليها بمسارات نسبية مثل `./references/...`.
5. الخصائص الاختيارية تشمل `argument-hint` و`user-invocable` و`disable-model-invocation` و`context`. افهم أثرها قبل استخدامها: افتراضيًا تظهر المهارة كأمر `/` ويمكن تحميلها تلقائيًا عند ملاءمة الطلب؛ `user-invocable: false` يخفيها من قائمة `/`، و`disable-model-invocation: true` يمنع التحميل التلقائي مع إبقائها قابلة للاستدعاء اليدوي.

## 4. دمج مستودع منظومة SCE مع VS Code

قد تنظّم منظومة كبيرة مهاراتها حسب الدور والملكية، مثل:

```text
software-construction-ecosystem/roles/<role>/skills/<skill-name>/SKILL.md
```

هذا تنظيم جيد لمصدر المنظومة وكتالوجها، لكنه ليس من مواقع Copilot الافتراضية في جدول VS Code. أمام مالك المستودع هذه الخيارات:

1. **إذا كان VS Code هو المستهلك الأساسي:** اجعل حزمة المهارة نفسها في `.github/skills/<skill-name>/`، وحدّث الفهارس والعقود لتشير إلى موقعها المعتمد. لا تترك نسختين مستقلتين من محتوى المهارة.
2. **إذا كان مسار الأدوار هو مصدر الحقيقة المطلوب:** أنشئ خطوة تصدير/حزم مضبوطة تنشر المهارات المؤهلة إلى `.github/skills/`. يجب أن تنقل الحزمة `SKILL.md` وكل المراجع والموارد التشغيلية المطلوبة، وتتحقق آليًا من عدم وجود انجراف بين المصدر والحزمة ومن صحة كل الروابط. لا تعامل النسخ اليدوي أو symlink غير المتحقق منه كحل مضمون.
3. **إذا كانت المهارة خاصة بمستهلك آخر:** اتركها في موقعها الحالي، وأنشئ حزمة أو مدخل توافق مستقل لـVS Code عند الحاجة بدل الادعاء بأن كل المستهلكين يكتشفون جميع المسارات نفسها.

قبل نقل مهارة موجودة، افحص كل المسارات التي تعتمد على موقعها: الفهارس، المعرفات، التبعيات، التحقق الآلي، الروابط، وأدوات البناء. ولا تُحوّل حالات مثل `Draft` أو `NOT ASSESSED` إلى حالة اعتماد بمجرد إصلاح مسار الاكتشاف؛ صلاحية التحميل وجودة المهارة واعتمادها أمور منفصلة.

### تطبيق نمط التصدير في هذا المستودع

مصدر مهارة تأطير النطاق هو:

```text
software-construction-ecosystem/roles/delivery-orchestrator/skills/intake-and-scope-framing/
```

تُنشأ حزمة Copilot القابلة للاكتشاف وتُحدّث من المصدر بواسطة:

```bash
python3 software-construction-ecosystem/validation/export_vscode_skill.py --write
```

وللتحقق من عدم وجود اختلاف أو ملفات زائدة في الحزمة:

```bash
python3 software-construction-ecosystem/validation/export_vscode_skill.py --check
```

لا تعدّل الحزمة الناتجة مباشرة؛ عدّل المصدر ثم أعد التصدير. نجاح `--check` يثبت التطابق مع المصدر والموارد المحددة فقط، ولا يثبت أن VS Code اكتشف المهارة أو استدعاها.

## 5. تشخيص مهارة لا تظهر

نفّذ هذه الخطوات بالترتيب، من دون اعتبار فتح الملف أو قراءته استدعاءً:

1. **حدد الـharness النشط** في واجهة VS Code؛ لا تستنتجه من اسم النموذج أو من مجرد أن العميل داخل المحرر.
2. **تحقق من المسار بالنسبة لذلك الـharness**، ومن تطابق مجلد المهارة مع `name`.
3. **تحقق من YAML**: وجود `---` في البداية، و`name` صالح، و`description` غير فارغ وواضح. افحص أي خصائص اختيارية قد تخفي المهارة أو تمنع التحميل التلقائي.
4. **افحص النطاق**: تأكد أن VS Code فتح جذر المستودع المتوقع، خصوصًا في monorepo أو workspace متعدد الجذور.
5. **ابدأ جلسة جديدة** بالـharness المقصود، وافتح قائمة `/` أو واجهة Customizations وتحقق من ظهور المهارة.
6. **استدعها فعليًا** من واجهة المهارات أو بأمر `/`، ثم تحقق من سجل نشاط الأدوات والنتيجة أن تعليمات المهارة ومواردها استُخدمت.
7. إذا كانت من MCP، فتحقق من تشغيل الخادم والمصادقة والإعداد وموافقة تحميل المهارات، ثم أعد فتح جلسة Copilot جديدة.
8. سجل نتيجة كل خطوة ومصدرها. إذا بقي سبب عدم الظهور غير مؤكد، سجله `UNKNOWN` بدل التخمين.

## 6. تطبيق على مهارة الاكتشاف الحالية

المهارة [intake-and-scope-framing](../../software-construction-ecosystem/roles/delivery-orchestrator/skills/intake-and-scope-framing/SKILL.md) مصدرها تحت مسار الأدوار، وتُصدّر إلى [.github/skills/intake-and-scope-framing](../../.github/skills/intake-and-scope-framing/) لكي يكتشفها Copilot harness. أضيف إلى المصدر وصف إنجليزي/عربي يبين وظيفة المهارة ومحفزات استخدامها، كما تحزم خطوة التصدير مراجع الدور والعقد والمخطط اللازم.

المتبقي هو:

1. فتح جلسة VS Code جديدة باستخدام Copilot harness والتحقق من ظهور المهارة في قائمة `/`.
2. بعد تأكيد الاكتشاف، استدعاؤها والتحقق من تسجيل استخدامها ونتيجتها.
3. إبقاء `Draft — NOT ASSESSED` كما هو حتى يكتمل مسار الاعتماد الخاص بالمنظومة؛ نجاح الاكتشاف لا يغيّر الحالة تلقائيًا.

كان المسار خارج مواقع Copilot الافتراضية وكان الوصف فارغًا؛ وهما سببان محتملان لعدم الاكتشاف. لا يثبت ذلك أنهما السببان الوحيدان في جلسة بعينها. يجب تأكيد الـharness وإعدادات workspace وإجراء تحقق حي قبل إعلان نجاح الاكتشاف.

## 7. قاعدة التحقق والأدلة

يجب الفصل بين الحالات التالية:

- `Installed/Located`: الملفات موجودة في موقع معروف.
- `Discovered`: ظهرت المهارة ضمن مهارات الـharness أو قائمة `/`.
- `Invoked`: حصل استدعاء فعلي عبر آلية VS Code الأصلية.
- `Executed`: نفذت خطوات المهارة على المدخلات المحددة.
- `Verified/Qualified`: اجتازت نتيجة التشغيل شروط التحقق أو الاعتماد المحددة.

لا تثبت الحالة السابقة الحالة اللاحقة. حفظ `SKILL.md` أو قراءته وحدهما لا يثبتان `Discovered` أو `Invoked` أو `Executed`.

## المصادر الرسمية

- [Use Agent Skills in VS Code](https://code.visualstudio.com/docs/agent-customization/agent-skills)
- [Agent Skills reference — locations and `SKILL.md` format](https://code.visualstudio.com/docs/agents/reference/agent-skills-reference)
- [Choose an agent harness](https://code.visualstudio.com/docs/agents/run/agent-harnesses)
- [GitHub Copilot: Agent skills](https://docs.github.com/en/copilot/concepts/customizations/agent-skills)
