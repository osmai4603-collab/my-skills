---
name: markdown-format-and-portability
description: >-
  مهارة موحدة تجمع هويتي ومحتوى markdown-format-checker وmarkdown-portability
  دون فقد أي قاعدة أو تفصيل: تدقّق تنسيق ملفات Markdown وتصلحها وفق قواعد
  markdownlint (MD001-MD060)، وتراجع قابلية نقل الروابط والمسارات المحلية عبر
  Windows وmacOS وLinux (مسارات نسبية، أسماء ملفات كعناوين، منع المسارات المطلقة
  وfile://). استخدمها عند إنشاء أو مراجعة README أو ملفات التوثيق والخطط أو أي
  ملف .md، وعند ضبط إعدادات markdownlint/markdownlint-cli2 أو تدقيق الروابط.
version: "1.0.0"
merged_from:
  - markdown-format-checker
  - markdown-portability
---

# Markdown Format Checker & Portability (المهارة الموحدة لتنسيق وقابلية نقل Markdown)

## الهوية المزدوجة الموحّدة

تدمج هذه المهارة بشكل كامل مهارتين مستقلتين سابقتين مع الحفاظ على هويتهما وكامل محتواهما وقواعدهما دون فقد:

1. **الوحدة الأولى — `markdown-format-checker`:** تدقيق تنسيق ملفات Markdown وإصلاح تحذيرات وأخطاء `markdownlint` (`MD001`–`MD060`) وتوفير قالب عملي لبناء ملفات `.md` نظيفة ومتسقة.
2. **الوحدة الثانية — `markdown-portability`:** مراجعة وصيانة ملفات Markdown لضمان قابليتها للنقل والعمل عبر أنظمة التشغيل (Windows وmacOS وLinux) باستخدام روابط نسبية صحيحة وعناوين عرض مقروءة وخالية من المسارات المطلقة.

> **قاعدة التشغيل الموحد:** عند إنشاء أو مراجعة أي ملف `.md`، طبّق **الوحدتين معاً**: تحقق من قواعد التنسيق (`MD001`–`MD060`) **و**من قابلية نقل الروابط والمسارات (`portability`). شخّص أولاً، ثم أصلح بأقل تغيير يحافظ على المعنى التقني.

---

# الوحدة الأولى: Markdown Format Checker (`markdown-format-checker`)

## الهدف

مراجعة ملفات Markdown واكتشاف مشاكل التنسيق (أخطاء/تحذيرات lint) ثم إصلاحها بأسلوب
متسق، مع توفير دليل عملي لكتابة ملفات `.md` سليمة من البداية.

هذه الوحدة مبنية على قواعد مشروع `markdownlint` (المصدر: `حزمة markdownlint المحلية/`
وبالأخص `doc/Rules.md` و`README.md` و`.markdownlint.json`). القاعدة العامة: شخّص أولاً،
ثم أصلح بأقل تغيير يحافظ على المعنى.

## متى تُستخدم

- عند طلب "دقق/صلح تنسيق ملف md" أو "lint markdown".
- عند ظهور تحذيرات MDxxx من `markdownlint` أو `markdownlint-cli` / `markdownlint-cli2`.
- عند إنشاء README أو توثيق جديد وتريد بنية Markdown نظيفة.
- عند توحيد أسلوب العناوين والقوائم والجداول والروابط داخل مستودع.

## مصادر الحقيقة (Evidence)

1. اقرأ قواعد المشروع أولاً إن وُجدت:
   - `.markdownlint.json` / `.markdownlint.yaml` / `.markdownlint.yml` / `.markdownlintrc`
   - إعدادات `markdownlint-cli2` (`.markdownlint-cli2.*`) أو إعدادات الأداة المستخدمة.
2. إن لم توجد إعدادات، استخدم افتراضات markdownlint الافتراضية وصرّح بذلك.
3. لا تخترع قاعدة غير موجودة؛ اربط كل ملاحظة بمعرّف rule (مثل `MD022`) أو بدليل واضح.
4. لا تغيّر معنى المحتوى أو صياغته التقنية أثناء الإصلاح التنسيقي.

## سير العمل (Format Check)

1. **حدّد النطاق**: ملفات مستهدفة (`*.md`) أو مجلد توثيق. لا تفترض مسار `docs/`.
2. **اجمع الإعدادات**: اقرأ config المشروع؛ إن تعارضت الإعدادات مع إصلاح مقترح، اتبع config.
3. **شغّل الفحص** (إن كانت الأداة متاحة):
   - `npx --yes markdownlint-cli2 "**/*.md"` (يفضّل، يدعم glob وconfig حديثة)
   - أو `npx --yes markdownlint-cli --config .markdownlint.json "**/*.md"`
   - أو استخدم أداة المشروع المثبتة محلياً (`npm run lint` / سكربت موجود).
4. **صنّف النتائج**: خطأ/تحذير حسب المخرجات، ثم اجمعها حسب rule والملف.
5. **أصلح من الجذر**: أصلح السبب (بنية/نمط) لا العرض فقط؛ أعد التشغيل حتى صفر مشاكل أو حتى العوائق الموثقة.
6. **تحقق**: أعد lint، ثم راجع أن الروابط والعناوين والكود لم يتغير معناها.
7. **أبلغ**: اذكر الملفات المفحوصة، القواعد التي ظهرت، ما تم إصلاحه، وما بقي (مع السبب).

## خريطة التحذيرات/الأخطاء الشائعة (markdownlint)

### A. العناوين (Headings)

| Rule | المشكلة | الإصلاح |
| --- | --- | --- |
| MD001 | تخطي مستوى عنوان (H1 ثم H3) | زد مستوى واحداً فقط في كل مرة. |
| MD003 | تداخل أنماط العناوين | اختر نمطاً واحداً (`atx` مثل `#`) حسب config. |
| MD018/MD019 | مسافة ناقصة/زائدة بعد `#` | مسافة واحدة بعد `#`. |
| MD020/MD021 | مسافة خاطئة في ATX المغلق | مسافة واحدة داخل `# ... #`. |
| MD022 | لا يوجد سطر فارغ حول العنوان | سطر فارغ قبل وبعد العنوان (عدا بداية/نهاية الملف). |
| MD023 | عنوان غير مبتدئ من أول السطر | أزل المسافة البادئة قبل `#`. |
| MD024 | عناوين مكررة بنفس النص | اجعل العناوين مميزة أو فعّل `siblings_only` حسب الحاجة. |
| MD025 | أكثر من H1 في نفس الملف | H1 واحد فقط (عادة عنوان المستند). |
| MD026 | ترقيم/علامة ترقيم زائدة في نهاية العنوان | احذف punctuation غير الضروري. |
| MD041 | أول سطر ليس عنواناً علوياً | ابدأ الملف بـ `# عنوان` (أو front matter ثم H1 حسب config). |

### B. القوائم والمسافات البادئة

| Rule | المشكلة | الإصلاح |
| --- | --- | --- |
| MD004 | نمط تعداد نقطي غير متسق (`* + -`) | وحّد النمط (غالباً `-`). |
| MD005 | محاذاة عناصر نفس المستوى غير متسقة | صحّح الإزاحة للمستوى نفسه. |
| MD007 | إزاحة قائمة غير مرتبة خاطئة | استخدم عدد مسافات ثابت (غالباً 2). |
| MD029 | ترقيم قائمة مرتبة غير صحيح | استخدم `1. 2. 3.` أو نمط config. |
| MD030 | عدد مسافات بعد علامة القائمة | مسافة واحدة بعد `-`/`1.`. |
| MD032 | لا سطر فارغ حول القائمة | افصل القائمة بأسطر فارغة. |

### C. الأسطر الفارغة والمسافات

| Rule | المشكلة | الإصلاح |
| --- | --- | --- |
| MD009 | مسافات زائدة نهاية السطر | احذف trailing spaces (إلا كسر سطر مقصود وفق config). |
| MD010 | استخدام Tab | استبدل Tabs بمسافات. |
| MD012 | أسطر فارغة متتالية كثيرة | سطر فارغ واحد كحد أقصى. |
| MD047 | الملف لا ينتهي بسطر جديد واحد | أنهِ الملف بـ newline واحد. |
| MD058 | لا سطر فارغ حول الجداول | سطر فارغ قبل الجدول وبعده. |

### D. الكود والاقتباس

| Rule | المشكلة | الإصلاح |
| --- | --- | --- |
| MD014 | `$` قبل أوامر بدون إخراج | احذف `$` أو أضف المخرجات. |
| MD031 | لا سطر فارغ حول fenced code block | سطر فارغ قبل/بعد كتلة الكود. |
| MD040 | كتلة كود مسيّجة بلا لغة | حدد اللغة: ` ```bash `, ` ```json `, ` ```text`... |
| MD046 | نمط كتلة الكود غير متسق | استخدم fenced (```) أو indented حسب config. |
| MD048 | نمط fence غير متسق | وحّد `` ` `` أو `~` (غالباً backtick). |
| MD027/MD028 | مسافات/سطر فارغ خاطئ في blockquote | `> نص` بمسافة واحدة، ولا تترك blockquote فارغاً داخلياً. |

### E. الروابط والصور

| Rule | المشكلة | الإصلاح |
| --- | --- | --- |
| MD011 | صيغة رابط معكوسة | استخدم `[text](url)`. |
| MD034 | URL مكشوف بدون صيغة رابط | `<https://...>` أو `[نص](https://...)`. |
| MD039 | مسافات داخل نص الرابط | `[text](url)` بدون مسافات داخل الأقواس. |
| MD042 | رابط فارغ | أضف وجهة صحيحة أو احذف الرابط. |
| MD045 | صورة بلا alt text | `![وصف](image.png)`. |
| MD051 | رابط fragment غير صالح | تأكد أن `#heading` موجود فعلاً. |
| MD052/MD053 | مرجع رابط/صورة غير معرف أو غير مستخدم | عرّف المرجع أو احذف التعريف/الاستخدام الزائد. |
| MD054/MD059 | نمط رابط/صورة غير متسق أو نص رابط غير وصفي | اتبع نمط config واستخدم نصاً يصف الوجهة. |

