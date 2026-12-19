# Frontend Skills — Architecture & Gap Analysis

**Document ID:** FSA-GAP-001  
**Version:** 1.0.0  
**Assessment date:** 2026-12-18  
**Source package:** `my-skills-main.zip`  
**Scope:** `my-skills-main/frontend-skills/`  
**Status:** Proposed architecture and remediation baseline  
**Language:** Arabic, with canonical English technical terms

---

## 1. الغرض من الوثيقة

تهدف هذه الوثيقة إلى تقييم مجموعة مهارات Frontend الثماني باعتبارها منظومة من حزم التدقيق المتخصصة، وليس باعتبارها ملفات `SKILL.md` منفصلة فقط.

وتغطي أربعة أهداف:

1. توثيق الفروقات الفعلية في بنية الحزم ومحتوياتها وطريقة تشغيلها.
2. تحديد فجوات الاتساق بين المهارات، خصوصًا كتالوجات المعايير وسياسة تحميل `references` والاختبارات والقوالب.
3. حسم حدود المسؤولية والتداخل بين المهارات، وتحديد مالك كل نوع من الاكتشافات.
4. تعريف معيار معماري مستهدف وخطة تطوير قابلة للتنفيذ والتحقق.

هذه الوثيقة **لا تنفذ تعديلات على المهارات الثماني**. إنها تحدد القرارات والتغييرات المطلوبة قبل التنفيذ.

## 2. المنهجية وحدود الاستنتاج

تم فحص محتويات الأرشيف وبنية الملفات، مع مراجعة مؤشرات تشغيلية في ملفات `SKILL.md`، منها تعليمات النطاق، وسير العمل، والإحالات إلى المراجع، ووجود الكتالوجات والقوالب والاختبارات والسكربتات.

### 2.1 تصنيف نتائج الفحص

| التصنيف | المعنى |
|---|---|
| موجود | الملف أو المفهوم ظاهر في الحزمة |
| موجود ومربوط | توجد إحالة تشغيلية أو خطوة واضحة لاستخدامه |
| موجود جزئيًا | التغطية موزعة أو لا تفصل المسؤوليات بوضوح |
| غير موجود في الأرشيف | لم يظهر الملف/المجلد في البنية المفحوصة |
| يحتاج تحققًا دلاليًا | وجود الملف لا يثبت كفاية محتواه أو صحته |
| لا ينطبق | ليس مطلوبًا من طبيعة المهارة |

### 2.2 حدود التقييم

- وجود `criteria-catalog.md` لا يثبت أن جميع المعايير صحيحة أو حديثة.
- غياب ملف بهذا الاسم لا يثبت غياب المعايير؛ فقد تكون موزعة في ملفات أخرى.
- وجود Test Cases لا يثبت أنها نُفذت أو اجتازت.
- وجود `VALIDATION.md` أو `MANIFEST` لا يثبت وحده أن التحقق أُعيد على النسخة الحالية.
- لم يُجرَ هنا تدقيق حي لتطبيق Frontend أو تنفيذ اختبارات تشغيلية على مشاريع مستخدمة لهذه المهارات.
- التصنيف أدناه هو تقييم لبنية الحزم ووضوح تعليماتها، وليس شهادة امتثال WCAG أو حكمًا نهائيًا على جودة كل أداة.

---

## 3. جرد المهارات الثماني

| المعرّف | اسم المهارة | المسؤولية الأساسية |
|---|---|---|
| FE-01 | `ui-design-principles-auditor` | مبادئ التصميم البصري، التناسق، التسلسل الهرمي، العلاقات البصرية |
| FE-02 | `usability-heuristics-auditor` | قابلية الاستخدام، المهام، الرحلات، التفاعل وفق Heuristics |
| FE-03 | `design-system-tokens-auditor` | بنية Design Tokens، المراجع، الثيمات، الاستهلاك والحوكمة |
| FE-04 | `responsive-layout-auditor` | التخطيط المكاني، إعادة التدفق، نقاط الانتقال، التكيف |
| FE-05 | `typography-readability-auditor` | أنظمة الطباعة، النصوص، القراءة، RTL والنصوص المختلطة |
| FE-06 | `color-contrast-auditor` | حساب وفحص التباين اللوني وفق المتطلبات ذات الصلة |
| FE-07 | `forms-ux-auditor` | تجربة النماذج والحقول والتحقق والإرسال والتعافي |
| FE-08 | `motion-microinteractions-auditor` | الحركة والانتقالات والتغذية الراجعة الحركية وReduced Motion |

### 3.1 الجرد البنيوي للملفات

الأعداد التالية تعني ملفات ظاهرة في الأرشيف ضمن المجلدات المعنية، ولا تعني مستوى الجودة.

| المهارة | SKILL.md | References | Templates | Tests/QA | Scripts/Tools | توثيق الحزمة |
|---|---:|---:|---:|---:|---:|---|
| UI Design Principles | 1 | 6 | 0 مستقل | سيناريوهات تحقق | 3 scripts | CHANGELOG |
| Usability Heuristics | 1 | 7 + 10 ملفات H1–H10 | 4 | QA + Calibration | Validator | README + CHANGELOG |
| Design System Tokens | 1 | 13 | قالب تقرير ضمن References | Unit Tests | Scanner | README + CHANGELOG + VALIDATION |
| Responsive Layout | 1 | 6 | 4 | Acceptance + Scenarios + Validator | Validator | README + CHANGELOG + Validation Report |
| Typography | 1 | 7 | 0 ظاهر في المسار المشار إليه داخل SKILL | Acceptance Suite | لا يظهر Script مستقل | README + CHANGELOG + VERSION + MANIFEST |
| Color Contrast | 1 | 1 | 0 | لا يظهر مجلد Tests | Contrast Calculator | لا يظهر README/CHANGELOG |
| Forms UX | 1 | 5 | 4 | Acceptance + Expected Findings + Scenarios | لا يظهر Script مستقل | README + CHANGELOG |
| Motion | 1 | 5 + Workflows | 4 | Test Cases + FP/FN Cases | لا يظهر Script مستقل | README + CHANGELOG + PACKAGE_MANIFEST |

