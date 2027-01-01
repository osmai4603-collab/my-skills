# مواصفة فصل بيئة التشغيل عن بيئة التطوير والتأهيل للمهارات

| الحقل | القيمة |
|---|---|
| Document ID | `SCE-SKL-SEP-001` |
| Document Title | `Skill Runtime & Development Separation Specification` |
| Version | `1.0.0` |
| Status | `Draft — Proposed Companion Specification` |
| Document Type | `Normative Specification` |
| Scope | جميع حزم المهارات المستقلة والمهارات ضمن منظومات متعددة المهارات |
| Governing Reference | `SKL-STD-001 v1.2.0` (`docs/guides/SKL-STD-001-v1.2.0.md`؛ مطابقة بايتيًا لـ`software-construction-ecosystem/standards/SKL-STD-001-v1.2.0.md`، SHA-256: `84bc77e00ed9c8fdea8e04e6d3f3c16274466986bc647f7a7db0082e64d723d0`) |
| Language | العربية، مع الإبقاء على المصطلحات التقنية الإنجليزية |
| Normative Keywords | `MUST / MUST NOT / SHOULD / SHOULD NOT / MAY` |
| Approval | `PENDING` |
| Effective Date | `Not assigned` |

> **حالة الوثيقة:** هذه مواصفة مقترحة مكملة لـ`SKL-STD-001 v1.2.0`. لا تدعي تعديل المعيار أو استبداله أو أن لها صفة الاعتماد الرسمي. تظل متطلبات المعيار الأعلى واجبة التطبيق بحسب حالته وقرارات تبنيه. لا تصبح هذه المواصفة ملزمة مؤسسيًا إلا بعد اعتمادها من الجهة المخولة.

---

## 1. الغرض

تحدد هذه المواصفة طريقة فصل ملفات ومكونات المهارة اللازمة للتشغيل الفعلي (`Runtime`) عن الملفات والمكونات اللازمة لتطوير المهارة وبنائها واختبارها وتأهيلها (`Development & Qualification`).

الهدف هو إنشاء دورة حياة قابلة للتكرار والتحقق، بحيث:

1. يحصل وكيل التشغيل على أقل مجموعة ملفات وصلاحيات لازمة لأداء وظيفة المهارة.
2. تبقى أدوات التطوير والاختبارات والـFixtures وبيانات التقييم المرجعية خارج حزمة التشغيل.
3. تُبنى حزمة التشغيل آليًا من مصدر موحد ومعروف، ولا تُطوّر بصورة مستقلة عن المصدر.
4. يمكن إثبات أن حزمة التشغيل ناتجة من إصدار المصدر المحدد، وأن محتوياتها كاملة وغير متجاوزة للنطاق.
5. لا تُكشف بيانات Gold Standard أو الإجابات المرجعية أو مواد التحكيم للوكيل الجاري تقييمه.
6. لا يُخلط نجاح بناء الحزمة أو اختبار أدواتها مع التأهيل السلوكي للمهارة أو اعتمادها.

لا تهدف المواصفة إلى فرض وجود Runtime برمجي مستقل لكل مهارة. المقصود بـ`Runtime` هنا هو **مجموعة الملفات والأصول التشغيلية التي يحتاج إليها مستهلك المهارة في بيئة الاستخدام**، سواء كانت المهارة تعمل بتعليمات وملفات مرجعية فقط أو تستخدم Scripts أو أدوات أو تكاملات.

## 2. النطاق

### 2.1 ما تشمله المواصفة

تنطبق هذه المواصفة على:

- تصميم بنية حزم المهارات الجديدة.
- إعادة تنظيم حزمة مهارة قائمة لفصل التشغيل عن التطوير.
- إنشاء حزم Runtime قابلة للتوزيع.
- إدارة أدوات البناء والتحقق والاختبارات.
- إدارة سيناريوهات التقييم وبيانات Gold Standard.
- التحقق من اكتمال Runtime ومنع تسرب مواد التطوير والتأهيل.
- ربط المصدر والحزم الناتجة بالإصدارات والبصمات والأدلة.
- تحديث حزم Runtime عند تغيير التعليمات أو المراجع أو العقود أو الأدوات.

### 2.2 ما لا تشمله

لا تحدد هذه المواصفة:

- منهجية المجال التخصصية لأي Skill.
- كيفية كتابة كل معيار أو قاعدة داخل المهارة.
- تفاصيل تشغيل VS Code أو Antigravity أو أي محرر آخر.
- تصميم Orchestrator أو Runtime متعدد المهارات على مستوى التطبيق.
- اعتماد المهارة نفسها أو إصدار حكم مستقل على جودتها.
- سياسة المؤسسة للاحتفاظ بكل السجلات؛ لكنها تحدد الحد الأدنى من فصل الوصول إلى مواد التأهيل.

### 2.3 العلاقة مع المعايير والوثائق الأخرى

تُقرأ هذه المواصفة مع:

| المرجع | العلاقة |
|---|---|
| `SKL-STD-001 v1.2.0` | المرجع العام لدورة حياة المهارة، بنية الحزمة، QA، القبول، الإصدار والتقييم |
| Skill-specific Specification / Design | يحدد المكونات التشغيلية والتطويرية الخاصة بالمهارة |
| Skill Contracts | تحدد صيغ المدخلات والمخرجات والتوافق |
| Security & Permission Model | يحدد صلاحيات التشغيل، وحماية البيانات، وحدود الأدوات |
| Evaluation Plan | يحدد ما الذي سيُقاس وكيف تُحكم النتائج |
| Release / Conformance Report | يسجل الأدلة والنتائج وحالة البوابات والإصدار |

عند التعارض، لا يجوز لهذه المواصفة أو أي حزمة مشتقة منها تخفيض متطلبات `SKL-STD-001` أو المتطلبات القانونية والتنظيمية والأمنية الأعلى. يجب تسجيل التعارض وحسمه من مالك المرجع المختص قبل البناء أو الإصدار.

## 3. اللغة المعيارية

تُستخدم الكلمات التالية بالمعنى المحدد:

| الكلمة | الدلالة |
|---|---|
| `MUST` | يجب: متطلب إلزامي |
| `MUST NOT` | يجب ألا: حظر إلزامي |
| `SHOULD` | ينبغي: توصية قوية، ويجب توثيق مبرر الانحراف المؤثر |
| `SHOULD NOT` | لا ينبغي: ممارسة غير موصى بها، ويجب توثيق مبرر اتباعها عند الأثر |
| `MAY` | يجوز: خيار مسموح عند ملاءمته |

لا يجوز اعتبار وجود ملف أو سكربت أو اختبار أو سجل وحده دليلًا على تحقق القدرة المقابلة. ويجب أن توصف حالات التنفيذ والتحقق والتأهيل كل على حدة.

## 4. المصطلحات والتعريفات

