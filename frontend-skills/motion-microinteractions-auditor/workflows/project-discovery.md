# Workflow: Project Discovery & Motion Tracing

## الهدف

بناء خريطة موثوقة لمصادر الحركة واستخدامها دون الادعاء بأن البحث النصي وحده كشف كل حركة وقت التشغيل.

## 1. تثبيت النطاق

سجّل المنصة، التقنية، إصدارات framework/library، المسارات، الأدوار، الأجهزة، المتصفحات، معايير المطابقة، والقيود. استخدم حسابات وبيانات اختبار.

## 2. اكتشاف المصادر

افحص:

- package manifests / lockfiles / dependency manifests.
- design tokens, theme files, style variables, animation presets.
- component libraries and transition wrappers.
- media assets: GIF, video, Lottie, animated SVG.
- navigation/route configuration.
- native transition and system component usage.

استخدم البحث النصي كقائمة مرشحين لا كإثبات استخدام. أمثلة Web:

- CSS: `animation`, `transition`, `@keyframes`, `animation-play-state`, `prefers-reduced-motion`.
- Browser APIs: `animate()`, `Animation`, `requestAnimationFrame`.
- Library indicators: `gsap`, `lottie`, `motion`, `framer-motion`, transition/group components.

في Mobile، ابحث حسب التقنية وإصداراتها عن واجهات الأنيميشن/الانتقال الأصلية والمكتبات الفعلية في المشروع. لا تفترض أن اسم API واحد صالح لكل الأطر أو الإصدارات.

## 3. تتبع الاستخدام

لكل مصدر مرشح:

1. حدّد مكان التعريف/الإعداد.
2. ابحث عن المستهلكين والاستدعاءات.
3. اربطه بمكون وشاشة/مسار أو سجل أن الاستخدام غير معروف.
4. افحص overrides وconditional branches وruntime flags.
5. تحقق ما إذا كان مصدر الحركة مملوكًا للتطبيق أو للنظام أو لمكتبة خارجية.

## 4. بناء خريطة الشاشات والحالات

أنشئ قائمة المسارات/الشاشات، ثم أضف الحالات التي قد تغير الحركة: فتح/إغلاق، نجاح/فشل، تحميل/انتهاء، selected/disabled، hover/focus، reduced motion، orientation/responsive، empty/error.

لا تفترض أن لقطة الشاشة الساكنة تمثل كامل حالات الحركة.

## 5. أخذ عينات ممثلة

إذا كان عدد المكونات كبيرًا:

- افحص كل نمط حركة مركزي مرة على الأقل.
- افحص كل مكون فريد أو استثناء محلي.
- افحص المسارات الأساسية والمكونات عالية التكرار.
- صرّح بطريقة اختيار العينة وعدد العناصر غير المختبرة.

لا تستخدم عينة جزئية لتقديم ادعاء “تغطية كاملة”.

## 6. مخرجات المرحلة

- `Scope Profile`.
- `Source Map`.
- `Screen & State Map`.
- `Motion Inventory` أولي.
- قائمة `Runtime Verification Needed`.

## 7. قواعد التوقف

إذا تعذر الوصول لبيئة تشغيل، واصل التحليل الثابت فقط، لكن صنّف نتائج السلوك على أنها `Probable` أو `NOT VERIFIED` حسب الدليل. لا تحول غياب نتائج البحث إلى دليل على عدم وجود حركة.
