# قائمة تدقيق فئات Design Tokens

طبّق الفئة فقط إذا كانت ضمن نطاق المنتج أو مذكورة في سياسة المشروع. عدم وجود فئة لا يعد مخالفة تلقائية.

## A. Color Tokens

- [ ] تصنيف الأدوار: text, surface, border, icon, action, feedback/status, data visualization عند وجودها.
- [ ] تمييز palette/raw values عن semantic roles إن كانت هذه الطبقات معتمدة.
- [ ] وضوح معنى اللون واستعماله وعدم استخدام الاسم الظاهري مكان الدور الدلالي في المستهلكات.
- [ ] وجود سياقات الألوان المطلوبة فقط (brand, scheme, contrast, platform...)
- [ ] فحص aliases، الألوان الشفافة، gradients، overlays، وfallbacks.
- [ ] عدم تكرار اللون الدلالي بمعانٍ متعارضة دون توثيق.
- [ ] إحالة حساب التباين إلى أداة/مهارة التباين؛ لا تصدر حكم WCAG من هذا التدقيق.

## B. Typography Tokens

- [ ] Font family / fallback stacks.
- [ ] Font size / scale / optical sizes عند وجودها.
- [ ] Font weight / style / stretch.
- [ ] Line height / line spacing.
- [ ] Letter spacing / tracking.
- [ ] Text styles المركبة (heading, body, label, caption) إن كانت مستخدمة.
- [ ] دعم لغات/نصوص متعددة واتجاه RTL/LTR إذا كان المنتج متعدد اللغات.
- [ ] تكبير الخط/إعدادات الوصول حسب المنصة.

## C. Spacing & Sizing

- [ ] Padding / margin / gap / inset.
- [ ] Width / height / min-max constraints.
- [ ] Container widths / content widths.
- [ ] Grid / column / gutter.
- [ ] هل يوجد scale معتمد؟ وهل توجد استثناءات مبررة؟
- [ ] لا تفترض أن كل القيم يجب أن تكون مضاعفات 4 أو 8.

## D. Radius, Border & Outline

- [ ] Radius tokens للأشكال المطلوبة والمكونات.
- [ ] Border width / style / color.
- [ ] Outline / focus ring width / offset / color.
- [ ] عدم الخلط بين radius للشكل الدائري وradius للبطاقات دون معنى.

## E. Shadow, Elevation & Layering

- [ ] Shadow presets / blur / spread / offset / color.
- [ ] Elevation semantics منفصلة عن CSS shadow values.
- [ ] Surface/tone elevation عند تبني Material أو نظام مشابه.
- [ ] Z-index / layer order / stacking contexts.
- [ ] قواعد overlays, dialogs, menus, popovers, toasts.
- [ ] لا تفترض أن كل مستوى elevation يحتاج ظلًا.

## F. Opacity, Blend & Effects

- [ ] Opacity scale ومعاني الاستخدام.
- [ ] Overlay/dimming values.
- [ ] Blend modes / filters / blur values عند وجودها.
- [ ] التحقق من عدم استخدام الشفافية بطريقة تخفي المحتوى أو تخل باستقرار الثيم؛ الحسابات المتخصصة خارج نطاق هذا التدقيق.

## G. Motion & Transition

- [ ] Duration / delay / easing / spring parameters.
- [ ] Motion purpose and named patterns.
- [ ] Reusable transitions مقابل قيم animation ad hoc.
- [ ] Reduced-motion context أو إعداد منصة مماثل عند انطباقه.
- [ ] منع الحركة ذات الأثر الوظيفي من الاعتماد على إعداد غير قابل للتعطيل حيث تتطلب المنصة ذلك.

## H. Responsive, Breakpoints & Density

- [ ] Breakpoint definitions وسبب وجودها.
- [ ] Container/query breakpoints عند استخدامها.
- [ ] Responsive token variants ومتى يتم حلها.
- [ ] Density modes (comfortable/compact) إن وجدت.
- [ ] منع تكرار نقاط توقف متقاربة دون اختلاف سلوكي واضح.
- [ ] لا تقيم صحة responsive layout بالكامل هنا؛ افحص اتساق الرموز فقط.

## I. Iconography & Assets

- [ ] Icon size scale / stroke width / corner conventions.
- [ ] Asset names and theme variants.
- [ ] هل الأيقونات متكيفة أم تحتاج variants منفصلة؟
- [ ] تحديد الأصول التي لا يجب تحويلها إلى رموز عامة (مثل الشعارات أو صور المحتوى).

## J. Component & State Tokens

- [ ] Component-scoped tokens مرتبطة بمكونات فعلية.
- [ ] Token naming لا يكرر اسم المكون إذا لم يكن ذلك مفيدًا.
- [ ] حالات default/hover/focus/pressed/selected/disabled/loading/error/success عند انطباقها.
- [ ] تتبع component token إلى semantic/global token عند اعتماد هذا النموذج.
- [ ] تجنب خلق token لكل قيمة منفردة دون قيمة إعادة استخدام أو حوكمة.

## K. Data Visualization Tokens

- [ ] Palette and semantic mapping for series/categories/status.
- [ ] دعم عدد كافٍ من الفئات وفق متطلبات المنتج.
- [ ] لا تعتمد على اللون وحده لتفسير البيانات (يحتاج تدقيق إمكانية وصول منفصل).

## L. Token Lifecycle & Governance

- [ ] Owner / source of truth / description.
- [ ] Versioning and change history عند الحاجة.
- [ ] Deprecated flag / migration path / removal policy.
- [ ] Duplicate/near-duplicate semantics.
- [ ] Token usage and consumers.
- [ ] Naming conventions موثقة ومطبقة.
- [ ] Platform transformation/build pipeline واختبار نواتجه.
- [ ] Exceptions documented with owner, reason, scope and review date.