| المصطلح | التعريف |
|---|---|
| `Skill Source of Truth` | المصدر المعتمد لملفات المهارة وتعليماتها ومراجعها وعقودها وبيانات بنائها. لا تُعد الحزم الموزعة مصدرًا بديلًا عنه. |
| `Runtime` | مجموعة الملفات التي يحتاج إليها مستهلك المهارة لتشغيلها ضمن النطاق والـProfiles المعلنة. |
| `Runtime Artifact / Runtime Package` | الحزمة الناتجة من عملية بناء مضبوطة، والمعدة للتثبيت أو التوزيع على وكيل/محرر/بيئة تشغيل. |
| `Development` | أنشطة وملفات إنشاء المهارة وصيانتها وبنائها وفحصها واختبارها، بما فيها الاختبارات والأدوات المساعدة. |
| `Development Package` | نسخة قابلة للعمل من مصدر المهارة ومواد بنائها وتطويرها، مخصصة للمطورين والمراجعين المخولين، وليست حزمة تثبيت للوكيل التشغيلي. |
| `Qualification` | عملية تقييم قدرة المهارة في حالات محددة، بمخرجات متوقعة ومقاييس وشروط قبول معلنة. |
| `Qualification Assets` | السيناريوهات والـFixtures وبيانات التقييم المرجعية وأدوات الحملة ونتائجها. |
| `Gold Standard` | مجموعة الأحكام المرجعية المحكّمة التي تستخدم لتقييم نتائج المهارة. |
| `Evaluation Vault` | مخزن أو مساحة وصول مقيدة تحتوي مواد Gold Standard أو بيانات التحكيم التي يجب ألا يطلع عليها الوكيل الجاري تقييمه. |
| `Build Manifest` | سجل يحدد مدخلات البناء وتصنيف الملفات وقواعد الإدراج والاستبعاد وإصدارات الأدوات والمراجع. |
| `Runtime Manifest` | سجل محتويات Runtime الفعلية، وإصداراتها وبصماتها وعلاقاتها بمصدر البناء. |
| `Build Provenance` | بيانات تثبت كيف ومن أي مصدر وبأي أدوات تم إنشاء Runtime Artifact. |
| `Release Bundle` | حزمة تسليم تجمع الملفات التي تقرر نشرها؛ وقد تشمل Runtime وملفات التوثيق العامة وبصمات التحقق، ولا تعني بالضرورة شمول مواد التطوير أو التأهيل. |

## 5. المبادئ المعمارية الحاكمة

### 5.1 مصدر حقيقة واحد

1. يجب أن يكون لكل ملف تشغيلي أو مرجعي مصدر حقيقة واحد داخل المصدر المعتمد.
2. يجب إنشاء Runtime من هذا المصدر بعملية Build مضبوطة.
3. يجب ألا تُعدّل نسخة Runtime يدويًا بعد البناء. أي تعديل يجب أن يعود إلى المصدر ثم يعاد بناء Runtime.
4. يجب ألا تُصان نسختان منفصلتان من `SKILL.md` أو المعايير أو العقود أو المراجع التشغيلية دون آلية توليد أو تحقق تمنع الانحراف.

### 5.2 أقل محتوى تشغيلي كافٍ

يجب أن تحتوي حزمة Runtime على كل ما تحتاجه المهارة فعلًا للتشغيل ضمن نطاقها، وألا تحتوي مواد التطوير أو التأهيل التي لا يحتاجها التشغيل.

لا يجوز حذف مرجع أو عقد أو Script يحتاجه التشغيل لمجرد تقليل حجم الحزمة. وفي المقابل، لا يجوز إدراج ملفات التطوير في Runtime لمجرد أنها موجودة في المصدر.

### 5.3 الفصل بالتصنيف والبناء، لا بالتسمية فقط

لا يكفي إنشاء مجلد باسم `development/` أو `runtime/`. يجب تصنيف كل ملف وأصل وفق غرضه، ويجب أن يفرض Build Pipeline سياسة الإدراج والاستبعاد آليًا.

### 5.4 عزل مواد التأهيل

1. يجب ألا تحتوي Runtime على Gold Standard أو الإجابات المرجعية أو التوقعات السرية أو مفاتيح التحكيم أو سجلات الإجابات.
2. يجب ألا يكون الوكيل الجاري تقييمه قادرًا على قراءة Evaluation Vault عبر مسارات محلية أو روابط أو متغيرات بيئة أو أدوات أخرى متاحة له.
3. يجب الفصل بين هوية وكيل التشغيل أو التقييم (`Skill Runtime Agent` / `Evaluation Agent`) وهوية الوكيل أو العملية التي تملك بيانات Gold Standard.
4. لا يكفي حذف ملفات Gold Standard من Runtime إذا ظلت متاحة في مجلد مجاور يمكن للوكيل قراءته.

### 5.5 فصل الأدلة عن الادعاءات

يجب تسجيل نجاح بناء Runtime، ونجاح اختبار الحزمة، ونجاح التقييم السلوكي، واعتماد الإصدار بوصفها نتائج مستقلة. لا يجوز استنتاج إحداها من الأخرى.

### 5.6 عدم فرض تقنية بعينها

تحدد طبيعة المهارة ما إذا كانت تحتاج Scripts أو Validators أو Runtime Automation. يجب أن تبقى أدوات التشغيل والتطوير متناسبة مع احتياج المهارة، وألا يُفرض Python أو Go أو أي تقنية لمجرد وجود مثال في هذه المواصفة.

## 6. نموذج الفصل الثلاثي

تعتمد المواصفة ثلاثة نطاقات متميزة، مع إمكان وجودها في مستودع واحد عند وجود ضوابط وصول مناسبة:

| النطاق | الغرض | المستهلك المصرح |
|---|---|---|
| `Runtime Domain` | تشغيل المهارة | وكيل التشغيل، المحرر، أو المضيف المعلن |
| `Development Domain` | تعديل المصدر والبناء والتحقق واختبارات الحزمة | مطورو المهارة ومراجعوها المخولون |
| `Qualification Domain` | تشغيل السيناريوهات، إدارة Gold Standard، التحكيم وقياس الأداء | Evaluation Owner والمراجعون المستقلون المخولون |

**قاعدة أساسية:** قد يكون Development Domain متاحًا لمطور المهارة، لكن لا يعني ذلك أن كل مستخدم Development مخول برؤية Gold Standard. يجب أن تبقى مواد التحكيم السرية ضمن Qualification Domain مقيد الوصول.

### 6.1 مخطط العلاقات

```mermaid
flowchart TD
    S[Skill Source of Truth]
    D[Development Domain]
    Q[Qualification Domain / Evaluation Vault]
    B[Controlled Build Pipeline]
    R[Runtime Artifact]
    H[Target Host: VS Code / Antigravity / Other]
    E[Evaluation Agent Run]
    M[Independent Metrics & Adjudication]
    P[Release Evidence & Approval]

    S --> D
    S --> B
    D --> B
    B --> R
    R --> H
    R --> E
    Q --> M
    E --> M
    M --> P
    B --> P
```

يجب ألا يوجد مسار وصول من وكيل التشغيل أو وكيل التقييم إلى Gold Standard. يقرأ محرك التقييم النتيجة الناتجة من الوكيل والمرجع المعتمد بعد انتهاء التشغيل، ثم يحسب المقاييس.

## 7. تصنيف ملفات وأصول المهارة

يجب أن يحمل كل ملف أو مجموعة ملفات تصنيفًا واضحًا في Build Manifest أو سجل تصنيف مكافئ.

### 7.1 فئات التصنيف الإلزامية

| التصنيف | الوصف | Runtime | Development | Qualification |
|---|---|---:|---:|---:|
| `RUNTIME_REQUIRED` | ملف لازم لتشغيل المهارة | MUST INCLUDE | MAY READ | MAY USE |
| `RUNTIME_SHARED` | ملف تشغيلي يستخدمه التشغيل وأدوات التطوير | MUST INCLUDE | MUST USE SAME SOURCE | MAY USE |
| `DEVELOPMENT_ONLY` | أداة بناء أو فحص أو اختبار لا يحتاجها التشغيل | MUST EXCLUDE | MUST INCLUDE | MAY USE |
| `TEST_FIXTURE_PUBLIC` | مدخل اختبار أو مشروع اصطناعي غير سري للتحقق التطويري | MUST EXCLUDE | MUST INCLUDE | MAY USE |
| `TEST_FIXTURE_PRIVATE` | مدخل اختبار سري أو عيوب مزروعة أو Mutation Briefs لحملة التأهيل | MUST EXCLUDE | MUST EXCLUDE from ordinary dev bundle | RESTRICTED ONLY |
| `QUALIFICATION_PRIVATE` | Gold Standard أو إجابات مرجعية أو بيانات تحكيم سرية | MUST EXCLUDE | MUST EXCLUDE from ordinary dev bundle | RESTRICTED ONLY |
| `BUILD_ONLY` | وصفات البناء ومساعداته | MUST EXCLUDE | MUST INCLUDE | MAY VERIFY |
| `PUBLIC_DOCUMENTATION` | توثيق عام للتثبيت والاستخدام والقيود | MAY INCLUDE | MUST INCLUDE | MAY PUBLISH |
| `RELEASE_EVIDENCE` | تقارير تحقق وبصمات وإثباتات إصدار معتمدة للنشر | MAY INCLUDE SELECTIVELY | MUST RETAIN | MUST RETAIN |
| `SECRET_OR_CREDENTIAL` | مفاتيح أو كلمات مرور أو رموز وصول أو أسرار | MUST EXCLUDE | MUST NOT STORE IN SOURCE PACKAGE | MUST EXCLUDE |
| `DEPRECATED_OR_ARCHIVED` | ملف تاريخي لم يعد يستخدم في التشغيل | MUST EXCLUDE unless justified | MAY RETAIN | MAY RETAIN |