### F. الجداول وHTML وبقية القواعد

| Rule | المشكلة | الإصلاح |
| --- | --- | --- |
| MD033 | HTML مضمّن | تجنبه أو أضفه لقائمة `allowed_elements` عند الضرورة. |
| MD035 | نمط horizontal rule غير متسق | استخدم `---`. |
| MD036 | استخدام Bold/Italic كعنوان | استخدم `##` للعناوين. |
| MD037/MD038 | مسافات داخل emphasis/code span | لا تضع مسافات داخل `*em*` أو `` `code` ``. |
| MD044 | أسماء Proper names بإملاء خاطئ | اتبع قائمة الأسماء المعتمدة (مثل JavaScript/Node.js). |
| MD049/MD050 | نمط emphasis/strong غير متسق | وحّد `*italic*` و`**bold**`. |
| MD055/MD056 | نمط pipes/عدد أعمدة الجدول غير متسق | أصلح شكل الجدول وعدد الأعمدة. |
| MD060 | محاذاة/نمط أعمدة الجدول | حافظ على نمط جدول ثابت. |

## كيفية بناء ملف Markdown منسق (قالب عملي)

````markdown
# عنوان المستند

فقرة افتتاحية قصيرة توضّح الغرض.

## قسم رئيسي

نص واضح. استخدم فقرات قصيرة.

