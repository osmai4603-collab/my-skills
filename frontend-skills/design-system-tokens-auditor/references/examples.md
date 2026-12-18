# أمثلة تفسيرية لنتائج التدقيق

الأمثلة التالية توضيحية. يجب استبدال المسارات والسياسات بما هو موجود في المشروع الفعلي.

## 1. قيمة مباشرة ليست مخالفة تلقائيًا

```css
.brand-mark {
  color: #1A4C8B;
}
```

التحليل الصحيح:

- Candidate: لون مكتوب مباشرة.
- افحص هل هذا لون علامة تجارية ثابتة، أو asset specification، أو استثناء مصمم.
- إذا كان هناك استثناء موثق ومناسب: `Approved Exception`.
- إذا كانت سياسة المشروع تمنع القيم المباشرة في هذا المكون ولم يوجد استثناء: قد تصبح `Violation`.
- لا تصدر مخالفة قبل قراءة سياق المكون وسياسة الألوان.

## 2. قيمة مباشرة مرشحة لمخالفة مؤكدة

```css
.primary-button {
  background: #2563EB;
}
```

والسياسة المعتمدة تقول إن جميع ألوان حالات الأزرار يجب أن تأتي من `action.primary.background`، ويوجد token مناسب ويُستخدم في بقية الأزرار.

النتيجة المحتملة:

- `rule_type: project-policy`.
- `severity: MEDIUM` أو أعلى حسب انتشار الاستخدام والأثر.
- الدليل: السطر + مقتطف السياسة + مقارنة الاستهلاك.
- معيار القبول: استبدال اللون بالـ token المحدد والتحقق من الـ states والسياقات المطلوبة.

## 3. Primitive/Semantic ليس شرطًا بذاته

قد يكون المشروع صغيرًا ويستخدم طبقة واحدة مع أسماء واضحة واتفاق موثق. لا تصدر Finding بسبب غياب طبقة Primitive أو Semantic وحدها. أصدر `ARCHITECTURE_RECOMMENDATION` فقط إذا كانت الطبقة ستعالج مشكلة مثبتة مثل تكرار القيم أو صعوبة دعم عدة themes.

## 4. وضع ليلي غير مطلوب

إذا كان نطاق منتج kiosk ثابت الظهور ولا يتطلب Dark Mode وفق قراراته، فغياب الوضع الليلي `NOT APPLICABLE`، وليس Finding. يمكن تسجيل الخطر المستقبلي كملاحظة دون اعتباره فشلًا.

## 5. رمز غير مستخدم — دليل غير كافٍ

إذا لم يظهر token في بحث نصي، لكن المشروع يستخدم runtime lookup أو code generation أو tokens داخل حزمة خارجية، فصنّفه `Suspected Unused` أو `Unverified`. لا تحذفه ولا تصفه بأنه dead token مؤكد.

## 6. مثال Finding منظم

```json
{
  "id": "DTA-001",
  "title": "لون زر أساسي يتجاوز الرمز الدلالي المعتمد",
  "category": "color",
  "rule_type": "project-policy",
  "standard_or_policy": "docs/design-tokens-policy.md §4.2",
  "severity": "MEDIUM",
  "priority": "P1",
  "status": "OPEN",
  "location": {
    "file": "src/components/PrimaryButton.css",
    "line_start": 12,
    "line_end": 12,
    "symbol_or_selector": ".primary-button",
    "platform": "web"
  },
  "evidence": [
    {
      "type": "SRC",
      "description": "background يستخدم #2563EB مباشرة في قاعدة الزر.",
      "command": null,
      "artifact": null
    },
    {
      "type": "DOC",
      "description": "السياسة تنص على استخدام action.primary.background لجميع ألوان الخلفية الأساسية للأزرار.",
      "command": null,
      "artifact": "docs/design-tokens-policy.md"
    }
  ],
  "impact": "تغيير لون الإجراء الأساسي يتطلب تعديل المستهلكين يدويًا وقد يؤدي إلى اختلاف أزرار المنظومة.",
  "why_it_matters": "القيمة المباشرة تتجاوز مصدر الحقيقة الذي اعتمده المشروع.",
  "recommendation": "استخدم token action.primary.background بعد التأكد من صحة قيمه في السياقات المطلوبة.",
  "confidence": "CONFIRMED",
  "scope": "PrimaryButton web component",
  "exception_status": "UNAPPROVED",
  "acceptance_criteria": [
    "لا توجد قيمة لون مباشرة في قاعدة الزر لهذا الدور.",
    "يُستخدم action.primary.background في الحالة الافتراضية.",
    "تجتاز حالات hover/focus/pressed/disabled الفحص المطلوب."
  ],
  "related_findings": [],
  "owner": null,
  "notes": "مثال تدريبي؛ استبدل الدليل بسياسة وموقع حقيقيين."
}
```
