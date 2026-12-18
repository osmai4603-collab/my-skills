# دليل اكتشاف الرموز حسب المنصة

هذا دليل اكتشاف وليس وعدًا بتحليل كامل لكل صيغة. تحقّق من الإصدارات والملفات الفعلية في المشروع.

## Web — CSS / SCSS / Less

مصادر محتملة:

- `*.css`, `*.scss`, `*.sass`, `*.less`.
- `:root`, `[data-theme]`, `@media (prefers-color-scheme: ...)`.
- CSS custom properties `--*` و`var()`.
- Sass maps/functions/mixins والـ imports/`@use`/`@forward`.

افحص cascade/specificity، overrides، scope، fallback، الترتيب، وملفات build. لا تعتبر كل custom property Design Token؛ قد تكون متغيرًا محليًا.

## Tailwind CSS

- افحص نسخة Tailwind المثبتة أولًا.
- في v4، راجع `@theme` وtheme variables في CSS وفق الوثائق الرسمية.
- في v3 وما قبلها، افحص `tailwind.config.*` والـ plugins/presets.
- افحص arbitrary values داخل class strings، لكن لا تحكم عليها قبل معرفة سياسة المشروع.
- راجع مصادر توليد utilities والملفات الداخلة في content detection.

## JavaScript / TypeScript / React / Vue / Angular / Svelte

- افحص token packages وtheme providers/context وCSS-in-JS/styled-components/emotion.
- راجع inline styles وdynamic styles والـ variants.
- تتبع الاستيراد وإعادة التصدير، theme overrides، والـ runtime theme selection.
- انتبه إلى أسماء classes المبنية ديناميكيًا؛ المسح النصي قد لا يراها.

## Flutter / Dart

- افحص `ThemeData`, `ColorScheme`, `TextTheme`, `ThemeExtension`, `Color`, `EdgeInsets`, `BorderRadius`, `BoxShadow`.
- ميّز بين ThemeData مركزي وقيم محلية داخل Widgets.
- افحص ThemeMode وextensions والثيمات المخصصة.
- لا تعتبر كل `const Color` مخالفة؛ افحص هل هي asset/system/brand/exception.

## Android — Compose / XML / Resources

- افحص MaterialTheme, ColorScheme, Typography, Shapes, CompositionLocal، وملفات `res/values*`.
- افحص theme overlays وresource qualifiers مثل night/density.
- راجع `dimens.xml`, `colors.xml`, style/theme XML، ومراجع الموارد.
- لا تخلط أبعاد dp/sp مع CSS px؛ وثق الوحدة والمنصة.

## Apple — SwiftUI / UIKit / Asset Catalog

- افحص Color sets وAny/Dark appearances وnamed colors وdynamic system colors.
- افحص `Color`, `UIColor`, `NSColor`, Environment values، وTheme wrappers.
- افحص assets ذات variants والـ typography/design constants.
- افصل قيم النظام التكيفية عن الألوان الثابتة المخصصة.

## Figma / Design-source exports

- حدد ما إذا كانت الملفات export أصلية، generated، أو hand-maintained.
- افحص collections/modes/variables/aliases/description/deprecated حسب إمكانيات التصدير.
- افحص mapping بين design source وcode output، لا تكتفِ بفحص كل جانب منفردًا.
- إذا لم تتوفر ملفات Figma أو export رسمي، سجّل Design-to-Code parity كـ Unverified.

## Build outputs, generated and vendor files

- استبعدها من التحليل الافتراضي ما لم يكن هدف التدقيق pipeline أو مخرجات النشر.
- افحص source maps / generated mappings إذا احتجت تتبع القيمة للمصدر.
- لا تُصلح الملف المولد مباشرة؛ حدّد المصدر الذي يجب إصلاحه.

## متطلبات التوثيق لكل Adapter

لكل تقنية استخدمت فعليًا، سجّل:

- framework/tool + exact version.
- file patterns and discovery method.
- token source files.
- consumer patterns.
- dynamic behavior that static analysis cannot see.
- exclusions and failed parses.
- validation commands actually run.