- عنصر قائمة
- عنصر آخر
  - عنصر فرعي بمسافتين

## مثال كود

```bash
echo "hello"
```

## جدول

| العمود | الوصف |
| --- | --- |
| A | قيمة |

## روابط

استخدم [README.md](./README.md) لروابط الملفات، و<https://example.com> للروابط الخارجية.
````

### قواعد كتابة سريعة

- عنوان H1 واحد في الأعلى.
- سطر فارغ قبل/بعد العناوين، القوائم، الجداول، وكتل الكود.
- حدد لغة كل fenced code block (`text` عند عدم وجود لغة).
- لا تضع مسافات زائدة في نهاية الأسطر.
- استخدم نمطاً واحداً للرموز: `-` للقوائم، `*` للـ emphasis/strong (أو حسب config).
- أنهِ الملف بسطر جديد واحد.
- اجعل نص الرابط وصفياً؛ لا تضع URL عارياً.
- لا تستخدم HTML إلا عند الضرورة.

## إعدادات موصى بها (baseline)

ابدأ من إعدادات المشروع. إن لم توجد، استخدم baseline قريب من markdownlint:

```json
{
  "default": true,
  "MD013": { "line_length": 120, "code_blocks": false, "tables": false },
  "MD033": false,
  "MD041": true,
  "MD046": { "style": "fenced" },
  "MD048": { "style": "backtick" }
}
```

عدّل القيم حسب سياسة المستودع. مثال صارم (من مشروع markdownlint): يفرض `line-length`
صارم، fenced code blocks، backticks، وأسماء Proper محددة — وهذا مناسب لمشاريع تريد انضباطاً عالياً.

## التعامل مع الاستثناءات

- عطّل قاعدة لمقطع محدد فقط عند الضرورة:
  - `<!-- markdownlint-disable MD013 -->` ... `<!-- markdownlint-enable MD013 -->`
  - أو `<!-- markdownlint-disable-next-line MD033 -->` للسطر التالي.
- لا تعطل كل القواعد عالمياً إلا كحل مؤقت موثق.
- أي استثناء يجب أن يكون له سبب (مثال: جدول عريض، HTML مطلوب، snippet غير مكتمل).

## قائمة تحقق Format Checker

