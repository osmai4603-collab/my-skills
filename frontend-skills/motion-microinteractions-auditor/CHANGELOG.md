# Changelog

## 2.0.0 — 2026-12-18

### Added

- منهجية Project Discovery & Motion Tracing لتتبع مصادر الحركة من المصدر إلى المكونات والمسارات.
- تصنيف موسع للحركة يشمل navigation وcomponent وfeedback وinput/gesture وloading وscroll وlayout وcontinuous وmedia/data وsystem motion.
- نظام أدلة E1–E4 ومستويات ثقة مستقلة عن حالة المعيار والشدة والأولوية.
- حالات نتيجة موحدة: PASS / FAIL / PARTIAL / N/A / NOT VERIFIED.
- سير عمل Runtime وReduced Motion والتحقق من الاكتشافات.
- قوالب التقرير والجرد والاكتشافات وخطة المعالجة.
- حالات اختبار مرجعية وحواجز ضد الإيجابيات والسلبيات الكاذبة.

### Corrected

- تصحيح WCAG 2.2 SC 2.2.2: فصل moving/blinking/scrolling (شرط 5 ثوانٍ مع بقية الشروط) عن auto-updating (لا يوجد شرط 5 ثوانٍ).
- تصحيح WCAG 2.2 SC 2.3.1: تجاوز 3 flashes/sec ليس حكمًا مطلقًا؛ يجب مراعاة حدود general flash وred flash.
- تصحيح تصنيف WCAG 2.2 SC 2.3.3: المستوى AAA، وليس AA.
- منع ربط WCAG level بالشدة أو الأولوية آليًا.
- إلغاء استخدام مدد 100–200ms و200–350ms و>500ms كقواعد عامة ملزمة؛ أصبحت إشارات مراجعة سياقية فقط.
- إزالة توصية Fade كبديل إلزامي لـ Reduced Motion؛ يمكن تعطيل الحركة أو تقليلها أو اختيار بديل مناسب.

### Changed

- توسع نطاق التدقيق من قائمة حركات محدودة إلى تصنيف شامل.
- فصل المعيار الرسمي عن إرشادات Material/Apple وقواعد المشروع.
- التقرير أصبح يتطلب Coverage Matrix والقيود وخطة إعادة الاختبار.

### Limitations

- لا يشمل FPS profiling أو شهادة مطابقة WCAG.
- نتائج الحركة التي تتطلب Runtime لا تُصنف مؤكدة عند توفر Static Scan فقط.