يجوز إضافة تصنيفات فرعية، لكن يجب ألا تقل دقتها عن الفئات أعلاه، ويجب أن تكون لها سياسة إدراج واستبعاد صريحة.

### 7.2 قواعد التصنيف

1. يجب أن يكون لكل ملف تصنيف واحد أساسي.
2. إذا كان الملف مطلوبًا للتشغيل والتحقق معًا، فيجب تصنيفه `RUNTIME_SHARED`، مع الحفاظ على مصدر واحد وعدم إنشاء نسخ متباينة.
3. إذا احتوى الملف الواحد على محتوى تشغيلي وبيانات تأهيل سرية، يجب فصل المحتوى إلى ملفات أو عقود مستقلة؛ لا يجوز إدراج الملف كاملًا في Runtime.
4. لا يجوز تصنيف ملف على أنه Runtime لمجرد أن Validator أو Test يستورده.
5. لا يجوز اعتبار Script تطويري ضروريًا للتشغيل إلا إذا ثبت أن وظيفة المهارة في بيئة الهدف تعتمد عليه فعلًا.
6. يجب أن تكون الملفات غير المصنفة سببًا لفشل بناء Runtime، وليس إدراجها تلقائيًا.

## 8. بنية المصدر المرجعية

الهيكل التالي مثال معياري قابل للتكييف. لا يفرض أسماء مجلدات بعينها إذا كان للمستودع هيكل مكافئ موثق، لكنه يفرض الفصل المنطقي والتصنيف.

```text
skill-name/
├── SKILL.md                         # Runtime entry point; source of truth
├── VERSION
├── CHANGELOG.md
├── README.md                        # User/developer entry documentation
├── references/                      # Runtime references only
├── contracts/                       # Runtime contracts/schemas when consumed
├── templates/                       # Runtime templates when consumed
├── scripts/                         # Runtime scripts only; classify individually
│
├── development/
│   ├── build/
│   │   ├── build_runtime.py
│   │   └── build-policy.yaml
│   ├── validation/
│   │   ├── validate_package.py
│   │   └── validate_runtime.py
│   ├── tests/
│   │   ├── unit/
│   │   ├── contract/
│   │   ├── security/
│   │   └── regression/
│   ├── fixtures/
│   ├── evaluation/
│   │   ├── evaluation-plan.md
│   │   └── scenario-index.json
│   └── docs/
│       ├── architecture.md
│       └── development-guide.md
│
├── packaging/
│   ├── file-classification.yaml
│   ├── runtime-allowlist.yaml
│   └── package-contract.schema.json
│
└── dist/                            # Generated output; never source of truth
    ├── runtime/
    └── development/

# خارج شجرة المصدر وبصلاحيات وصول مستقلة (يُشار إليه بمعرّف وبصمة فقط):
evaluation-vault/                    # Restricted Qualification Domain
├── gold-standard/
├── adjudication/
└── confidential-fixtures/
```

### 8.1 قواعد البنية

- يجب أن يكون `SKILL.md` في جذر Runtime Artifact بعد البناء، أو في المسار الذي يتطلبه المضيف مع توثيق ذلك.
- يجب أن تكون `references/` في Runtime مقتصرة على المراجع التي تحملها سياسة تحميل المراجع التشغيلية.
- يجوز أن يحتوي `contracts/` على مخططات يحتاجها الوكيل أو المضيف للتحقق من المدخلات والمخرجات؛ أما مخططات اختبارات الحزمة فقط فمكانها Development.
- يجب وضع الاختبارات والـFixtures وأدوات التأهيل خارج Runtime.
- يجب ألا يُستخدم `dist/` مصدرًا لعملية بناء لاحقة.
- ينبغي وضع Qualification Vault (`evaluation-vault/`) خارج شجرة المصدر القابلة للقراءة من وكيل التشغيل أو التقييم، مع استخدام معرفات وبصمات للإشارة إلى البيانات دون كشفها.
- لا يجوز إنشاء ملفات فارغة أو تكرار ملفات لمجرد مطابقة الشجرة المثال.

## 9. محتويات Runtime Artifact

### 9.1 الحد الأدنى

تُحدد المحتويات حسب طبيعة المهارة، لكن Runtime Artifact يجب أن يتضمن ما يلزم من:

1. `SKILL.md` ونقطة الدخول التشغيلية.
2. الهوية والإصدار عند الحاجة.
3. ملفات المراجع المطلوبة وفق Reference Loading Policy.
4. قواعد أو معايير التشغيل التي يحتاجها الوكيل لاتخاذ قرارات المهارة.
5. عقود المدخلات والمخرجات التي يستهلكها التشغيل أو المضيف.
6. القوالب التي ينتجها التشغيل أو يعتمد عليها.
7. Scripts التشغيل الفعلية، عند انطباقها.
8. تعليمات الاستخدام وحدود النطاق والصلاحيات والقيود اللازمة للمشغل.
9. تراخيص أو إشعارات أو ملاحظات إصدار واجبة التوزيع، إذا انطبقت.
10. `runtime-manifest.json` أو صيغة مكافئة تثبت محتوى الحزمة ومصدره.

### 9.2 الملفات المستبعدة

يجب ألا يتضمن Runtime:

- Unit Tests أو Integration Tests أو Test Runners.
- سيناريوهات الاختبار التي تكشف السلوك المتوقع في حملة التأهيل.
- Mutation Briefs أو وصف التغييرات المزروعة في Fixtures.
- Gold Standard أو Expected Findings أو Expected Verdicts.
- مفاتيح التحكيم أو سجلات المراجعة المرجعية السرية.
- بيانات Precision/Recall الخام أو لوحات نتائج التقييم الداخلية إذا كانت تكشف الإجابات.
- Build Scripts أو Package Release Automation التي لا يحتاجها التشغيل.
- Developer Notes وDebug Dumps وملفات العمل المؤقتة.
- حزم التطوير أو أدوات إدارة المستودع أو عينات الاختبار.
- الأسرار وملفات `.env` ومفاتيح الوصول والبيانات الشخصية غير اللازمة.

إذا كان ملف ما مطلوبًا للتحقق أثناء التشغيل، يجب إثبات ذلك وتضمينه ضمن `RUNTIME_REQUIRED` بدل إدراج مجلد التحقق التطويري بالكامل.

### 9.3 Runtime Completeness

يجب ألا تعتمد Runtime على ملفات Development غير المضمنة أو على مسارات جهاز المطور أو على مخزن غير معلن.

إذا احتاج التشغيل ملفًا غير موجود، يجب أن يفشل فحص اكتمال الحزمة قبل التوزيع. ولا يجوز تعويض الملف المفقود بافتراضات أو تحميل غير موثق من الإنترنت.

## 10. محتويات Development Package

Development Package مخصص للمطورين ومراجعي الحزمة، ويجب أن يحتوي على المواد اللازمة لصيانة المصدر وإنتاج Runtime والتحقق من سلامة الحزمة.

قد يتضمن:

- المصدر التشغيلي الكامل.
- Build Manifest وسياسات التضمين والاستبعاد.
- Build Scripts وPackage Validators.
- اختبارات الوحدة والعقود والتكامل والأمن والانحدار.
- Fixtures عامة أو اصطناعية غير سرية.
- أدوات فحص الروابط والبصمات والبنية.
- وثائق التطوير والقرارات المعمارية وسجل التغيير.
- خطة التقييم ومخطط السيناريوهات دون كشف بيانات مرجعية محظورة.
- نتائج الاختبارات التي يجوز مشاركتها مع المطورين.

### 10.1 لا يعني Development Package صلاحية الوصول إلى Gold Standard

1. لا يجوز أن تتضمن حزمة التطوير الاعتيادية Gold Standard أو مفاتيح التحكيم السرية إلا إذا كان المستلم مخولًا صراحةً بدور Evaluation Owner أو Adjudicator.
2. يجب أن تكون صلاحية قراءة Qualification Vault منفصلة عن صلاحية تعديل المصدر أو تشغيل Build Pipeline.
3. يجب ألا تُنشر بيانات Gold Standard ضمن أرشيف المصدر العام أو سجلات CI العامة أو مخرجات Build.
4. يجب أن يكون لكل تصدير لمواد التأهيل سجل وصول وسبب ومستخدم/دور ووقت وإصدار.

## 11. Qualification Domain وGold Standard

### 11.1 فصل الأصول

يجب إدارة مواد التأهيل في Qualification Domain مستقل منطقيًا، وينبغي عزله ماديًا أو عبر صلاحيات تخزين مستقلة عندما تكون الإجابات المرجعية حساسة.

يشمل ذلك، حسب طبيعة المهارة:

- السيناريوهات الكاملة أو السرية.
- ملفات الخطط أو المستودعات التي تحتوي العيوب المزروعة.
- Expected Findings وExpected Verdicts.
- حالات المعايير المرجعية `Criterion-Level Labels`.
- شروح المراجعين وأسباب التحكيم.
- نتائج المقاييس التفصيلية التي تكشف الإجابات.

### 11.2 الفصل بين أدوار الوكلاء

يجب تحديد الأدوار التالية عند انطباق التقييم الوكيلي:

| الدور | الوصول المسموح |
|---|---|
| `Skill Runtime Agent` | Runtime ومصادر الإدخال المصرح بها فقط |
| `Evaluation Agent` | Runtime + Fixture الخاص بالتشغيل؛ لا يصل إلى Gold Standard |
| `Evaluation Runner` | يقرأ نتائج التشغيل والعقود؛ لا يملك وحده سلطة تغيير Gold Standard |
| `Gold Standard Curator` | إنشاء أو تحديث المرجع مع توثيق التعديلات |
| `Independent Adjudicator` | مراجعة المرجع والنتائج باستقلال عن منفذ المهارة |
| `Release Approver` | مراجعة تقرير التأهيل وأدلة القبول؛ لا يعدل نتائج الوكيل الأصلية |

لا يجوز استخدام الوكيل نفسه بوصفه مصدر الحقيقة المرجعية والحَكَم الوحيد على نجاحه.

### 11.3 دورة Gold Standard

يجب أن تمر بيانات Gold Standard بالخطوات التالية:

1. إنشاء السيناريو وتحديد القدرة أو المعيار المراد اختباره.
2. توثيق المدخلات والنتائج المحتملة والقيود.
3. إعداد الحكم المرجعي الأولي بواسطة مالك المجال.
4. مراجعة مستقلة بواسطة مراجع مؤهل آخر.
5. حسم الخلافات وتوثيق البدائل المقبولة عند وجودها.
6. تثبيت النسخة والبصمة والتاريخ والمالكين.
7. إتاحة نسخة للـEvaluation Runner دون كشفها لوكيل التقييم.
8. إعادة التحكيم عند تغيير معيار أو عقد أو إصدار مهارة يؤثر في المرجع.

لا يجوز احتساب مقاييس تأهيل نهائية على مجموعة غير محكّمة أو ذات حالة `DRAFT` أو `PENDING`.

## 12. Build Manifest وFile Classification

### 12.1 متطلبات Build Manifest

يجب أن يحدد Build Manifest على الأقل:

- `skill_id` والاسم والإصدار.
- `source_revision` أو Commit/Tag غير قابل للالتباس.
- إصدار مواصفة الفصل وإصدار معيار المهارات المرجعي المستخدم.
- مسار كل ملف مصنف أو نمط ملفات مضبوط.
- التصنيف الأساسي لكل ملف.
- قرار الإدراج في Runtime أو استبعاده والسبب.
- الملفات المطلوبة التي يؤدي غيابها إلى فشل البناء.
- الملفات الاختيارية وشروط إدراجها.
- قائمة مراجع وعقود Runtime المطلوبة وإصداراتها.
- إصدار Build Toolchain والاعتماديات المستخدمة.
- سياسات الروابط الرمزية والمسارات والاستثناءات.

### 12.2 Allowlist قبل Blocklist

ينبغي أن يعتمد بناء Runtime على `Allowlist` صريحة للملفات التشغيلية، لا على نسخ المجلدات ثم حذف غير المرغوب منها.

إذا استُخدمت Blocklist إضافية، فهي دفاع ثانٍ ولا تحل محل Allowlist.

### 12.3 Unknown File Policy

يجب أن يفشل بناء Runtime إذا:

- وُجد ملف غير مصنف ضمن نطاق المصدر.
- ظهر ملف جديد لم تغطه سياسة الإدراج.
- تغير تصنيف ملف دون مراجعة أثر.
- احتوى مسار على Path Traversal أو رابط رمزي خارج الجذر المسموح.
- ظهر تعارض بين قائمة الإدراج والتصنيف الأساسي.

يجوز استثناء ملفات صريحة بمبرر ومراجع وموافقة مناسبة؛ ولا يجوز استخدام نمط استثناء عام يخفي ملفات مستقبلية.

## 13. عملية بناء Runtime

يجب أن تكون عملية بناء Runtime قابلة للتكرار ومؤتمتة قدر الإمكان. الحد الأدنى للعملية:

| المرحلة | الإجراء | شرط النجاح |
|---|---|---|
| BLD-01 | تثبيت مصدر البناء والإصدار | Commit/Tag وبصمة المصدر مسجلة |
| BLD-02 | التحقق من Build Manifest | صحيح ومكتمل ولا توجد ملفات غير مصنفة |
| BLD-03 | التحقق من المراجع والعقود | كل المسارات والإصدارات المطلوبة متاحة ومتوافقة |
| BLD-04 | إعداد Staging نظيف | لا يحتوي ملفات من عمليات سابقة |
| BLD-05 | جمع ملفات Allowlist | كل الملفات المطلوبة موجودة ومطابقة للتصنيف |
| BLD-06 | فحص الاستبعادات والأسرار | لا توجد مواد تطوير أو تأهيل أو أسرار ممنوعة |
| BLD-07 | إنشاء Runtime Artifact | تم الإنشاء من المصدر المحدد فقط |
| BLD-08 | فحص Runtime مستقل | البنية والمسارات والاعتماديات صحيحة |
| BLD-09 | Runtime Smoke Test | يمكن تحميل المهارة وقراءة مراجعها وتنفيذ فحصها الأساسي في بيئة اختبار نظيفة |
| BLD-10 | إنتاج Manifest وبصمات | كل ملف ومحتوى الحزمة له سجل SHA-256 |
| BLD-11 | فحص إعادة البناء | نتائج البناء متطابقة أو الفروقات مبررة ومسجلة |
| BLD-12 | توقيع/إجازة الإصدار | لا يتم التوزيع قبل قبول بوابات الإصدار المطلوبة |

### 13.1 خصائص البناء