- [ ] لا توجد أخطاء MDxxx مفتوحة (أو تم توثيق الاستثناء).
- [ ] العناوين متدرجة ومنسقة بسطر فارغ حولها.
- [ ] القوائم والجداول والكود مفصولة بأسطر فارغة.
- [ ] كل code fence له لغة.
- [ ] لا روابط مكسورة/فارغة/معكوسة، ونص الرابط وصفي.
- [ ] لا مسافات زائدة، ولا Tabs، ونهاية الملف newline واحد.
- [ ] تم الحفاظ على معنى المحتوى دون تغيير تقني غير مقصود.

## حدود وحدة التنسيق

- تعالج مشاكل قابلية نقل المسارات/الروابط المحلية في **الوحدة الثانية (`markdown-portability`)** أدناه ضمن هذه المهارة الموحدة.
- لا تراجع جودة المحتوى أو اكتماله (استخدم `documentation-auditor-2.0`).
- لا تفرض أسلوباً يخالف config المشروع أو قراراته المعتمدة.

---

# الوحدة الثانية: Markdown Portability and Maintenance (`markdown-portability`)

## Purpose

Keep Markdown documents consistent and usable across Windows, macOS, and Linux.
Internal links must resolve from the document's location, and file links should
show the filename in the rendered preview rather than a filesystem path.

## Rules

1. Never put machine-specific absolute paths in Markdown, including `file://`
   links, Unix home paths, Windows drive paths, or UNC paths.
2. Link to local files with paths relative to the Markdown file. Use forward
   slashes in Markdown link targets on every operating system.
3. Use a concise, human-readable link label. For a file, prefer its filename.
   Do not use the target path as the visible label.
4. Include a heading fragment when it helps navigation, while keeping the
   filename as the visible label.
5. Use descriptive labels for directory links; do not expose the directory
   path as visible text.
6. Preserve valid external `https://` links. Do not rewrite URLs as local paths.
7. Avoid embedding local filesystem paths in prose, tables, HTML, or examples.
   When a file must be identified, link its filename. When documenting a
   command or a required project-relative location, use a project-relative
   path and make clear that it is relative to the repository root.
8. Do not change technical meaning, headings, or unrelated prose while fixing
   link portability.

## Workflow (Portability Audit)

1. Confirm the requested scope. If the user asks for all documentation, include
   every Markdown file recursively in the named directories, including hidden
   directories such as `.agent/`.
2. Inventory the Markdown files and search for:
   - `file://` links and machine-specific absolute paths.
   - Local links whose visible label is a path.
   - Markdown links, reference links, and raw file references that may be
     operating-system dependent.
3. For each local link, calculate its target relative to the containing
   Markdown file. Do not assume the repository root is the link base.
4. Make only necessary edits. Keep filenames in link labels and use `/` in
   targets, even when working on Windows.
5. Verify every changed target exists. When auditing a directory, verify all
   local file links in the full requested scope; directory links may resolve
   to directories rather than files.
6. Repeat the absolute-path and path-label searches after editing. Report the
   scope, number of Markdown files and links checked, any remaining exceptions,
   and the exact validation results.

## Validation (Portability)

Use the repository's available search and scripting tools. A portable audit
should:

- Search Markdown content for `file://`, Unix home paths, Windows drive paths,
  and UNC paths. Exclude ordinary `https://` URLs from absolute-path findings.
- Parse inline Markdown links and reference-style links where practical.
- Resolve each local target against the containing Markdown file's directory,
  accounting for optional heading fragments and URL-encoded characters.
- Check that file targets exist and that directory targets are directories.
- Flag file links whose displayed label is a path instead of a filename or
  descriptive text.

Do not treat every slash as an absolute path: external URLs, heading anchors,
code samples, and repository-relative paths can be valid. Inspect matches in
context before changing them.

---

# قائمة التحقق الموحدة النهائية (Format + Portability)

- [ ] اجتياز فحص `markdownlint` وفق إعدادات المشروع (أو توثيق أي استثناء مع السبب).
- [ ] خلو الملفات من المسارات المطلقة الخاصة بالجهاز (`file://`، مسارات home، أحرف الأقراص، UNC).
- [ ] استخدام مسارات نسبية بشرطات أمامية (`/`) في جميع الروابط المحلية.
- [ ] استخدام أسماء الملفات أو أوصاف مقروءة كنص ظاهر للروابط (دون كشف المسار كنص مرئي).
- [ ] وجود جميع أهداف الروابط المحلية (ملفات أو مجلدات) والتحقق منها فعلياً.
- [ ] الحفاظ الكامل على المعنى التقني والمحتوى الأصلي.