**ملاحظة تصحيحية مهمة:** ملف Typography `SKILL.md` يشير إلى `assets/templates/coverage-matrix.md`، لكن هذا المسار غير ظاهر في الأرشيف المفحوص. يجب اعتباره Broken Reference إلى أن يُصلح المسار أو يُضاف الملف. لا يجوز افتراض أن القالب موجود في مكان آخر.

### 3.2 ملفات مرجعية بارزة لكل مهارة

#### FE-01 — UI Design Principles

- `references/audit-modules.md`
- `references/ui-principles-checklist.md`
- `references/standards-and-references.md`
- `references/platform-guidelines.md`
- `references/report-examples.md`
- `references/validation-scenarios.md`
- `references/contrast-contract.schema.json`

الملاحظة: توجد قائمة تحقق ووحدات تدقيق ومراجع وأمثلة وسيناريوهات تحقق، لكن لا يوجد ملف مستقل باسم Criteria Catalog أو قالب مستقل ضمن مجلد Templates.

#### FE-02 — Usability Heuristics

- `references/audit-method-by-source.md`
- `references/audit-coverage-model.md`
- `references/evidence-standard.md`
- `references/severity-priority-model.md`
- `references/ui-state-guidelines.md`
- `references/accessibility-boundaries.md`
- `references/audit-checklist.md`
- `references/nng-heuristics/heuristic-01.md` إلى `heuristic-10.md`
- `templates/audit-report.md`
- `templates/coverage-registry.md`
- `templates/finding-template.md`
- `templates/remediation-plan.md`
- `qa/calibration-cases.md`
- `qa/quality-gates.md`
- `qa/validate_package.py`

الملاحظة: بنية معيارية قوية قائمة على ملف مستقل لكل Heuristic، مع تغطية وEvidence وSeverity وQA.

#### FE-03 — Design System Tokens

- `references/token-taxonomy-checklist.md`
- `references/dtcg-2025.10-review-guide.md`
- `references/reference-sources.md`
- `references/platform-adapters.md`
- `references/hardcoded-and-exceptions.md`
- `references/themes-and-contexts.md`
- `references/scoring-and-gates.md`
- `references/finding-schema.json`
- `references/scanner-usage.md`
- `references/report-template.md`
- `scripts/token_audit_scan.py`
- `tests/test_token_audit_scan.py`

الملاحظة: كتالوج التغطية موزع بحسب Taxonomy ومصادر المعيار والمنصة والثيمات والاستثناءات، وليس ملفًا واحدًا جامعًا. هذا مقبول إذا كان `SKILL.md` يحدد مصدر الحقيقة لكل مجال.

#### FE-04 — Responsive Layout

- `references/standards-and-measurement.md`
- `references/platform-profiles.md`
- `references/audit-methodology.md`
- `references/test-catalog.md`
- `references/evidence-and-classification.md`
- `references/audit-checklist.md`
- `templates/audit-report.md`
- `templates/finding-template.md`
- `templates/remediation-plan.md`
- `templates/responsive-test-matrix.md`
- `tests/acceptance-criteria.md`
- `tests/test-scenarios.md`
- `tests/validate_package.py`

الملاحظة: فصل واضح نسبيًا بين Standards وPlatform Profiles وTest Catalog وEvidence.

#### FE-05 — Typography & Readability

- `references/standards-and-guidance.md`
- `references/platform-guidance.md`
- `references/arabic-rtl-guide.md`
- `references/audit-protocol.md`
- `references/audit-checklist.md`
- `references/evidence-and-findings.md`
- `references/severity-and-priority.md`
- `tests/acceptance-suite.md`

الملاحظة: `SKILL.md` يميز بين المتطلبات المعيارية والتوصيات التصميمية ويخصص إجراءً للعربية وRTL. لكن مسار `assets/templates/coverage-matrix.md` المشار إليه غير موجود في الأرشيف.

#### FE-06 — Color Contrast

- `references/wcag-contrast-reference.md`
- `scripts/check_contrast.py`

الملاحظة: المهارة تمتلك مرجعًا حسابيًا وأداة متخصصة، لكن تغليف عملية التدقيق أقل تفصيلًا من بقية المهارات: لا تظهر قوالب أو اختبارات مستقلة أو سياسة تحميل مرجعية مفصلة في بنية الحزمة.

#### FE-07 — Forms UX

- `references/audit-model.md`
- `references/criteria-catalog.md`
- `references/evidence-and-testing.md`
- `references/severity-scoring-readiness.md`
- `references/audit-checklist.md`
- `templates/final-report.md`
- `templates/finding-record.md`
- `templates/form-inventory.md`
- `templates/test-matrix.md`
- `tests/acceptance-tests.md`
- `tests/expected-findings.md`
- `tests/reference-scenarios.md`

الملاحظة: من أوضح الأمثلة على فصل كتالوج المعايير عن قائمة التشغيل، وربط المعيار بالاختبار والدليل والنتيجة.

#### FE-08 — Motion & Micro-interactions

- `references/wcag-motion-criteria.md`
- `references/motion-taxonomy.md`
- `references/motion-design-guidance.md`
- `references/evidence-confidence-severity.md`
- `references/audit-checklist.md`
- `workflows/project-discovery.md`
- `workflows/runtime-testing.md`
- `workflows/reduced-motion-testing.md`
- `workflows/finding-validation.md`
- `templates/audit-report-template.md`
- `templates/finding-template.md`
- `templates/motion-inventory-template.md`
- `templates/remediation-plan-template.md`
- `tests/test-cases.md`
- `tests/expected-findings.md`
- `tests/false-positive-negative-cases.md`

الملاحظة: فصل مفيد بين معايير الحركة المعيارية وتصنيف الحركة وإرشادات التصميم وسير العمل التشغيلي.

---

## 4. مقارنة تشغيل SKILL.md وسياسة تحميل References

### 4.1 النتيجة العامة