1. يجب أن يبني Runtime في مجلد Staging جديد لا يحتوي مخلفات بناء قديم.
2. يجب أن تستخدم الأداة مسارات نسبية آمنة وأن تمنع تجاوز جذر المصدر.
3. يجب أن ترفض الروابط الرمزية التي تخرج عن نطاق المصدر أو تؤدي إلى ملفات غير مصنفة.
4. يجب ألا تنفذ Build Pipeline ملفات المشروع أو Scripts عشوائية من دون مراجعة وتفويض.
5. يجب أن تكون عملية البناء حتمية قدر الإمكان؛ وينبغي تطبيق الممارسات القياسية لذلك مثل تثبيت الطوابع الزمنية (`SOURCE_DATE_EPOCH`)، وترتيب مسارات الملفات أبجديًا (`canonical ordering`)، وتوحيد أذونات الملفات والبيانات الوصفية داخل الأرشيف. وإذا تعذر التطابق البايتّي رغم ذلك، يجب توثيق سبب الاختلاف وتوفير تحقق تكافؤ محتوى الملفات.
6. يجب أن يكون فشل أي فحص مانع سببًا لإيقاف الإصدار، لا تحذيرًا يمكن تجاهله دون موافقة موثقة.

## 14. تحقق Runtime بعد البناء

يجب فحص الحزمة الناتجة نفسها، لا الاكتفاء بفحص المصدر.

### 14.1 اختبارات الإكمال

- وجود `SKILL.md` في المكان الذي يتوقعه المضيف.
- وجود كل مرجع مطلوب وصحة رابط التحميل.
- وجود العقود والمخططات التي يستهلكها التشغيل.
- وجود كل Script تشغيلي واعتماديته المعلنة.
- عدم وجود ملفات مفقودة أو روابط مكسورة.
- نجاح Runtime Smoke Test في بيئة نظيفة.

### 14.2 اختبارات الاستبعاد

يجب التحقق آليًا من عدم وجود:

- مجلدات أو ملفات الاختبارات.
- Fixtures وMutation Briefs.
- Gold Standard والنتائج المرجعية.
- Build Scripts وأدوات التطوير غير التشغيلية.
- الأسرار والبيانات الحساسة غير المصرح بها.
- ملفات مؤقتة أو نسخ احتياطية أو ملفات نظام غير لازمة.

لا يكفي فحص أسماء الملفات وحدها؛ يجب فحص محتويات الأرشيف والملفات النصية والبيانات المضمنة بحثًا عن مواد محظورة أو مسارات إليها.

### 14.3 اختبارات الاستقلال

يجب اختبار Runtime في بيئة نظيفة لا تحتوي على شجرة Development، للتأكد من أنه لا يعتمد على مسارات مطور أو ملفات مجاورة.

## 15. التحقق من عدم تسرب مواد التأهيل

هذه بوابة أمنية مستقلة.

يجب أن تتضمن عملية الإصدار:

1. فحص قائمة محتويات Runtime مقابل تصنيفات الملفات.
2. البحث عن معرفات السيناريوهات السرية أو Expected Finding IDs أو Gold Labels عند الحاجة.
3. فحص الأرشيف بعد إنشائه، وليس المجلد قبل ضغطه فقط.
4. فحص الملفات النصية والـJSON والـYAML والـCSV والـLogs وأي ملفات أرشيف متداخلة.
5. التحقق من أن Evaluation Vault غير مركب أو متاح في بيئة وكيل التقييم.
6. توثيق نتيجة الفحص وإصدار قواعده وبصمته **بصيغة منقّحة (`Redacted Reporting`)** لا تطبع القيم السرية أو الأسطر المطابقة من Gold Standard في سجلات `CI` أو تقارير الفحص؛ ويُكتفى بتسجيل اسم الملف، ومعرّف القاعدة، والموقع، وتصنيف المطابقة.
7. توثيق حدود الفحص المبني على الأنماط (`pattern-based scan`)، ومراعاة احتمال الإفلات (`False Negative`) عند إعادة الصياغة أو الترميز (`base64`) أو الضغط المتداخل، واحتمال الإنذار الكاذب (`False Positive`) عند تشابه الأمثلة التوثيقية مع معرفات الاختبار.
8. فصل صلاحيات تشغيل فحص التسرب بحيث لا يحصل وكيل التشغيل أو التقييم على نسخة قواعد الفحص السرية أو قيم Gold Standard المستخدمة للمطابقة.

إذا تعذر إثبات عدم التسرب، تكون النتيجة `BLOCKED`، ولا يجوز توزيع Runtime على حملة التأهيل.

## 16. التوافق والإصدارات

### 16.1 إصدار المهارة

يجب أن تحمل Runtime وDevelopment artifacts هوية Skill واحدة وإصدار Skill واحدًا للمصدر الذي اشتُقت منه الحزمتان.

مثال تسمية:

```text
execution-plan-auditor-v2.1.0-runtime.zip
execution-plan-auditor-v2.1.0-development.zip
```

لا يعني اختلاف لاحقة `runtime` و`development` أن لديهما إصدارين مستقلين من منطق المهارة.

### 16.2 إصدارات مستقلة للأصول ذات دورة حياة خاصة

يجوز أن يكون لكل من التالي إصدار مستقل عند الحاجة:

- `skill_version`
- `build_policy_version`
- `runtime_manifest_version`
- `contract_version`
- `evaluation_suite_version`
- `gold_standard_version`
- `qualification_runner_version`

يجب تسجيل جميع الإصدارات ذات الصلة في Build Provenance وEvaluation Report.

### 16.3 متى يعاد بناء Runtime؟

يجب إعادة بناء Runtime عند تغيير أي ملف مصنف `RUNTIME_REQUIRED` أو `RUNTIME_SHARED`، أو عند تغيير اعتماد أو عقد يؤثر في التشغيل.

قد لا يتطلب تغيير اختبار تطويري غير تشغيلي إعادة إصدار Runtime، لكن يجب تحديث Development Artifact وسجل المصدر وإعادة الاختبارات المناسبة. وإذا أثر التغيير في تعريف القدرة أو مرجع الحكم أو معايير القبول، يجب تحديث تقييم المهارة وإعادة تقييم الأثر.

### 16.4 التغييرات غير المتوافقة

يجب تطبيق سياسة SemVer وإدارة التغيير المعتمدة في المنظومة. لا يجوز تقديم Runtime بعقد أو سلوك غير متوافق تحت إصدار قديم لمجرد أن التغيير في ملف مرجعي أو Script.

## 17. Build Provenance وRuntime Manifest

يجب أن يتضمن Runtime Manifest، بصيغة آلية قابلة للتحقق، على الأقل:

```json
{
  "skill_id": "example-skill",
  "skill_version": "1.0.0",
  "artifact_type": "runtime",
  "specification_version": "SCE-SKL-SEP-001@1.0.0",
  "skill_standard_reference": "SKL-STD-001@1.2.0",
  "source_revision": "<immutable-commit-or-tag>",
  "source_sha256_method": "canonical-sorted-tree-sha256",
  "source_sha256": "<sha256>",
  "artifact_sha256": "<sha256-of-final-runtime-archive>",
  "build_policy_version": "1.0.0",
  "build_tool_version": "<version>",
  "contract_version": "<version-or-not-applicable>",
  "evaluation_suite_version": "<version-or-not-assessed>",
  "gold_standard_version": "<version-or-not-assessed>",
  "files": [
    {
      "path": "SKILL.md",
      "classification": "RUNTIME_REQUIRED",
      "sha256": "<sha256>"
    }
  ],
  "excluded_classes": [
    "DEVELOPMENT_ONLY",
    "TEST_FIXTURE_PUBLIC",
    "TEST_FIXTURE_PRIVATE",
    "QUALIFICATION_PRIVATE",
    "BUILD_ONLY",
    "SECRET_OR_CREDENTIAL"
  ],
  "build_status": "PASS",
  "runtime_validation_status": "NOT_ASSESSED",
  "leakage_scan_status": "NOT_ASSESSED",
  "host_qualification_status": "NOT_ASSESSED",
  "qualification_status": "NOT_ASSESSED",
  "release_approval_status": "PENDING"
}
```

هذا مثال توضيحي وليس Schema كاملًا. يجب أن يعرّف عقد Runtime Manifest الحقول الإلزامية وقواعد التحقق ودلالات الحالات، مع الالتزام بما يلي:

