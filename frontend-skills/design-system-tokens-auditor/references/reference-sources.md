# سجل المصادر المرجعية

**تاريخ التحقق من الروابط والمعلومات:** 2026-12-18. يجب إعادة التحقق من أحدث إصدار عند إجراء تدقيق لاحق؛ لا تفترض أن الإصدار المثبت هنا ما زال الأحدث إلى الأبد.

## DTCG — Design Tokens Community Group

| المصدر | الاستخدام في التدقيق | حدود الاستناد |
|---|---|---|
| [Format Module 2025.10](https://www.w3.org/community/reports/design-tokens/CG-FINAL-format-20251028/) | بنية الملف، token/group، `$value`, `$type`, `$description`, `$extensions`, aliases، قواعد المراجع | مواصفة تنسيق تبادل، لا تفرض معمارية منتج أو طبقات Primitive/Semantic بعينها |
| [Color Module 2025.10](https://www.w3.org/community/reports/design-tokens/CG-FINAL-color-20251028/) | أنواع/تمثيلات اللون ذات الصلة بملفات DTCG | لا يحل محل قواعد الوصول أو حساب التباين |
| [Resolver Module 2025.10](https://www.w3.org/community/reports/design-tokens/CG-FINAL-resolver-20251028/) | مجموعات الرموز والسياقات والـ modifiers وتسلسل الحل | لا تفترض أن كل مشروع يستخدم Resolver Module؛ طبّقها عند تبنيها أو عند توافق بنيته معها |
| [DTCG FAQ](https://www.designtokens.org/faq/) | حالة الإصدار وجاهزية التبني | تحقق من الإصدار والصفحة الرسمية وقت التدقيق |
| [DTCG Community Group](https://www.w3.org/community/design-tokens/) | حالة المجموعة والتقارير المنشورة | توضح أن المجموعة مجتمعية وأن تقاريرها ليست W3C Standards |

**وصف الحالة بدقة:** إصدار DTCG 2025.10 هو Stable وفق موقع المجموعة، لكنه منشور من Design Tokens Community Group وليس W3C Standard ولا يقع على W3C Standards Track. لا تستخدم عبارة "W3C Design Tokens Standard".

## Google Material Design 3

- [Color system](https://m3.material.io/styles/color/overview): مرجع اختياري لأدوار اللون والسياق البصري في المشاريع التي تتبنى Material 3.
- [Elevation](https://m3.material.io/styles/elevation/overview): مرجع اختياري للعلاقة بين الارتفاع والطبقات البصرية.
- [Theming](https://m3.material.io/styles/color/the-color-system/key-colors-tones): مرجع لفهم توليد الأدوار/الألوان في Material 3.

لا تنقل قيمًا أو أسماء أدوار Material 3 إلى مشروع آخر بوصفها متطلبات إلزامية. افحص ما إذا كان المشروع يتبنى النظام أصلًا، ثم قارن قواعده الخاصة به.

## Apple Human Interface Guidelines

- [Dark Mode](https://developer.apple.com/design/human-interface-guidelines/dark-mode): سياقات الظهور، الألوان التكيفية، تجنب الانعكاس الآلي، واختبار الإعدادات ذات الصلة.
- [Color](https://developer.apple.com/design/human-interface-guidelines/color): الألوان الدلالية الديناميكية وعدم إعادة تعريف دلالاتها دون سبب.
- [Materials](https://developer.apple.com/design/human-interface-guidelines/materials): اختيار المواد بحسب المعنى والاستخدام لا بحسب اللون الظاهري فقط.

هذه مراجع مرتبطة بمنظومة Apple. لا تجعلها قواعد عامة للويب أو Android إلا إذا تبنى المشروع هذه المبادئ صراحة.

## أطر التنفيذ وأدلة الأدوات

- [Tailwind CSS — Theme variables](https://tailwindcss.com/docs/theme): مرجع حالي لطريقة تعريف theme variables/Design Tokens في Tailwind CSS 4.x. تحقق من نسخة Tailwind المستخدمة قبل تطبيق التفاصيل.
- [Tailwind CSS — Dark mode](https://tailwindcss.com/docs/dark-mode): مرجع لكيفية تطبيق أوضاع dark في Tailwind.
- [Style Dictionary](https://styledictionary.com/): مرجع محتمل لخطوط تحويل الرموز عند استخدام الأداة؛ يجب فحص نسخة المشروع.

## سياسة استخدام المصادر

1. أعطِ الأولوية لوثائق المشروع والإصدار الذي يستخدمه فعليًا.
2. دوّن رقم الإصدار وتاريخ الاطلاع عند استخدام مواصفة أو Framework.
3. ميّز النص المعياري (MUST/SHOULD) عن أمثلة الإرشادات غير المعيارية.
4. لا تنقل قواعد منصة إلى أخرى دون بيان سبب انطباقها.
5. عند تعذر الوصول إلى مرجع، لا تدّعِ التحقق منه؛ سجّل المرجع ضمن Unverified.