| المهارة | طريقة الإحالة/التحميل الظاهرة | التقييم البنيوي |
|---|---|---|
| UI Design | إحالات إلى الملفات في مراحل الوحدات والقائمة التفصيلية | موجودة، لكن لا تظهر سياسة تحميل موحدة بوضوح |
| Usability | ملفات H1–H10 ومراجع محددة عند مراحل التقييم والتغطية | قوية وممرحلة؛ يستحسن إضافة Reference Loading Matrix صريحة |
| Design System | إحالات مباشرة إلى ملفات متخصصة، مع فهرس مراجع | واضحة، وتحتاج تصنيف إلزامي/شرطي/مرحلي |
| Responsive | مراجع مرتبطة بالمراحل مع فهرس في نهاية SKILL | جيدة؛ يلزم بيان ما يجب تحميله أولًا |
| Typography | Reference Loading/إحالات حسب مراحل البروتوكول | جيدة من حيث المبدأ؛ مع Broken Reference للقالب |
| Color Contrast | إحالة مباشرة إلى مرجع WCAG | غير كافية كسياسة تشغيل مفصلة |
| Forms UX | قسم صريح يحدد دائمًا/عند بناء المعايير/قبل الاختبار/قبل التصنيف | النموذج المرجعي الأفضل |
| Motion | Workflow Files ومراجع مرتبطة بخطوات محددة | جيدة جدًا؛ يلزم توحيد مصفوفة التحميل |

### 4.2 القرار المعماري

يجب أن يحتوي كل `SKILL.md` على قسم موحد بعنوان:

`Reference Loading Policy`

ويجب أن يصنف كل ملف مرجعي وفق واحد من الأنواع التالية:

| النوع | متى يُحمّل؟ | مثال |
|---|---|---|
| Always Required | في بداية كل تدقيق | Audit Model / Scope Model |
| Scope-Conditional | عند وجود نطاق معين | Arabic RTL Guide |
| Stage-Required | قبل مرحلة محددة | Evidence Model قبل إصدار Finding |
| Tool-Required | قبل استخدام أداة | Scanner Usage قبل تشغيل Scanner |
| Output-Required | قبل إنتاج مخرج | Report Template قبل التقرير |
| Optional | عند الحاجة إلى تفسير حالة خاصة | Examples |

لكل إحالة يجب تحديد: المسار الدقيق، سبب التحميل، التوقيت، شرط الانطباق، وهل الملف مصدر الحقيقة أم إرشاد مساعد.

لا يُطلب تحميل جميع المراجع في بداية التدقيق. يجب تحميل الحد الأدنى اللازم في المرحلة المناسبة، مع ضمان عدم إصدار Finding قبل قراءة مصادر المعايير والأدلة ذات الصلة.

### 4.3 قاعدة التعامل مع المراجع

- لا يُسمح بذكر مسار غير موجود.
- يجب أن تكون أسماء الملفات والمسارات حساسة لحالة الأحرف ومتطابقة مع الأرشيف.
- يجب أن تكون لكل Reference وظيفة واحدة معلنة، أو أن يوضح الملف أقسامه ومسؤولياته.
- يجب التمييز بين Standard/Normative Requirement وDesign Guidance وHeuristic وProject-Specific Requirement.
- يجب تسجيل الإصدار أو تاريخ التحقق للمصادر الخارجية المتغيرة.
- إذا تعذر تحميل مرجع إلزامي، تتوقف المرحلة المتأثرة أو تسجل `Blocked / Needs Verification`؛ لا يتم تعويضه بالتخمين.

---

## 5. مقارنة Criteria Catalogs — كتالوجات المعايير

### 5.1 لا تفرض اسم ملف موحدًا على جميع المهارات

وجود `criteria-catalog.md` في Forms UX لا يعني أن كل مهارة يجب أن تمتلك ملفًا بهذا الاسم تحديدًا. المطلوب هو وجود **مصدر حقيقة واضح وقابل للتتبع لمعايير التدقيق**.

الأشكال المقبولة:

- Catalog واحد: مناسب عندما تكون المعايير مترابطة ومحدودة.
- Catalog موزع حسب Domains: مناسب عندما تكون المهارة متعددة المجالات.
- Heuristic Library: مناسب عندما يكون لكل مبدأ مرجع مستقل.
- Standards + Test Catalog: مناسب عندما يجب فصل المتطلب المعياري عن حالة الاختبار.
- Algorithmic Rules Catalog: مناسب للمهارات ذات القواعد الحسابية.

### 5.2 البنية المطلوبة لكل Criterion

كل معيار أو قاعدة تدقيق يجب أن يملك، حيثما ينطبق:

| الحقل | الغرض |
|---|---|
| `criterion_id` | معرف ثابت لا يتغير بتغير صياغة النص |
| `title` | اسم المعيار |
| `description` | ما الذي يطلبه أو يقيسه |
| `source` | المصدر الرسمي/المعياري/التصميمي |
| `source_version` | الإصدار أو تاريخ التحقق |
| `normativity` | Normative / Advisory / Heuristic / Project Rule |
| `applicability` | شروط الانطباق |
| `platform_scope` | المنصات التي ينطبق عليها |
| `test_method` | طريقة التحقق |
| `acceptable_evidence` | الأدلة المقبولة |
| `pass_condition` | شرط النجاح |
| `fail_condition` | شرط الفشل |
| `not_applicable_rule` | متى يجوز N/A |
| `limitations` | القيود والحالات غير القابلة للتحقق |
| `related_criteria` | روابط إلى معايير ذات صلة دون نسخها |

ليس مطلوبًا أن تكون كل الحقول إلزامية لكل نوع معيار، لكن يجب أن يوضح الكتالوج الحقول غير المنطبقة وأسبابها.

### 5.3 قرارات خاصة بكل مهارة

