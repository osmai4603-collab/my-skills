# استخدام الماسح المساعد

## الأمر

```bash
python3 scripts/token_audit_scan.py path/to/project --out audit-candidates.json
```

خيارات مفيدة:

```bash
python3 scripts/token_audit_scan.py path/to/project --max-files 10000 --out report.json
python3 scripts/token_audit_scan.py src styles tokens.json --exclude-dir generated --exclude-dir vendor
python3 -m unittest discover -s tests -v
```

## ما الذي يفعله؟

- يمر على امتدادات نصية معروفة في مصادر الويب والموبايل.
- يلتقط مرشحات الألوان بصيغ hex وبعض دوال CSS اللونية مثل rgb/hsl/lab/oklch؛ لا يكتشف كل أسماء الألوان المسماة.
- يلتقط أبعادًا وأزمنة داخل خصائص تصميم معروفة مثل padding/gap/radius/font-size/transition-duration.
- يصنف مكان المرشح بشكل تقريبي: ملف مرشح كمصدر Tokens أو ملف مستهلك/عام.
- يحلل ملفات JSON التي تحتوي tokens بعنصر `$value`.
- يجمع مسارات الرموز، المراجع البسيطة بصيغة `{a.b.c}`، والمراجع غير المحلولة/الدورات ضمن الملفات المدخلة.
- يصدر JSON مع الملفات المفحوصة أو المتعذرة.

## ما الذي لا يفعله؟

- ليس parser كاملًا لـ CSS/SCSS/JS/TS/Dart/Swift/Kotlin/XML ولا يفهم AST أو cascade أو import resolution الكامل.
- لا يكتشف كل القيم الديناميكية أو string concatenation أو class names المبنية وقت التشغيل، ولا يغطي كل صياغات XML/Compose أو تعبيرات المنصات الأصلية.
- لا يثبت أن القيمة المباشرة مخالفة.
- لا يحسب التباين ولا يقيم التصميم المرئي.
- لا ينفذ DTCG Resolver Module كاملًا ولا JSON Pointer أو جميع extensions.
- لا يثبت أن token غير مستخدم؛ قد يكون مستخدمًا ديناميكيًا أو عبر أداة خارجية.

## قواعد تفسير المخرجات

1. تعامل مع `direct_value_candidates` باعتبارها قائمة مراجعة.
2. اقرأ السياق حول كل سطر، وافحص هل الملف تعريف Tokens أم consumer أم vendor/generated.
3. اربط المرشح بسياسة المشروع وبالرمز الدلالي المقابل إن وجد.
4. لا تنشئ Finding قبل تأكيد التصنيف.
5. استخدم `unresolved_references` و`circular_references` كمؤشرات تحتاج مراجعة؛ قد تكون مراجع متعددة الملفات أو صيغ غير مدعومة.
6. راجع `scan_errors`؛ وجود ملف فشل في التحليل يؤثر على Coverage.
