# تحليل القيم المباشرة والاستثناءات

## 1. التعريف

`Direct Value Candidate` هي قيمة بصرية مكتوبة مباشرة في مستهلك أو تعريف محلي بدل الرجوع إلى مصدر رموز مركزي. وجودها لا يثبت المخالفة.

`Violation` لا يصدر إلا إذا ثبت أن القيمة تخالف سياسة المشروع أو تكسر متطلبًا معتمدًا.

## 2. فئات المرشحات

- Colors: hex, rgb/rgba, hsl/hsla, hwb, lab/lch, oklab/oklch, named colors.
- Dimensions: px/rem/em/pt/dp/sp وغيرها ضمن خصائص spacing/sizing/radius/border/typography ذات الصلة.
- Effects: box/text shadows، blur، opacity، filters.
- Motion: duration/delay/easing/spring parameters.
- Layers: z-index and elevation-like values.
- Assets: references to theme-specific images/icons.

## 3. التصنيف الإلزامي

| التصنيف | متى يستخدم؟ | هل هو مخالفة؟ |
|---|---|---|
| `Violation` | ثبت التعارض مع سياسة/متطلب محدد | نعم |
| `Approved Exception` | موثق، مملوك، ومحدد النطاق | لا، مع متابعة الصلاحية |
| `Platform/System Value` | قيمة مقدمة من النظام/المنصة ومستخدمة على نحو صحيح | لا غالبًا؛ تحقق من سياقها |
| `Generated/Vendor` | ملف مولد أو تبعية خارجية | لا تُنسب للمصدر مباشرة؛ افحص pipeline |
| `Contextual Value` | قيمة محلية مرتبطة بمحتوى أو حساب/رسم لا يمثل design token عامًا | لا تلقائيًا |
| `Needs Review` | السياق أو السياسة غير كافيين | لا تحسبها مخالفة مؤكدة |

## 4. سجل الاستثناء

لكل استثناء:

- ID.
- القيمة والخاصية.
- file/component/scope.
- owner/team.
- reason and design rationale.
- why a shared token is not appropriate.
- approval/reference (issue/ADR/design decision).
- review date or expiry.
- planned replacement, if any.

الاستثناء غير المالك أو غير المبرر أو المنتهي يتحول إلى `Needs Review`؛ لا يتحول إلى `Violation` تلقائيًا قبل مراجعة السياق.

## 5. خطوات الإثبات

1. حدد property والسطر/المكون والقيمة الدقيقة.
2. حدد هل الملف consumer أم token source أم generated/vendor/test.
3. ابحث عن alias أو token مكافئ في السياق نفسه.
4. اقرأ سياسة المشروع ووثائق الاستثناءات.
5. قيّم أثر القيمة وانتشارها وتكرارها.
6. قرر التصنيف مع ذكر الدليل وحدود الفحص.

## 6. المقاييس

لا تستخدم رقمًا منفردًا باسم "Hardcoded Rate" دون تعريف. أمثلة قابلة للاستخدام:

- `Unapproved Direct-Value Candidates`: عدد المرشحات التي تمت مراجعتها وثبت أنها غير معتمدة.
- `Exception Documentation Coverage = Exceptions with required metadata / All recorded exceptions`.
- `Candidate Review Coverage = Candidates reviewed / Candidates discovered`.
- `Eligible Tokenized Declaration Rate = Eligible declarations referencing approved tokens / All eligible declarations`.

إذا لم يمكن عدّ جميع التصريحات أو تتبع الاستهلاك الديناميكي، سجّل `Not Measurable` أو `Static estimate` ولا تعرضه كرقم دقيق.
