# تدقيق الثيمات والسياقات

## 1. لا تفترض أن Light/Dark هما السياقان الوحيدان

استخرج السياقات من متطلبات المنتج والتنفيذ. أمثلة:

- Appearance: light / dark / system / fixed.
- Brand: brand A / brand B / white-label.
- Accessibility: high contrast, reduced motion, transparency preferences.
- Responsive: compact / medium / expanded أو breakpoints محددة.
- Density: compact / comfortable.
- Platform: web / iOS / Android / desktop.
- Component state: default / hover / focus / pressed / disabled / error.
- Content or environment context: data-viz theme, embedded surface, media background.

قد تكون بعض السياقات مستقلة أو متداخلة. لا تفترض أن كل حاصل الضرب بين كل السياقات مطلوب؛ حدد التركيبات المطلوبة فعليًا.

## 2. مصفوفة التغطية

أنشئ مصفوفة بالأدوار الدلالية المطلوبة في الصفوف والسياقات في الأعمدة.

مثال توضيحي، وليس قائمة إلزامية:

| Semantic Role | Light | Dark | High Contrast | ملاحظة |
|---|---|---|---|---|
| `surface.canvas` | موجود | موجود | مطلوب/غير مطلوب | لا يشترط أن تكون القيم انعكاسًا |
| `text.primary` | موجود | موجود | مطلوب/غير مطلوب | تحقق من fallback |
| `border.subtle` | موجود | موجود | مطلوب/غير مطلوب | قد يتغير الوزن/اللون |
| `status.success` | موجود | موجود | حسب المنتج | لا تفترض نفس درجة التشبع |

لكل خلية استخدم حالة:

- `Present and Resolved`.
- `Inherited/System Adaptive`.
- `Fallback Defined`.
- `Not Required` مع السبب.
- `Missing`.
- `Unresolved`.
- `Unverified`.

## 3. مبدأ التكافؤ

تكافؤ الثيم يعني بقاء الدور الدلالي مفهومًا وصالحًا في السياقات المطلوبة؛ لا يعني:

- نفس قيمة اللون في الوضعين.
- عكس الأبيض والأسود آليًا.
- وجود variant منفصل لكل token إذا كان النظام/المنصة يوفر adaptive value.
- تغيير كل رمز بين السياقات.

يمكن أن تبقى بعض الرموز ثابتة، ويمكن أن تتغير رموز أخرى. يجب إثبات النتيجة من تعريفات النظام أو من التشغيل، لا من اسم token فقط.

## 4. حالات الفشل المحتملة

- Semantic role required but missing in one context.
- Alias resolves only in default context.
- Wrong token set or modifier order.
- Fallback accidentally leaks value from unrelated context.
- Component hardcodes a value that bypasses contextual tokens.
- Asset/icon is unreadable or visually lost in a context (يتطلب دليل عرض، لا مجرد المصدر).
- System adaptive value is overridden by a fixed value without rationale.

## 5. أدلة التحقق

- Static: token definitions, context declarations, aliases, theme provider.
- Build: transformed/generated tokens, resolved outputs.
- Runtime: actual context switching with relevant settings.
- Visual: screenshots or platform captures tied to exact build/context.

لا تستخدم screenshot كبديل عن تحليل المصدر، ولا تستخدم تحليل المصدر كبديل عن runtime validation.

## 6. تقرير الوضع الليلي

إذا لم يكن Dark Mode ضمن المتطلبات:

- النتيجة `Not Required`.
- لا تنشئ Finding بسبب غيابه.
- يمكن إضافة توصية فقط إذا كان دعم المنصة/المنتج يتطلب ذلك بمصدر واضح.

إذا كان مطلوبًا ولم يتم تشغيل التطبيق:

- يمكن إثبات تعريفات الرموز Static.
- لا تدّعِ التحقق من العرض النهائي أو قابلية القراءة.
- صنّف التشغيل/العرض كـ `Unverified`.
