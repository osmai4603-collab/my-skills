# Architecture Workflow Details

## Architecture drivers
استخرج الوظائف الحرجة والسمات غير الوظيفية والقيود التنظيمية والتقنية والتشغيلية. صنف الأولويات وحدد أهداف القياس التي تحتاج قرار صاحب المنتج/التشغيل.

## Alternatives
قارن بدائل واقعية فقط (مثلاً Modular Monolith مقابل Services) بحسب فريق التشغيل والبيانات والتوافر والتوسع والتكلفة والتعقيد. سجل أسباب رفض البدائل.

## Views
استخدم C4 أو مناظير مكافئة تناسب النظام. لا تنتج رسومات زخرفية؛ يجب أن توضح حدود المكونات والمسؤوليات والعلاقات.

## ADR
لكل ADR: Context، Decision Drivers، Options، Decision، Consequences، Status، Linked Requirements، Supersedes.

## QAS
اكتب السيناريو بصيغة: Source، Stimulus، Environment، Response، Response Measure. مثال رقمي فقط إذا كان الهدف معتمداً أو معلناً كافتراض.

## Brownfield evolution
حلل الأنظمة المتأثرة والـ compatibility والبيانات والانتقال التدريجي وقرار التراجع.