- يجب التمييز بين بصمة ملف `runtime-manifest.json` نفسه وبصمة الأرشيف النهائي (`artifact_sha256`).
- يجب توثيق طريقة حساب `source_sha256` (`source_sha256_method`)، مثل `canonical-sorted-tree-sha256` أو بصمة أرشيف المصدر الموحّد، لضمان قابلية المقارنة وإعادة البناء.
- يجب ربط البصمة بملف Manifest واضح، وأن تمنع سياسة الإصدار تعديل المحتوى بعد إنشاء البصمة دون إعادة إصدارها.

## 18. توزيع الصلاحيات والتحكم في الوصول

| الأصل | Runtime Agent | Developer | Qualification Owner | Independent Reviewer |
|---|---|---|---|---|
| Runtime Package | Read | Read | Read | Read |
| Source Runtime Files | لا وصول مباشر مطلوب | Write | Read عند الحاجة | Read عند الحاجة |
| Build Scripts / Policy | No Access | Write | Read-only عند الحاجة | Read-only |
| Development Tests | No Access | Write | Read/Execute | Read |
| Public Fixtures | No Access أثناء التشغيل | Write | Read/Execute | Read |
| Gold Standard | MUST NOT ACCESS | No Access by default | Controlled Write/Read | Controlled Read |
| Raw Agent Outputs | لا يحق تعديلها بعد الإرسال | Read حسب الصلاحية | Read | Read |
| Adjudication Results | No Access | No Access by default | Controlled Write | Controlled Review |
| Release Approval Record | Read-only if published | Propose | Evidence input | Review/Approve per authority |

يجب تطبيق Least Privilege. ولا يجوز أن تمنح حزمة Runtime صلاحية الوصول إلى Qualification Vault أو مستودع تطوير لمجرد أن ذلك أسهل في الإعداد.

## 19. فصل حالات الجودة والاعتماد

يجب ألا تُدمج الحالات التالية في حالة واحدة:

| الحالة | ما الذي تثبته؟ | ما الذي لا تثبته؟ |
|---|---|---|
| `SOURCE_VALIDATED` | سلامة بنية المصدر ومراجعه وتصنيف ملفاته ضمن الاختبارات المنفذة | لا تثبت Runtime قابلًا للتوزيع |
| `RUNTIME_BUILT` | إنشاء Runtime Artifact من المصدر المحدد | لا تثبت أن الحزمة مكتملة أو آمنة |
| `RUNTIME_VALIDATED` | اجتياز فحوص الإكمال والاستبعاد والعقود وSmoke Tests المحددة | لا تثبت دقة أحكام الوكيل |
| `PACKAGE_TESTED` | نجاح اختبارات الحزمة المعلنة | لا يثبت السلوك في كل Host |
| `BEHAVIORALLY_EVALUATED` | تنفيذ مجموعة تقييم محددة واحتساب نتائجها | لا يعني تلقائيًا بلوغ العتبات أو الاعتماد |
| `BEHAVIORALLY_QUALIFIED` | اجتياز معايير التأهيل المعتمدة ضمن النطاق والبيئات المحددة | لا يثبت صحة المهارة في كل سياق غير مختبر |
| `HOST_QUALIFIED` | نجاح اختبارات المضيف المحدد وإصداره وبيئته | لا يثبت التوافق مع Host آخر |
| `RELEASE_APPROVED` | صدور قرار اعتماد من صاحب الصلاحية بعد قبول الأدلة | لا يمنح صلاحية تنفيذ مشاريع أو إجراءات خارج نطاق المهارة |

يجب أن تستخدم الحزمة حالة مستقلة لكل مجال. لا يجوز أن يؤدي `RUNTIME_VALIDATED` إلى `BEHAVIORALLY_QUALIFIED` تلقائيًا.

## 20. إدارة التغيير والانحدار

عند تغيير أي ملف، يجب تحديد أثره حسب التصنيف:

| نوع التغيير | الفحص المطلوب |
|---|---|
| Runtime instruction / reference / contract | Runtime build + reference/contract validation + relevant regression + behavioral impact analysis |
| Development tool only | Development tests + build pipeline regression |
| Test fixture / scenario | Scenario integrity + expected outcome review + benchmark version update |
| Gold Standard | Independent re-adjudication + dataset version/hash update + metric comparability review |
| Build Policy | Build pipeline tests + full runtime manifest comparison + security review |
| Host adapter/configuration | Host compatibility tests + supported-host matrix update |
| Output schema / Finding semantics | Contract compatibility + consumer impact + regression + requalification as required |

يجب المحافظة على سجل يبين الملفات التي تغيرت، وتصنيفها السابق والجديد، والأثر على Runtime والاختبارات ونتائج التأهيل السابقة.

لا يجوز إعادة استخدام نتائج تأهيل قديمة لإثبات نسخة جديدة إذا تغير سلوك Runtime أو معايير التقييم بما يؤثر في النتيجة.

## 21. بوابات القبول الخاصة بالفصل

يجب إكمال البوابات التالية قبل توزيع Runtime معتمد أو وصف الفصل بأنه مطبق.

| Gate | الاسم | شروط القبول الأساسية |
|---|---|---|
| SEP-G1 | Source Classification | كل الملفات مصنفة؛ المصدر موحد؛ لا توجد ملفات تشغيلية يتيمة أو مكررة |
| SEP-G2 | Runtime Build Integrity | البناء من مصدر مثبت؛ Allowlist ناجحة؛ Manifest وبصمات سليمة |
| SEP-G3 | Runtime Completeness | كل ملفات التشغيل والمراجع والعقود المطلوبة موجودة وتعمل في بيئة نظيفة |
| SEP-G4 | Development Exclusion | لا توجد اختبارات أو Fixtures أو Build-only files أو مواد خاصة داخل Runtime |
| SEP-G5 | Qualification Isolation | Gold Standard غير متاح لوكيل التشغيل/التقييم؛ صلاحيات الوصول مختبرة |
| SEP-G6 | Provenance & Reproducibility | مصدر البناء والأدوات والإصدارات والبصمات موثقة؛ قابلية إعادة البناء أو تفسير الاختلاف مثبتة |
| SEP-G7 | Host Validation | تثبيت وتشغيل Smoke Tests في كل Host معلن دعمه، أو توضيح أن Host Validation لم يُنفذ |
| SEP-G8 | Release Governance | سجل الإصدار والقيود والقرار والموافقة من الجهة المخولة مكتملة |

### 21.1 حالات البوابات

تستخدم الحالات:

- `PASS`
- `FAIL`
- `BLOCKED`
- `NOT_ASSESSED`
- `NOT_APPLICABLE` مع مبرر معتمد
- `CONDITIONALLY_APPROVED` ضمن شروط وحدود مكتوبة ولا تعادل الاعتماد الكامل. يجب أن تستوفي هذه الحالة:
  1. صدورها عن `Release Approver` المخول مع تسجيل المبرر والمخاطر المقبولة وخطة الإغلاق.
  2. تحديد تاريخ انتهاء أو مراجعة إلزامي (`expiration / review date`) لا يبقى مفتوحًا دون أجل.
  3. **حظر منحها** للبوابات الأمنية أو بوابات منع التسرب الحرجة (`SEP-G4` عند وجود أسرار أو مواد تطوير محظورة، و`SEP-G5` الخاصة بعزل `Gold Standard`).

وجود وثيقة أو Script أو نتيجة اختبار لا يكفي وحده لحالة `PASS`. يجب أن يثبت الدليل تحقق شرط البوابة فعلًا.

### 21.2 مصفوفة تكييف البوابات حسب نوع المهارة (Applicability & Tailoring)