| المهارة | القرار |
|---|---|
| UI Design | إنشاء `design-principles-catalog.md` أو إعادة تنظيم `ui-principles-checklist.md` ليصبح مصدر معايير معرفًا، مع فصل checklist التنفيذية |
| Usability | الإبقاء على ملفات H1–H10 كمكتبة مبادئ؛ إضافة Registry يربط Heuristic ID بالاختبارات والأدلة والنتائج |
| Design System | الإبقاء على Taxonomy وDTCG Guide والمراجع المتخصصة؛ إنشاء فهرس Criteria Registry موحد يربطها ولا يكرر محتواها |
| Responsive | الإبقاء على `test-catalog.md` وفصل المعايير المعيارية في `standards-and-measurement.md`؛ توضيح العلاقة بين Criterion وTest Case |
| Typography | إنشاء `typography-criteria-catalog.md` أو Registry مكافئ يربط WCAG والمتطلبات المنصية والتوصيات، مع الحفاظ على فصلها |
| Color Contrast | توسيع المرجع إلى Catalog منظم أو إضافة `contrast-criteria-catalog.md` يربط معيار التباين بنوع المحتوى والقياس والدليل والقيود |
| Forms UX | الإبقاء على `criteria-catalog.md` باعتباره مصدر الحقيقة؛ فصل Checklist التشغيلية عنه |
| Motion | الإبقاء على `wcag-motion-criteria.md` للمعايير و`motion-taxonomy.md` للتصنيف؛ إضافة Registry يربط كل معيار بحالات الاختبار والأدلة |

---

## 6. حسم التداخلات وحدود المسؤولية بين المهارات

هذا القسم ملزم عند تنفيذ التطوير. الهدف ليس إزالة التداخل الطبيعي، بل منع التكرار والتضارب وتعدد مالكي الحكم النهائي.

### 6.1 مبدأ Ownership

لكل Finding:

- مهارة واحدة فقط هي **Primary Owner**، وهي المسؤولة عن المعيار والحكم النهائي.
- يمكن أن ترتبط به مهارات أخرى كـ `Related Findings` أو `Contributing Observations`.
- لا تنشئ المهارة غير المالكة Finding مكررًا إذا كان الاكتشاف نفسه يقع بوضوح ضمن اختصاص مهارة أخرى.
- إذا ظهر أثر ثانوي مختلف، يمكن إنشاء Finding مستقل بشرط اختلاف معيار الحكم أو الأثر أو المعالجة.
- لا تُنقل ملكية Finding لمجرد أن أكثر من مهارة تستطيع ملاحظته.

### 6.2 مصفوفة حسم التداخلات

| مجال التداخل | المالك الأساسي | دور المهارة الأخرى | قاعدة الفصل |
|---|---|---|---|
| Visual hierarchy / alignment / proximity / Gestalt | UI Design | Usability قد تذكر أثره على فهم المهمة | UI تحكم على التكوين البصري؛ Usability تحكم على أثره في إنجاز المهمة |
| User control / feedback / error prevention / recovery | Usability | UI قد تسجل وضوح العرض البصري فقط | الحكم على قابلية الاستخدام والرحلة لـ Usability |
| Design Token definition / alias / reference / theme architecture | Design System Tokens | UI قد ترصد عدم الاتساق الظاهر | Tokens تملك السبب البنيوي؛ UI تملك الأثر البصري فقط إذا كان له أثر مستقل |
| Token adoption / hardcoded values | Design System Tokens | UI لا تعيد إصدار Finding عن نفس القيمة المباشرة | لا تعتبر القيمة Hardcoded مشكلة تلقائيًا دون قاعدة واستثناءات معلنة |
| Breakpoints / grid / container / overflow / viewport reflow | Responsive Layout | Typography تفحص أثر ذلك على عرض النص | Responsive تملك التخطيط؛ Typography تملك سلامة النص وقابليته للقراءة |
| Text wrapping / line length / line height / font fallback | Typography | Responsive تملك حاوية التخطيط فقط | Typography تملك النص والخط؛ Responsive تملك قيود الحاوية |
| Arabic shaping / bidi / mixed-direction text | Typography | Responsive أو UI تسجلان أثرًا مرئيًا تابعًا | Typography هي المالك الأساسي لتشكيل النص واتجاهه داخل النص |
| Foreground/background contrast ratio | Color Contrast | UI تحيل الزوج اللوني إلى أداة التباين | Color Contrast تملك الحساب والحكم العددي؛ UI لا تصدر حكم WCAG بديلًا |
| Visual emphasis / non-color hierarchy | UI Design | Color Contrast لا تقيس التسلسل البصري | لا تخلط التباين الرياضي بالتباين الإدراكي العام |
| Form field semantics / labels / validation / submission / recovery | Forms UX | Usability تفحص الرحلة الأشمل | Forms تملك تفاصيل النموذج؛ Usability تملك أثر النموذج داخل المهمة الكاملة |
| Form layout / responsive behavior | Responsive Layout | Forms تسجل قابلية إكمال النموذج | Responsive تملك التخطيط؛ Forms تملك سلوك الإدخال والتحقق |
| Form text readability | Typography | Forms تسجل أثر القراءة على إكمال الحقول | Typography تملك الطباعة؛ Forms تملك سلوك النموذج |
| Focus/hover/pressed state animation and transition | Motion | UI أو Forms تملك معنى الحالة وسلوكها الوظيفي | Motion تملك الحركة؛ المهارة الأخرى تملك صحة الحالة/العملية |
| Reduced Motion / animation timing / motion trigger | Motion | Usability قد تذكر أثر الإلهاء أو التحكم | Motion تملك المعايير والسلوك الحركي؛ Usability تملك أثر المهمة إذا كان مستقلًا |
| Motion tokens / duration tokens / easing tokens | Design System Tokens للبنية | Motion للتحقق من الحركة الفعلية | Tokens تملك تعريف الرمز واستخدامه؛ Motion تملك السلوك الفعلي وجودته |
| WCAG accessibility cross-cutting | المهارة المتخصصة حسب المعيار | المهارات الأخرى تسجل Referral | لا تنشأ مهارة عامة حكمًا موازيًا على معيار متخصص دون تفويض |

### 6.3 قرارات إلزامية للتداخلات الستة الأكثر أهمية

#### القرار A — UI Design Principles مقابل Usability Heuristics

**الفصل النهائي:**

- UI Design: جودة التكوين البصري، التسلسل الهرمي، المحاذاة، التقارب، التكرار، Gestalt، الاتساق المرئي.
- Usability: قابلية التعلم، وضوح حالة النظام، التحكم، منع الخطأ، كفاءة المهمة، التعافي، توافق النظام مع توقعات المستخدم.

