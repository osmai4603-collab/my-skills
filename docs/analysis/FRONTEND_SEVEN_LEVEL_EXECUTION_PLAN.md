# الخطة التنفيذية لتغطية المستويات السبعة في منظومة Frontend Skills

**خطة سد الفجوات المعمارية والهندسية والتقنية والتشغيلية والأمنية والإنتاجية وفق المصادر الرسمية**

| الحقل | القيمة |
|---|---|
| Document ID | `FE-PLAN-001` |
| Version | `1.0.0` |
| Status | `Executing — Deliverables Built` |
| Date | `2026-12-20` |
| Reference Standard | [FRONTEND_SKILL_DEVELOPMENT_STANDARD.md](file:///home/osm/my-skills/docs/guides/FRONTEND_SKILL_DEVELOPMENT_STANDARD.md) (`FSD-STD-001`) |
| Quality Gates Basis | [SEVEN_LEVEL_QUALITY_GATES_FRAMEWORK.md](file:///home/osm/my-skills/docs/guides/SEVEN_LEVEL_QUALITY_GATES_FRAMEWORK.md) (`SWL-QG-001`) |
| Shared Governance | [SHARED_CONTRACTS.md](file:///home/osm/my-skills/frontend-skills/SHARED_CONTRACTS.md) |

---

## 1. الهدف التنفيذي

الانتقال بمنظومة `frontend-skills/` من تغطية **الطبقة البصرية وتجربة المستخدم فقط** (8 مهارات حالية) إلى تغطية **كامل المستويات السبعة لبناء البرمجيات** عبر إضافة **3 مهارات متخصصة جديدة** مبنية بالكامل على مصادر رسمية موثوقة، دون أي تداخل أو ازدواجية مع المهارات الثماني القائمة.

```mermaid
flowchart LR
    subgraph Existing["المهارات القائمة (8 مهارات — UI / UX / Visual / Tokens)"]
        E1["color-contrast / typography / ui-design / motion"]
        E2["responsive-layout / design-system-tokens / forms-ux / usability"]
    end
    subgraph New["المهارات الجديدة (3 مهارات — إغلاق الفجوات)"]
        N1["1. frontend-security-auditor<br/>(QG-6: Security)"]
        N2["2. frontend-architecture-engineering-auditor<br/>(QG-1, QG-2, QG-3, QG-4)"]
        N3["3. frontend-operations-reliability-auditor<br/>(QG-5: Ops & QG-7: Productivity/DevEx)"]
    end
    Existing --> SC["SHARED_CONTRACTS.md<br/>(Ownership & Boundary Routing)"]
    New --> SC
```

---

## 2. مراحل الخطة التنفيذية ومخرجاتها

### المرحلة 1: سد الفجوة الأمنية (`QG-6 — Security Gate`) — *الأولوية القصوى*

* **المخرج:** حزمة مهارة `frontend-skills/frontend-security-auditor/`
* **المصادر الرسمية المعتمدة:**
  * `OWASP ASVS v4.0.3 / v5` (Client-Side, Session, Auth, Validation, Headers)
  * `OWASP XSS Prevention Cheat Sheet` & `OWASP DOM-based XSS Cheat Sheet`
  * `W3C Content Security Policy (CSP Level 3)` & `Subresource Integrity (SRI)`
  * `NIST SP 800-218 (SSDF)` (Secrets, SCA, Supply Chain)
* **نطاق الملكية:** كشف مصارف `XSS` (`innerHTML`, `dangerouslySetInnerHTML`, `eval`)، تدقيق `CSP` وترويسات الأمان، أمان تخزين التوكنز والجلسات (`HttpOnly Cookies` مقابل `localStorage`)، حماية `CSRF/CORS`، سلامة الموارد الخارجية (`SRI`)، وفحص الأسرار والاعتماديات (`npm/lockfile SCA`).
* **حدود الفصل:** لا تتدخل في تجربة إدخال النماذج أو رسائل UX (`forms-ux-auditor`).

### المرحلة 2: سد الفجوة الوظيفية والمعمارية والهندسية والتقنية (`QG-1..QG-4`)

* **المخرج:** حزمة مهارة `frontend-skills/frontend-architecture-engineering-auditor/`
* **المصادر الرسمية المعتمدة:**
  * `ISO/IEC/IEEE 42010:2022` & `The C4 Model` (معمارية الواجهة وسجلات `ADRs`)
  * `ISO/IEC 25010:2023` (Functional Suitability & Maintainability: Modularity, Analyzability, Testability)
  * `SWEBOK v4` (Software Design, Construction, Testing Pyramid)
  * `The Twelve-Factor App` (Externalized Config, Build/Release/Run)
  * `Google / W3C Core Web Vitals` (`LCP ≤ 2.5s`, `INP ≤ 200ms`, `CLS ≤ 0.1` عند المئوي الـ 75)
* **نطاق الملكية:** اكتمال حالات الشاشة الوظيفية (`Loading/Empty/Error/Success` منطقيًا)، معمارية إدارة الحالة وجلب البيانات والكاش (`Server vs Client State`)، تقسيم الحزم والتوجيه (`Code Splitting & Routing`)، صرامة `TypeScript/ESLint`، هرم الاختبارات (`Unit/Component/E2E`)، إتاحة الوصول البرمجية (`ARIA/Semantic DOM`)، وإعدادات البناء والأصول (`Core Web Vitals`).
* **حدود الفصل:** تحيل التباين الرقمي لـ `color-contrast-auditor`، والتوكنز لـ `design-system-tokens-auditor`، والتخطيط المكاني لـ `responsive-layout-auditor`.

### المرحلة 3: سد الفجوة التشغيلية والإنتاجية (`QG-5 & QG-7`)

* **المخرج:** حزمة مهارة `frontend-skills/frontend-operations-reliability-auditor/`
* **المصادر الرسمية المعتمدة:**
  * `Google SRE Book & Workbook` (`SLIs`, `SLOs`, `Error Budgets`, `Burn-Rate`, `Blameless Post-mortems`)
  * `OpenTelemetry Browser Semantic Conventions` (`browser.*`, `browser.web_vital`, `@opentelemetry/sdk-trace-web`)
  * `Google Cloud DORA 5-Metric Model` (`DF`, `Lead Time`, `FDRT`, `CFR`, `Deployment Rework Rate`)
  * `SPACE & DevEx Frameworks` (Feedback Loops, Cognitive Load, Anti-Goodhart)
* **نطاق الملكية:** قياس المستخدم الفعلي (`RUM`)، تتبع الأخطاء والاستثناءات في الإنتاج (`Error Boundaries` + `Source Maps`)، مواصفات `OpenTelemetry Browser`، أهداف الموثوقية (`Web Vitals SLOs`)، جاهزية التراجع وأعلام الميزات (`Feature Flags / Rollback`)، وكفاءة خط `CI/CD` وتجربة المطور (`Storybook / Visual Regression / Build Speed`).

### المرحلة 4: التكامل الحوكمي والتحقق الآلي (`Governance & Validation`)

* **المخرجات:**
  1. تحديث [SHARED_CONTRACTS.md](file:///home/osm/my-skills/frontend-skills/SHARED_CONTRACTS.md) لإدراج المهارات الثلاث في مصفوفة الملكية (`§3`) ومصفوفة توجيه الحدود (`§5`).
  2. تشغيل [validate_packages.py](file:///home/osm/my-skills/frontend-skills/validate_packages.py) للتحقق من سلامة كافة الروابط والمراجع (`TOTAL_BROKEN=0`).

---

## 3. هيكل الملفات القياسي لكل مهارة جديدة (وفق `FSD-STD-001`)

تلتزم كل مهارة جديدة بالهيكل التالي:

```text
frontend-skills/<skill-name>/
├── SKILL.md                               # الهوية، الحدود، سياسة التحميل، خطوات التدقيق
├── README.md                              # دليل الاستخدام السريع والنطاق
├── CHANGELOG.md                           # سجل الإصدارات
├── VERSION                                # رقم الإصدار الدلالي (1.0.0)
├── references/
│   ├── reference-loading-policy.md        # قواعد التحميل التدريجي للمراجع
│   ├── criteria-catalog.md                # كتالوج المعايير المرقمة ومستوى الإلزام
│   └── official-sources.md                # فهرس المصادر الرسمية المعتمدة بالروابط
└── templates/
    └── audit-report-template.md           # قالب التقرير المتوافق مع Canonical Finding Contract
```

---

## 4. معايير قبول الخطة (`Definition of Done`)

1. وجود ملفات كل مهارة كاملة دون روابط مكسورة.
2. استناد كل معيار داخل `criteria-catalog.md` إلى مصدر رسمي موثق في `official-sources.md`.
3. تحديث `SHARED_CONTRACTS.md` لمنع أي تضارب في الملكية مع المهارات الثماني القائمة.
4. اجتياز أداة `python3 frontend-skills/validate_packages.py` بنتيجة `TOTAL_BROKEN=0`.