| البوابة | مهارة تعليمات ومراجع فقط (`Instructions-only`) | مهارة بأدوات تشغيلية (`Script-backed`) | مهارة دون حملة تأهيل `Gold Standard` |
|---|---|---|---|
| SEP-G1 | إلزامية | إلزامية | إلزامية |
| SEP-G2 | إلزامية | إلزامية | إلزامية |
| SEP-G3 | إلزامية (الروابط والمراجع) | إلزامية (المراجع + Scripts والاعتماديات) | إلزامية |
| SEP-G4 | إلزامية | إلزامية | إلزامية |
| SEP-G5 | `NOT_APPLICABLE` مع مبرر إن لم توجد بيانات تأهيل سرية | إلزامية عند وجود تأهيل سري | `NOT_APPLICABLE` مع مبرر وتصريح بأن المهارة غير مؤهلة سلوكيًا |
| SEP-G6 | إلزامية | إلزامية | إلزامية |
| SEP-G7 | إلزامية لكل Host معلن دعمه | إلزامية لكل Host معلن دعمه | إلزامية لكل Host معلن دعمه |
| SEP-G8 | إلزامية | إلزامية | إلزامية |

## 22. متطلبات حزمة الإصدار

يجب أن تحتوي حزمة الإصدار، بحسب ما يتم توزيعه، على:

1. Runtime Artifact.
2. Runtime Manifest.
3. Build Provenance.
4. `MANIFEST.sha256` أو آلية بصمات مكافئة (تغطي الأرشيف النهائي و`runtime-manifest.json` وتستبعد نفسها لتجنب دائرية البصمة `self-hash`).
5. README للاستخدام والتثبيت والقيود.
6. CHANGELOG وإصدار المهارة.
7. تقرير Runtime Validation.
8. تقرير استبعاد مواد التطوير والتأهيل (بصيغة منقّحة لا تكشف قيماً سرية).
9. بيان المضيفين وإصداراتهم التي تم اختبارها.
10. حالة التأهيل السلوكي والبيئات التي تم تقييمها.
11. حالة الاعتماد ومرجع القرار، أو التصريح الواضح بأن الاعتماد Pending.

يجب ألا تُوزع Development Package مع Runtime إلا إذا كان المستلم يحتاجها ومخولًا بها. ويجب تسمية نوع كل Artifact بوضوح.

## 23. متطلبات التحقق والاختبار

يجب أن تشمل استراتيجية التحقق، حسب انطباقها:

- Build Manifest Schema Tests.
- Classification Completeness Tests.
- Runtime Allowlist / Denylist Tests.
- Runtime Completeness Tests.
- Runtime Dependency Resolution Tests.
- Secret and Sensitive Data Scans.
- Qualification Leakage Tests.
- Archive Content Inspection.
- Runtime Smoke Tests in a clean environment.
- Build Reproducibility / Content Equivalence Tests.
- Host Installation and Invocation Tests.
- Regression Tests for packaging policy.
- Negative tests proving that unknown files, missing references and forbidden assets fail the build.

يجب أن تتضمن الاختبارات السلبية حالات يحاول فيها إدراج Gold Standard أو Fixture أو Developer Script أو ملف غير مصنف داخل Runtime، وأن يتأكد الاختبار من رفض البناء.

## 24. معايير الإخفاق والتوقف

يجب إيقاف بناء Runtime أو توزيعه عند تحقق أي مما يلي:

- ملف مطلوب للتشغيل مفقود.
- ملف ضمن المصدر غير مصنف.
- وجود Gold Standard أو مواد تأهيل سرية داخل Runtime.
- اكتشاف سر أو بيانات حساسة غير مصرح بها.
- فشل فحص مرجع أو عقد مطلوب.
- اختلاف إصدار Skill بين المصدر وRuntime Manifest.
- عدم القدرة على إثبات مصدر البناء أو بصمة الحزمة.
- اعتماد Runtime على مسار Development غير متاح في بيئة نظيفة.
- فشل Smoke Test مطلوب لبيئة مستهدفة معلنة.
- تعديل الحزمة بعد حساب البصمة دون إعادة تحقق.

إذا كان العائق متعلقًا بحملة التأهيل فقط، يجوز إصدار Runtime لغرض اختبار داخلي مقيد إذا سمحت سياسة الإصدار بذلك، لكن يجب أن يحمل حالة واضحة مثل `INTERNAL_TEST_ONLY — NOT BEHAVIORALLY QUALIFIED`، وألا يوصف بأنه إصدار معتمد.

## 25. تطبيق المواصفة على `execution-plan-auditor`

يوضح الجدول التالي مثالًا توضيحيًا لكيفية تطبيق المواصفة على المهارة `execution-plan-auditor@2.1.0` دون أن يكون ذلك شهادة اجتياز للمواصفة أو تأكيدًا لقائمة ملفات الإصدار الفعلي ما لم يُربط ببصمة وإصدار موثقين.

| المكون | التصنيف المقترح | Runtime | Development Package |
|---|---|---:|---:|
| `SKILL.md` | `RUNTIME_REQUIRED` | نعم | نعم |
| `references/criteria-catalog.json` | `RUNTIME_REQUIRED` | نعم | نعم |
| `profiles/profile-policy.json` | `RUNTIME_REQUIRED` | نعم | نعم |
| `references/gate-criteria-map.json` | `RUNTIME_REQUIRED` | نعم | نعم |
| `contracts/plan-audit-report.schema.json` | `RUNTIME_REQUIRED` | نعم | نعم |
| `validation/validate_audit_report.py` | `RUNTIME_SHARED` | نعم؛ لأنه أداة تشغيلية للتحقق من التقرير | نعم |
| Unit tests | `DEVELOPMENT_ONLY` | لا | نعم |
| `evaluation/run_scenario.py` | `DEVELOPMENT_ONLY` | لا | نعم |
| `evaluation/snapshot_readonly.py` | حسب الاستخدام؛ `RUNTIME_SHARED` فقط إن كان مطلوبًا في التدقيق الاعتيادي، وإلا `DEVELOPMENT_ONLY` | حسب إثبات الحاجة | نعم |
| Mutation Briefs | `TEST_FIXTURE_PRIVATE` | لا | لا ضمن الحزمة الاعتيادية؛ في بيئة التأهيل المعزولة فقط |
| Gold Standard / Expected Labels | `QUALIFICATION_PRIVATE` | لا | لا ضمن الحزمة التطويرية الاعتيادية؛ في Vault مستقل |
| Benchmark Metrics Engine | `DEVELOPMENT_ONLY` | لا | نعم |
| README التشغيل | `PUBLIC_DOCUMENTATION` | يجوز | نعم |
| RELEASE Qualification Report | `RELEASE_EVIDENCE` | اختياري وبنسخة منقحة | نعم |

**تنبيه تطبيقي:** التصنيف المقترح يجب أن يُراجع مع الاستخدام الفعلي لكل Script. لا يُدرج `validate_audit_report.py` في Runtime إلا إذا كان جزءًا من إجراء التحقق الذي يحتاجه وكيل التشغيل أو المضيف. لا يكفي أن يكون موجودًا في الحزمة الحالية لتبرير إدراجه.

كذلك فإن وجود السيناريوهات وMutation Briefs في الحزمة الكاملة لا يعني أن Gold Standard يجب أن يوجد في الحزمة نفسها. يجب حمايته في Qualification Vault منفصل وفق §11.

## 26. مصفوفة التتبع إلى `SKL-STD-001 v1.2.0`

هذه المصفوفة توضح العلاقة المقترحة مع المعيار المرجعي، ولا تدعي شهادة مطابقة رسمية.