**مثال:** زر رئيسي لا يبرز بصريًا عن الأزرار الثانوية:

- UI Design Finding: ضعف التسلسل الهرمي البصري.
- لا تنشئ Usability Finding ثانية إلا إذا أثبت الاختبار أن المستخدم لا يستطيع تحديد الإجراء الأساسي أو يختار إجراءً خاطئًا.

#### القرار B — UI Design مقابل Design System Tokens

**الفصل النهائي:**

- Design System Tokens: المصدر البنيوي للقيمة، تعريف الرمز، alias، theme، reference، adoption، hardcoded exception.
- UI Design: النتيجة المرئية لاستخدام القيم في الشاشات.

**مثال:** أزرار متشابهة تستخدم قيم Radius مختلفة:

- إذا كان السبب غياب/تجاوز Token أو خلل Theme: Tokens هي Primary Owner.
- إذا كان السبب تطبيق تصميمي متعمد وغير متناسق دون خلل في نظام الرموز: UI Design هي Primary Owner.
- لا تسجل المهارتان Finding واحدة مرتين؛ اربط الأثر البصري بالسبب البنيوي.

#### القرار C — Responsive Layout مقابل Typography

**الفصل النهائي:**

- Responsive: عرض الحاويات، الأعمدة، breakpoints، overflow، reflow المكاني، viewport وsafe areas.
- Typography: خصائص الخط والنص، التشكيل، قياس السطر، line-height، text spacing، تكبير النص.

**مثال:** عند تكبير النص يحدث قص للمحتوى:

- Typography تملك فشل text resizing أو خصائص النص إذا كان النص نفسه لا يستجيب.
- Responsive تملك فشل الحاوية أو التخطيط في استيعاب النص المتضخم.
- إذا كان الفشل مركبًا، أنشئ Finding أساسيًا واحدًا وحدد contributing cause، أو Findingين فقط إذا ثبت وجود عيبين مستقلين.

#### القرار D — UI Design مقابل Color Contrast

**الفصل النهائي:**

- Color Contrast يملك قياس النسبة والحكم على المتطلبات ذات الصلة.
- UI Design يملك التمييز البصري والتسلسل والتأكيد غير المعتمد حصريًا على اللون.

**مثال:** نص رمادي فوق خلفية بيضاء:

- Color Contrast يحسب النسبة ويحدد النجاح/الفشل وفق نوع النص والشرط المنطبق.
- UI Design لا يعيد إصدار مخالفة تباين؛ يمكنه تسجيل أثر على الهرمية أو الاتساق إذا كان مستقلًا.

#### القرار E — Forms UX مقابل Usability

**الفصل النهائي:**

- Forms UX: الحقول، labels، hints، validation، field states، conditional/repeated fields، submit، server/network failure، recovery.
- Usability: المهمة الكاملة التي قد تشمل فتح النموذج، تعبئته، الانتقال بين الخطوات، مراجعة النتيجة، والتراجع.

**مثال:** رسالة خطأ لا توضح كيفية إصلاح الحقل:

- Forms UX تملك Finding على رسالة التحقق وإمكانية التعافي داخل النموذج.
- Usability لا تكررها إلا إذا كان هناك أثر أوسع مثبت على المهمة أو رحلة متعددة الشاشات.

#### القرار F — Design System Tokens مقابل Motion

**الفصل النهائي:**

- Tokens: هل توجد رموز حركة صحيحة، وهل أسماءها ومراجعها وثيماتها واستهلاكها سليمة؟
- Motion: هل الحركة الفعلية مناسبة، مفهومة، قابلة للتحكم، متوافقة مع Reduced Motion، وتحقق متطلبات الحركة؟

**مثال:** مدة انتقال معرفة كـ Token لكنها طويلة ومزعجة:

- Tokens قد تسجل أن الرمز معرف/مستهلك بطريقة صحيحة.
- Motion تملك الحكم على ملاءمة المدة وسلوك الحركة.
- صحة الرمز لا تعني صحة قرار التصميم.

### 6.4 سياسة الإحالة بين المهارات

تضاف آلية Referral موحدة:

```yaml
referral:
  target_skill: color-contrast-auditor
  reason: measured-contrast-required
  source_observation_id: UI-OBS-014
  evidence_refs:
    - screenshot-03
  status: requested
```

حالات الإحالة:

- `requested`
- `accepted`
- `not_applicable`
- `blocked`
- `completed`

لا يجوز للمهارة المحيلة أن تعرض نتيجة المهارة المستقبلة باعتبارها نتيجة مؤكدة قبل تنفيذ الفحص أو استلام نتيجة موثقة.

---

## 7. معيار الحزمة الموحد المستهدف — Frontend Skill Package Standard

لا يعني المعيار أن كل مهارة يجب أن تمتلك الملفات نفسها حرفيًا. بل يحدد القدرات والوثائق المطلوبة، ويسمح بتكييف أسماء الملفات وبنيتها.

### 7.1 الهيكل المرجعي المقترح

```text
<skill-name>/
├── SKILL.md
├── README.md
├── CHANGELOG.md
├── VERSION
├── references/
│   ├── scope-and-audit-model.md
│   ├── criteria-registry.md
│   ├── standards-and-sources.md
│   ├── platform-profiles.md
│   ├── evidence-and-verification.md
│   ├── severity-priority-confidence.md
│   ├── scoring-and-readiness.md
│   └── audit-checklist.md
├── templates/
│   ├── audit-report.md
│   ├── finding-template.md
│   └── remediation-plan.md
├── tests/
│   ├── acceptance-tests.md
│   ├── expected-findings.md
│   ├── false-positive-negative-cases.md
│   └── fixtures/
├── scripts/
└── PACKAGE_MANIFEST.md
```

هذا **هيكل مرجعي وليس قائمة ملفات إلزامية حرفيًا**. يجوز دمج ملفات أو فصلها أو حذف ما لا ينطبق، بشرط توثيق قرار عدم الانطباق وعدم ترك روابط مكسورة.

### 7.2 الحد الأدنى المطلوب من كل حزمة

| القدرة | إلزامية؟ | التفسير |
|---|---|---|
| Skill Identity & Scope | نعم | ما الذي تدققه المهارة وما الذي لا تدققه |
| Audit Workflow | نعم | خطوات تشغيل محددة |
| Criteria Source of Truth | نعم | كتالوج أو Registry أو مكتبة معايير مكافئة |
| Reference Loading Policy | نعم | متى وكيف تُحمّل المراجع |
| Applicability Rules | نعم | متى ينطبق المعيار ومتى يكون N/A |
| Evidence Model | نعم | متطلبات الإثبات والقيود |
| Finding Contract | نعم | بنية موحدة للاكتشاف |
| Severity/Priority/Confidence | نعم | فصل المفاهيم وقواعد الحكم |
| Platform/Project Profiles | حسب النطاق | يجب توثيق المنصات المدعومة وغير المدعومة |
| Templates | نعم وظيفيًا | قالب تقرير واكتشاف؛ يجوز تضمينهما داخل References |
| Tests/QA | نعم | حالات متوقعة واختبارات جودة المهارة |
| Scripts | عند الحاجة | لا تفرض أداة آلية على مهارة لا تحتاجها |
| README/CHANGELOG/VERSION | نعم للحزم القابلة للتوزيع | توثيق الإصدار والتغيير والاستخدام |
| Manifest/Integrity | موصى به | التحقق من الملفات والإصدارات |

### 7.3 بنية Finding الموحدة

يجب أن تتفق المهارات على الحقول المشتركة التالية، مع السماح بحقول تخصصية:

```json
{
  "finding_id": "FE-FIND-0001",
  "primary_skill": "responsive-layout-auditor",
  "related_skills": [],
  "criterion_id": "RESP-REFLOW-001",
  "title": "Content is clipped at the tested viewport",
  "status": "confirmed",
  "severity": "high",
  "priority": "P1",
  "confidence": "high",
  "applicability": "applicable",
  "scope_ref": "screen-or-route-id",
  "platform_profile": "web-desktop",
  "evidence": [],
  "reproduction_steps": [],
  "observed_result": "",
  "expected_result": "",
  "impact": "",
  "root_cause": "unknown",
  "remediation": "",
  "verification_status": "not_retested"
}
```

القيم هنا توضيحية لعقد البيانات، وليست Finding حقيقيًا.

### 7.4 قواعد التقييم

- `Severity` تقيس حجم الأثر.
- `Priority` تقيس ترتيب المعالجة.
- `Confidence` تقيس قوة الدليل.
- `Coverage` تقيس مقدار النطاق الذي تم تقييمه.
- `Readiness` حكم محدود بالنطاق الذي تم فحصه.
- `Score` لا يستخدم إلا إذا كانت معادلته ومقامه وأوزانه وحدود تفسيره موثقة.

لا يجوز:

- تحويل `Not Assessed` إلى Pass.
- اعتبار غياب Finding دليلًا على غياب العيوب.
- تخفيض Severity لمجرد انخفاض Confidence؛ بل يعرض كل منهما منفصلًا.
- احتساب `N/A` ضمن عدد المعايير الناجحة.
- جمع نسب تغطية غير متجانسة في Score واحد دون مبرر.

---

## 8. Project Type Profiles

يجب تطوير مفهوم Project Type Profiles كطبقة اختيار نطاق وتطبيق، لا كقائمة أسماء منصات فقط.

### 8.1 الأبعاد

1. **Product Type:** Web Application، Marketing Site، Dashboard، PWA، Mobile App، Desktop App، Design System، Embedded UI.
2. **Implementation Platform:** React، Vue، Angular، Svelte، Flutter، Android Native، iOS Native، Desktop Framework وغيرها.
3. **Rendering/Runtime Model:** Browser، Native، Hybrid، Server-rendered، Client-rendered.
4. **Interaction Context:** Touch، Pointer، Keyboard، Screen Reader، Voice، Stylus.
5. **Localization:** LTR، RTL، Mixed Direction، Multi-locale.
6. **Delivery Context:** Responsive، Fixed kiosk، Embedded، Offline-capable.
7. **Conformance Targets:** WCAG target أو متطلبات مشروع إضافية عند التصريح بها.

### 8.2 قاعدة التطبيق

الـ Profile لا يغير معيارًا معياريًا ولا يخترع استثناءً. هو يحدد:

- ما المعايير المنطبقة.
- ما الاختبارات اللازمة.
- ما المنصات/الأجهزة المطلوبة.
- ما الأدلة الممكنة.
- ما الاختبارات غير المنطبقة ولماذا.

يجب أن يكون لكل Profile سجل إصدار وتاريخ مراجعة، وألا تفترض المهارة دعم منصة لمجرد ذكرها في وصف عام.

---

## 9. توحيد دورة التدقيق

تعتمد المجموعة دورة مرجعية مشتركة، مع السماح للمهارة بتبسيط المراحل غير المنطبقة:

1. Project Discovery.
2. Project Type & Platform Profiling.
3. Scope Definition.
4. Inventory & Coverage Planning.
5. Criteria Selection & Applicability.
6. Reference Loading.
7. Inspection / Static Analysis / Runtime Testing.
8. Evidence Validation.
9. Finding Deduplication & Ownership.
10. Severity / Priority / Confidence.
11. Coverage & Readiness Assessment.
12. Remediation Planning.
13. Retesting.
14. Final Reporting.

يجب أن يوضح `SKILL.md` في كل مهارة:

- المدخلات المطلوبة.
- المخرجات المتوقعة.
- المراجع التي يجب تحميلها في كل مرحلة.
- شروط الانتقال للمرحلة التالية.
- حالات Blocked وNeeds Verification.
- متى تتوقف المهارة أو تحيل المهمة إلى مهارة أخرى.

---

## 10. مصفوفة الفجوات والإجراءات المطلوبة