| بند SKL-STD-001 | مجال العلاقة | تطبيق هذه المواصفة |
|---|---|---|
| §4.3–4.7 | الاستقلال، الأدلة، الاختصاص والقدرات المثبتة | فصل المستهلكين والمصادر وعدم ادعاء القدرة من وجود الملفات |
| §5 | دورة حياة المهارة | ربط التصميم والتنفيذ وQA والتأهيل والإصدار |
| §10 | Reference Management & Loading Policy | إدراج المراجع التشغيلية اللازمة فقط وضبط سياسة التحميل وإصداراتها |
| §11 | Execution Methodology & Lifecycle | فصل أدوات التنفيذ والتشغيل الفعلي عن أدوات البناء والتطوير |
| §12 | Evidence, Verification & Output Governance | حوكمة الأدلة والتحقق وفصل حالة المخرج عن الادعاء |
| §14 | Reference Package & Artifact Architecture | تصنيف بنية المصدر والمخرجات |
| §15 | SKILL.md — متطلبات نقطة الدخول | تضمين نقطة الدخول التشغيلية ومتطلبات التحميل |
| §16 | Integration Contracts | الحفاظ على إصدارات العقود والتحقق من توافقها |
| §17 | Quality Assurance & Test Strategy | اختبارات البناء والاستبعاد والتسرب والـRuntime |
| §18 | Acceptance Gates | بوابات فصل مستقلة وأدلة قابلة للتحقق |
| §19 | Documentation & Release Management | تسمية الحزم والإصدارات وManifest وChangelog |
| §20 | Change Management | تحليل أثر تغييرات Runtime وDevelopment وQualification |
| §21 | الاستثناءات والمخاطر المقبولة | ضبط `CONDITIONALLY_APPROVED` وحدود الاستثناءات ومدتها |
| §22 | Definition of Done | جعل الفصل وإثباته جزءًا من شروط الإكمال عندما ينطبق |
| §26 | Artifact Ownership & Output Contracts | ملكية المخرجات وعقود Manifests وBuild Provenance |
| §30 | Validation & Completion Semantics | طبقات التحقق وفصل حالة التنفيذ عن حالة التأهيل والاعتماد |
| §33 | Security, Trust & Permission Governance | عزل Gold Standard والأسرار ومواد التطوير وأقل صلاحية |
| §36 | Skill Evaluation & Calibration | فصل أدوات القياس عن Runtime ومنع تلوث التقييم |
| §37 | Reference Lifecycle Management | تتبع إصدارات المراجع ومصادرها وتقاعدها |
| §38 | Multi-Skill Orchestration & Coordination | توضيح حدود عدم شمول تنسيق عدة مهارات ضمن هذه المواصفة |
| §39 | Operations, Observability & Audit Trail | ربط الإصدار والبناء والتشغيل بإصداراتها وأدلتها |
| §40 | Governance, Publication & Conformance | حفظ قرار الاعتماد والاستثناءات والجهات المخولة |

## 27. Definition of Done

لا يعتبر فصل Runtime عن Development مكتملًا إلا بعد تحقق جميع البنود المنطبقة:

- [ ] يوجد Skill Source of Truth محدد وثابت الإصدار.
- [ ] كل ملف داخل المصدر مصنف.
- [ ] توجد سياسة Build Manifest وAllowlist واضحة.
- [ ] يمكن إعادة إنشاء Runtime من المصدر دون تعديل يدوي.
- [ ] يتضمن Runtime كل ما يحتاجه التشغيل ولا يعتمد على Development.
- [ ] لا يتضمن Runtime اختبارات أو Fixtures أو Build Tools غير تشغيلية.
- [ ] لا يتضمن Runtime Gold Standard أو بيانات تحكيم أو أسرارًا.
- [ ] توجد آلية فحص للأرشيف النهائي وليس مجلد Staging فقط.
- [ ] اختُبر Runtime في بيئة نظيفة.
- [ ] تم التحقق من إصدارات العقود والمراجع.
- [ ] توجد Runtime Manifest وبصمات SHA-256.
- [ ] توجد Build Provenance قابلة للتتبع.
- [ ] عُزل Qualification Vault عن وكلاء التشغيل والتقييم.
- [ ] اختُبرت صلاحيات الوصول إلى مواد التأهيل.
- [ ] فشل بناء الحزمة عند إدراج ملف غير مصنف أو ممنوع.
- [ ] تم توثيق ما إذا كان كل Host معلن مدعومًا قد اختُبر فعلًا.
- [ ] فُصلت حالة بناء Runtime عن حالة التأهيل السلوكي والاعتماد.
- [ ] تم اعتماد بوابات الفصل المنطبقة أو تسجيل القيود المسموح بها رسميًا.

## 28. نموذج قرار تطبيق المواصفة

يُستكمل لكل مهارة يراد فصل Runtime عنها:

| الحقل | القيمة |
|---|---|
| Skill ID / Name | `PENDING` |
| Skill Version | `PENDING` |
| Source Revision | `PENDING` |
| Build Policy Version | `PENDING` |
| Runtime Artifact Path | `PENDING` |
| Development Package Path | `PENDING` |
| Qualification Vault Reference | `PENDING / NOT APPLICABLE` |
| Runtime Manifest SHA-256 | `PENDING` |
| Source SHA-256 | `PENDING` |
| Runtime Validation Result | `NOT ASSESSED` |
| Qualification Leakage Scan | `NOT ASSESSED` |
| Host Validation | `NOT ASSESSED` |
| SEP-G1…SEP-G8 | `NOT ASSESSED` |
| Exceptions | `NONE RECORDED / PENDING REVIEW` |
| Technical Reviewer | `PENDING` |
| Release Approver | `PENDING` |
| Decision | `PENDING — APPROVE / REJECT / DEFER` |
| Approval Reference | `PENDING` |
| Approval Date | `NOT ASSIGNED` |

## 29. إدارة الوثيقة وتغييرها

1. يجب أن تحمل هذه المواصفة إصدارًا مستقلًا عن `SKL-STD-001` وعن إصدارات المهارات.
2. يجب أن يسجل كل تغيير في CHANGELOG أو سجل تغيير مكافئ.
3. أي تغيير في تعريف Runtime أو Development أو Qualification، أو في قواعد منع التسرب، أو في شروط بوابات الفصل، يجب أن يخضع لمراجعة أثر.
4. يجب ألا يؤدي تحديث هذه المواصفة إلى تغيير حزم موجودة تلقائيًا؛ يجب إجراء تقييم أثر لكل مهارة وحزمة متأثرة.
5. يجب الاحتفاظ بإصدار المواصفة الذي استُخدم في كل عملية بناء وتقييم حتى يمكن تفسير النتائج التاريخية.
6. لا يجوز وصف الوثيقة بأنها `Approved` أو `Effective` قبل استكمال قرار الاعتماد وتسجيل المرجع والتاريخ والجهة المخولة.

## 30. سجل التغييرات

| الإصدار | التاريخ | التغيير | الحالة |
|---|---|---|---|
| `1.0.0` | `2026-12-27` | الإصدار الأول: تعريف فصل Runtime وDevelopment وQualification، وتصنيف الملفات، وقواعد البناء والتحقق والتوزيع | `Draft — Proposed` |
| `1.0.0` (تنقيح مسودة) | `2027-01-01` | تصحيح مصفوفة التتبع مع `SKL-STD-001 v1.2.0` وتوثيق بصمته، فصل `TEST_FIXTURE_PUBLIC/PRIVATE`، إخراج `evaluation-vault/` من شجرة المصدر المرجعية، إضافة قواعد `Redacted Reporting` لفحص التسرب، استكمال حقول `Runtime Manifest`، ضبط `CONDITIONALLY_APPROVED` ومصفوفة التكييف، تقوية البناء الحتمي، وتوحيد اللغة المعيارية والمصطلحات | `Draft — Proposed` |

---

## 31. القرار المقترح

اعتماد هذه الوثيقة بوصفها مواصفة مكملة لتنظيم طريقة بناء وتوزيع حزم المهارات، بحيث تكون:

- الحزمة المصدرية هي مصدر الحقيقة.
- Runtime Artifact ناتجًا مشتقًا من المصدر بعملية بناء قابلة للتحقق.
- Development Domain مسؤولًا عن التطوير والاختبارات والبناء.
- Qualification Domain مسؤولًا عن بيانات التقييم المرجعية والتحكيم وقياس الدقة، مع ضوابط وصول مستقلة.
- حالة بناء Runtime منفصلة عن التأهيل السلوكي واعتماد الإصدار.

**الحالة الحالية:** `PROPOSED — FORMAL APPROVAL PENDING`.