| ID | الفجوة/القرار | المهارة/النطاق | الإجراء المطلوب | الأولوية |
|---|---|---|---|---|
| GAP-001 | Broken Reference لمسار Coverage Matrix | Typography | إصلاح المسار أو إضافة الملف والتحقق من كل الروابط | Critical |
| GAP-002 | غياب سياسة Reference Loading موحدة | جميع المهارات | إضافة Reference Loading Policy بمستويات التحميل | High |
| GAP-003 | عدم اتساق تمثيل Criteria Catalog | UI, Typography, Contrast وغيرها | إنشاء Catalog/Registry مكافئ مناسب لكل تخصص | High |
| GAP-004 | تداخل UI وUsability | UI + Usability | اعتماد حدود الملكية الواردة في 6.3-A | High |
| GAP-005 | تداخل UI وTokens | UI + Tokens | فصل السبب البنيوي عن الأثر المرئي | High |
| GAP-006 | تداخل Responsive وTypography | Responsive + Typography | اعتماد فصل التخطيط عن النص | High |
| GAP-007 | تداخل UI وContrast | UI + Contrast | جعل Contrast مالك الحساب والحكم العددي | High |
| GAP-008 | تداخل Forms وUsability | Forms + Usability | فصل تفاصيل النموذج عن الرحلة الكاملة | High |
| GAP-009 | تداخل Tokens وMotion | Tokens + Motion | فصل تعريف الرمز عن جودة الحركة الفعلية | High |
| GAP-010 | عدم توحيد Finding Contract | جميع المهارات | اعتماد الحقول المشتركة مع امتدادات تخصصية | High |
| GAP-011 | عدم توحيد Referral/Deduplication | جميع المهارات | إضافة آلية إحالة ومنع تكرار الاكتشاف | High |
| GAP-012 | فجوة اختبارات مستقلة ظاهرة | Color Contrast | إضافة Acceptance/Regression/FP-FN cases واختبار السكربت | High |
| GAP-013 | نقص قوالب وتقارير مستقلة | UI + Contrast | إضافة Report/Finding/Remediation templates أو تبرير البديل | Medium |
| GAP-014 | تفاوت README/CHANGELOG/VERSION | UI + Contrast وبقية الحزم | اعتماد Package Metadata Standard | Medium |
| GAP-015 | اختلاف تعريف Coverage/Readiness | جميع المهارات | تعريف مشترك مع مؤشرات تخصصية | High |
| GAP-016 | Profiles ليست موحدة | جميع المهارات | Project Type Profile Contract | Medium |
| GAP-017 | غياب تحقق شامل من المسارات | جميع المهارات | Package Link/Reference Validator | High |
| GAP-018 | احتمال خلط المتطلبات والإرشادات | جميع المهارات | وسم Normative/Advisory/Heuristic/Project Rule | High |

---

## 11. خطة التنفيذ

### Phase 0 — تثبيت القرارات المعمارية

- اعتماد مصفوفة Ownership.
- اعتماد تعريفات Severity/Priority/Confidence/Coverage/Readiness.
- اعتماد Reference Loading Policy.
- اعتماد الحد الأدنى لحزمة المهارة.
- اعتماد Finding Contract وReferral Contract.

**بوابة القبول:** لا توجد منطقة تداخل بلا مالك، ولا مفهوم مشترك بتعريفين متعارضين.

### Phase 1 — بناء الأساس المشترك

- إنشاء وثيقة Frontend Skill Package Standard.
- إنشاء Finding Schema مشترك.
- إنشاء Referral Schema.
- إنشاء Package Validation Rules.
- إنشاء Project Type Profile Contract.
- إنشاء قالب Reference Loading Matrix.

**بوابة القبول:** يمكن تطبيق العقود على المهارات الثماني دون تغيير مسؤولياتها التخصصية.

### Phase 2 — معالجة الفجوات الحرجة والعالية

الترتيب المقترح:

1. Typography Broken Reference.
2. Color Contrast: Catalog/Testing/Reference Loading.
3. UI Design: Criteria Registry وReference Loading.
4. Usability: Reference Loading Matrix وHeuristic Registry.
5. Design System: Registry يربط Taxonomy بالمصادر والاختبارات.
6. Responsive: ربط Criterion/Test/Evidence.
7. Forms: مواءمة العقود مع النموذج المشترك دون إضعاف كتالوجها.
8. Motion: ربط WCAG Criteria بحالات الاختبار والأدلة.

**بوابة القبول:** كل معيار قابل للتتبع من المصدر إلى الاختبار والدليل والنتيجة، أو موثق سبب عدم انطباقه.

### Phase 3 — Deduplication & Cross-Skill Integration

- تطبيق Primary Owner.
- تطبيق Related Finding.
- تطبيق Referral lifecycle.
- اختبار حالات التداخل الستة.
- التأكد من عدم ازدواج احتساب المشكلة في التقارير الموحدة.

**بوابة القبول:** كل حالة اختبار متداخلة تنتج مالكًا واحدًا للحكم، مع إحالات واضحة عند الحاجة.

### Phase 4 — Package Quality & Regression

- التحقق من جميع الروابط والمسارات.
- التحقق من وجود الملفات المشار إليها.
- تشغيل اختبارات السكربتات.
- تشغيل Acceptance Tests.
- إضافة False Positive/False Negative Cases حيثما أمكن.
- التحقق من أمثلة النتائج.
- تحديث README وCHANGELOG وVERSION وManifest.
- إصدار Validation Report لكل مهارة.

**بوابة القبول:** لا توجد Broken References، وكل اختبار معلن له حالة تنفيذ موثقة.

### Phase 5 — Orchestration Readiness

- تصميم Frontend Audit Orchestrator.
- اختيار المهارات وفق Project Type Profile.
- ترتيب أو موازاة المهارات وفق الاعتماديات.
- تجميع النتائج وتوحيدها.
- إزالة التكرار.
- إصدار تقرير شامل مع الحفاظ على أصل كل Finding.

**بوابة القبول:** يستطيع المنسق اختيار المهارات المناسبة دون تحويله إلى مالك للمعايير التخصصية أو إعادة تنفيذ عملها.

---

## 12. اختبارات القبول الشاملة للمنظومة

يجب اختبار الحالات التالية قبل اعتبار التوحيد مكتملًا:

| Test ID | السيناريو | النتيجة المتوقعة |
|---|---|---|
| INT-001 | زوج لوني منخفض التباين | Color Contrast مالك الحكم العددي؛ UI لا تكرر Finding التباين |
| INT-002 | Token مفقود أدى إلى ألوان متباينة بين الشاشات | Tokens مالك السبب البنيوي؛ UI يسجل أثرًا بصريًا تابعًا عند الحاجة |
| INT-003 | نص يتجاوز حاوية عند Viewport ضيق | Responsive يملك فشل الحاوية؛ Typography يملك عيب النص إن ثبت مستقلًا |
| INT-004 | نص عربي مختلط مع URL يعرض ترتيبًا خاطئًا | Typography مالك shaping/bidi |
| INT-005 | حقل نموذج يعرض رسالة تحقق غير قابلة للفهم | Forms مالك تفاصيل التحقق؛ Usability لا يكررها إلا بأثر رحلة مستقل |
| INT-006 | مستخدم لا يستطيع إكمال رحلة متعددة الخطوات | Usability يملك الرحلة؛ Forms يملك عيوب كل خطوة/حقل |
| INT-007 | حركة طويلة رغم أن Motion Token صالح بنيويًا | Motion مالك جودة الحركة |
| INT-008 | رابط Reference غير موجود | Package Validator يفشل الحزمة أو يسجل Broken Reference |
| INT-009 | معيار لا ينطبق على المنصة الحالية | يسجل N/A مع السبب ولا يحسب Pass |
| INT-010 | نقص الأدلة | Finding تبقى Needs Verification أو Blocked ولا تُعرض كحقيقة مؤكدة |
| INT-011 | اكتشاف واحد من مهارتين | Primary Owner واحد مع Related Finding/Referral |
| INT-012 | Profile لا يدعم منصة مطلوبة | المهارة تصرح بحدود الدعم ولا تدعي تغطية غير منفذة |

---

## 13. Definition of Done

لا تعتبر المهارة متوافقة مع المعيار الموحد حتى تتحقق الشروط التالية:

- [ ] نطاق المهارة ومسؤولياتها وحدودها موثقة.
- [ ] Project Type/Platform Applicability موثق أو مبرر عدم انطباقه.
- [ ] يوجد مصدر حقيقة للمعايير/القواعد.
- [ ] كل معيار له معرف ثابت أو مرجع يمكن تتبعه.
- [ ] Reference Loading Policy تحدد متى وكيف تُحمّل الملفات.
- [ ] جميع مسارات References وTemplates وScripts صحيحة.
- [ ] سير العمل يحدد المدخلات والمخرجات وشروط الانتقال.
- [ ] Evidence Model يفرق بين الملاحظة والاستنتاج والتحقق.
- [ ] Severity وPriority وConfidence منفصلة.
- [ ] Coverage وReadiness لا تعرضان نجاحًا غير مثبت.
- [ ] Finding Contract متوافق مع النموذج المشترك.
- [ ] قواعد Primary Ownership وReferral مطبقة.
- [ ] توجد Acceptance Tests وExpected Findings.
- [ ] توجد حالات False Positive/False Negative مناسبة لطبيعة المهارة.
- [ ] أدوات الفحص مختبرة وحدودها موثقة.
- [ ] README وCHANGELOG وVERSION محدثة.
- [ ] يوجد Validation Report بنتيجة تنفيذ فعلية وتاريخها.

---

## 14. القرارات المعمارية المطلوب اعتمادها

| القرار | التوصية |
|---|---|
| هل ندمج المهارات الثماني؟ | لا. تبقى مستقلة ومتخصصة |
| هل نفرض ملف `criteria-catalog.md` على الجميع؟ | لا. نفرض Criteria Source of Truth، ونسمح بأشكال مختلفة |
| هل نوحد سياسة تحميل References؟ | نعم، إلزاميًا |
| هل نوحد Finding Contract؟ | نعم، مع حقول تخصصية إضافية |
| هل نسمح بتعدد مالكي Finding؟ | لا. Primary Owner واحد |
| هل نسمح بظهور الاكتشاف في أكثر من تقرير؟ | نعم كمرجع مرتبط، لا كتكرار مستقل في الإحصاءات |
| هل نجعل كل تداخل Finding واحدة دائمًا؟ | لا. يسمح بأكثر من Finding إذا ثبت اختلاف العيب والأثر والمعيار |
| هل نوحد Severity وPriority وConfidence؟ | نعم في التعريف والحقول؛ وتظل قواعد التخصص موثقة |
| هل نوحد Scoring؟ | نوحد الحوكمة والشفافية، ولا نفرض معادلة واحدة على كل المهارات |
| هل نبني Orchestrator الآن؟ | بعد تثبيت العقود وإصلاح الفجوات الأساسية |
| هل نستخدم Project Type Profiles؟ | نعم، كآلية لاختيار نطاق ومعايير واختبارات منطبقة |

## 15. الخلاصة

المشكلة الأساسية ليست أن بعض المهارات تمتلك ملفات أكثر من غيرها. المشكلة هي تفاوت مستوى الصراحة والتكامل بين:

- معيار التدقيق ومصدره.
- تعليمات تحميل المرجع.
- طريقة تنفيذ الاختبار.
- الدليل المطلوب.
- الحكم النهائي.
- ملكية الاكتشاف عند تداخل الاختصاصات.
- التحقق من الحزمة نفسها.

الهدف المستقبلي هو الوصول إلى منظومة تحقق المعادلة التالية:

**Shared Governance + Shared Contracts + Independent Domain Expertise**

أي حوكمة وعقود مشتركة، مع بقاء المعرفة التخصصية مستقلة.

يجب ألا تتحول المهارات إلى نسخ متشابهة شكليًا، وألا يُضحّى بعمق كل تخصص من أجل توحيد الملفات. التوحيد المطلوب هو توحيد طريقة العمل والتتبع والتحقق والتكامل، لا توحيد محتوى المعايير أو أحكامها.

**التوصية النهائية:** اعتماد القرارات الواردة في القسم 14، ثم تنفيذ المراحل بالترتيب، وعدم البدء ببناء Orchestrator قبل استقرار Finding Contract وReference Loading Policy وOwnership/Referral Model.
