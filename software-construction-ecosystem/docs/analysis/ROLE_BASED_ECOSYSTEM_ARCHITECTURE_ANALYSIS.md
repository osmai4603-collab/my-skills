# التحليل المعماري المعمق: إعادة هيكلة منظومة بناء البرمجيات (`software-construction-ecosystem`) وفق نموذج الأدوار الهندسية

| الحقل | القيمة |
|---|---|
| **Document ID** | `ANA-SCE-ROLE-001` |
| **Version** | `1.0.0` |
| **Status** | `Proposed — Deep Architectural Analysis` |
| **Date** | `2026-12-22` |
| **Target Ecosystem** | `software-construction-ecosystem` (الحالي: `v0.6.1`) |
| **Governing Standard** | `SKL-STD-001 v1.2.0` + `ADR-SCE-001..011` |
| **Reference Basis** | `ISO/IEC/IEEE 12207`, `SWEBOK v4`, `SFIA 9`, `Team Topologies`, `NIST SSDF (SP 800-218)`, `NIST NICE (SP 800-181)`, `Microsoft SDL`, `Google SRE`, `DORA / Accelerate`, `MetaGPT / ChatDev SOPs` |
| **Language** | العربية، مع الإبقاء على المصطلحات التقنية ومعرفات العقود والملفات بالإنجليزية |

---

## 1. الملخص التنفيذي (Executive Summary)

تعمل منظومة `software-construction-ecosystem` حاليًا (الإصدار `v0.6.1`) بهيكل **مسطح متمحور حول المهارة (`Skill-Centric Flat Layout`)** يضم 15 مجلدًا تحت `skills/` (13 مهارة تخصصية + مهارة تنسيق `software-construction-orchestrator` + مسودة `transformation-migration-engineer`)، مدعومةً بـ 14 عقدًا بصيغة JSON Schema Draft 2020-12، ومحرك تشغيل أولي بلغة Go (`orchestrator-runtime/`)، وطبقة تدقيق مستقلة (`software-levels` QG-1..QG-7).

على الرغم من قوة الأساس التعاقدي والحوكمي للمنظومة الحالية (فصل التنفيذ عن التحقق `Implemented != Verified`، استقلالية التدقيق `ADR-SCE-001`، وملفات السياق `ContextProfile`)، فإن الهيكلة الحالية تعاني من **اختلاط مفهومي بين "الدور الهندسي" و"المهارة الفردية"**؛ إذ يضم كل مجلد تحت `skills/` ملف `SKILL.md` واحدًا فقط، مما يضخم العبء المعرفي (`Cognitive Load`) داخل المهارة الواحدة، ويُضعف قابلية إعادة الاستخدام والتركيب، كما يفتقد أدوارًا حيوية في دورة حياة بناء الأنظمة وتطويرها (مثل: **مدير المنتج `Product Manager`**، و**أخصائي اكتشاف الأنظمة القائمة والصيانة `Brownfield & Maintenance`**).

تقترح هذه الدراسة **إعادة بناء المنظومة وفق النموذج المتمحور حول الأدوار (`Role-Based Software Engineering Ecosystem`)** المستند إلى المعايير الدولية الموثوقة، بحيث تحاكي المنظومة **شركة هندسة برمجيات متكاملة**:

- **صاحب الشركة (`Company Owner / Human Authority`)** يحدد الرؤية والأولويات ويمنح الموافقات الحرجة.
- **منسق التسليم الهندسي (`Delivery Orchestrator`)** يدير تدفق العمل، حزم العمل (`WorkPackages`)، التبعيات، حدود العمل المتزامن (`WIP Limits`)، والتسليمات (`Handoffs`).
- **15 دورًا هندسيًا متخصصًا** موزعة على **4 طبقات تنظيمية (`Planes`)**، ولكل دور **مجلده المستقل (`roles/<role-slug>/`)** الذي يحتوي على:
  1. **خصائصه (`Properties & Attributes`)** ومستوى مسؤوليته (`SFIA Level`) وصلاحياته.
  2. **مهاراته المتعددة (`skills/`)** المجزأة وظيفيًا بدل حشرها في ملف واحد.
  3. **أساليبه وإجراءات العمل المعيارية (`methods / SOPs`)** لثلاثة مسارات رئيسية: البناء الجديد (`Greenfield`)، التعديل على نظام قائم (`Brownfield`)، وتطوير ميزات جديدة (`Feature Evolution`).
  4. **عقوده (`contracts/`)** من مدخلات ومخرجات وقواعد تسليم.
  5. **تكامله (`Integration`)** مع بقية الأدوار ومع بوابات الجودة المستقلة (`QG-1..QG-7`).

---

## 2. الأساس المرجعي من المصادر الرسمية الموثوقة (Authoritative Sources)

تم استخلاص هيكلة الأدوار المقترحة من تقاطع **8 أطر ومعايير دولية معتمدة**:

| المصدر / المعيار | الجهة المرجعية | ما تم استخلاصه واعتماده في المنظومة |
|---|---|---|
| **ISO/IEC/IEEE 12207** | ISO / IEEE | تصنيف عمليات دورة الحياة (الاتفاق، التمكين المؤسسي، الإدارة التقنية، العمليات التقنية: المتطلبات، المعمارية، التصميم، البناء، التكامل، التحقق، التشغيل، الصيانة) وربطها بأدوار أصحاب المصلحة (`Acquirer`, `Supplier`, `Developer`, `Integrator`, `Maintainer`, `Operator`). |
| **SWEBOK v4** | IEEE Computer Society | تحديد مجالات المعرفة الهندسية (`Knowledge Areas`) وضمان عدم تداخل الكفاءات بين تحليل المتطلبات، التصميم المعماري، البناء، الاختبار، والصيانة. |
| **SFIA (Skills Framework for the Information Age)** | SFIA Foundation | تعريف الدور بوصفه **تركيبة من (مهارات محددة + مستوى مسؤولية من 1 إلى 7)** استنادًا إلى 5 خصائص: الاستقلالية (`Autonomy`)، التأثير (`Influence`)، التعقيد (`Complexity`)، المهارات التجارية، والمعرفة. |
| **Team Topologies** | Skelton & Pais | تقسيم المنظومة إلى 4 أنماط فرق/أدوار (`Stream-aligned`, `Platform`, `Enabling`, `Complicated-subsystem`) لضبط العبء المعرفي (`Cognitive Load`)، وتحديد 3 أنماط تفاعل رسمية (`Collaboration`, `X-as-a-Service`, `Facilitation`). |
| **NIST SSDF (SP 800-218), NIST NICE (SP 800-181), Microsoft SDL** | NIST / Microsoft | تطبيق مبدأ الأمن المبكر (`Shift-Left Security`): أدوار `Secure Software Development`, `Security Architect`, `AppSec Assessment`، وإلزامية نمذجة التهديدات (`STRIDE`)، و`SBOM`، وفصل الصلاحيات. |
| **Google SRE & Platform Engineering** | Google | الفصل الصريح بين **مهندس البرمجيات (`SWE`)** الذي يبني منطق الأعمال، و**مهندس المنصة (`Platform Engineer`)** الذي يبني المسارات الذهبية (`Golden Paths / IDP`) للفرق، و**مهندس الاعتمادية (`SRE`)** الذي يدير `SLIs/SLOs`، ميزانية الأخطاء (`Error Budgets`)، تقليص العمل اليدوي (`Toil`)، والاستجابة للحوادث. |
| **DORA / Accelerate & Leadership Triad** | Google Cloud DORA / Forsgren et al. / Will Larson | ربط الأدوار بمقاييس التسليم (`Deployment Frequency`, `Lead Time`, `CFR`, `MTTR`)، واعتماد **ثلاثي القيادة (`Product Manager + Engineering Manager/Orchestrator + Tech Lead/Staff Architect`)**، وتقليل حجم الدفعات (`Small Batch Sizes`)، وفك الاقتران المعماري (`Loosely Coupled Architecture`). |
| **MetaGPT / ChatDev Multi-Agent SOPs** | أبحاث هندسة البرمجيات متعددة الوكلاء | تطبيق معادلة $\text{Code} = \text{SOP}(\text{Team})$: منع الهلوسة وانحراف السياق عبر إلزام كل دور بإجراءات عمل معيارية (`SOPs`) ومخرجات مهيكلة (`Structured Artifacts`) وحلقات مراجعة مغلقة (`Review Loops`) بدل المحادثات الحرة. |

---

## 3. تشخيص المنظومة الحالية وتحليل الفجوات (Current State & Gap Analysis)

### 3.1 نقاط القوة في المنظومة الحالية (`v0.6.1`) التي يجب الحفاظ عليها

1. **الحوكمة والعقود الصارمة:** وجود `SKL-STD-001 v1.2.0` و14 مخطط JSON Schema Draft 2020-12 (`Requirement@2.0.0`, `DataArchitectureArtifact`, `APIContractArtifact`, `ImplementationArtifact`, `ChangeSet v1.1.0`, `Handoff`, `ValidationResult`, `ContextProfile`, `ProfileResolutionRecord`).
2. **فصل التنفيذ عن التحقق والتدقيق (`ADR-SCE-001`):** الباني يقدّم دليلاً (`Evidence`) ولا يصدر حكم جودة (`QG Verdict`)؛ بوابات الجودة السبع (`software-levels` QG-1..QG-7) تبقى مستقلة تمامًا.
3. **حماية الأنظمة القائمة (`Brownfield Safety`):** اشتراط `Workspace Baseline` قبل أي تعديل، ومنع التعديل الصامت على العقود أو الإنتاج دون تفويض صريح.
4. **وجود نواة تشغيلية (`orchestrator-runtime/`):** محرك Go يدعم التحقق من DAG، منع تضارب الكتابة (`Write-set conflict avoidance`)، سجل أحداث JSONL (`Event Journal`)، وإعادة التشغيل الآمن.

### 3.2 الفجوات الهيكلية والتنظيمية الحالية

1. **الخلط بين الدور (`Role`) والمهارة (`Skill`):**
   المجلدات الحالية تحت `skills/` تحمل أسماء أدوار (مثل `backend-construction-engineer`) لكنها مُصاغة كمهارة واحدة ضخمة (`SKILL.md`). هذا يجعل المهارة الواحدة تحاول تغطية عدة تخصصات فرعية دون تجزئة (`Granularity`)، ويجعل التعديل أو إعادة الاستخدام مكلفًا معرفيًا.
2. **غياب دور مدير المنتج (`Product Manager`) واكتشاف القيمة:**
   تبدأ المنظومة حاليًا بـ `system-requirements-engineer` مباشرة، مما يترك فجوة بين "فكرة صاحب الشركة" و"المتطلبات الهندسية". لا يوجد دور مسؤول عن تجزئة الميزات إلى دفعات صغيرة (`DORA Small Batches`)، تحليل الجدوى والقيمة، وإدارة خارطة الطريق (`Roadmap`) وتطور الميزات (`Feature Evolution`).
3. **عدم تغطية مسار التعديل والصيانة (`Brownfield Discovery & Maintenance`) بشكل صريح:**
   المتطلبات الحقيقية لأي شركة برمجيات تشمل: (أ) بناء نظام جديد، (ب) تعديل نظام قائم، (ج) إضافة ميزات وتطويره. حاليًا، `transformation-migration-engineer` مجرد مسودة هيكلية (`0.1.0 skeleton`) غير مدمجة في المعمارية الرئيسية، ولا يوجد توصيف واضح لعملية عكس هندسة النظام القائم (`Brownfield Reverse-Engineering`) وإدارة الدين التقني (`Technical Debt`).
4. **غياب الخصائص والأساليب القياسية للدور (`Role Properties & Methods`):**
   لا يوجد ملف تعريفي موحد لكل دور يحدد: مستوى الاستقلالية (`SFIA Level`)، نمط التفاعل (`Team Topologies Mode`)، حدود التفويض، الأدوات المسموحة، وإجراءات التشغيل (`SOPs`) حسب نوع المشروع (`Greenfield / Brownfield / Evolution`).
5. **غياب آلية التوسع للأنظمة الفرعية المعقدة (`Complicated-Subsystem Slot`):**
   عند الحاجة لبناء محرك ذكاء اصطناعي، أو معالجة وسائط، أو خوارزميات تشفير متخصصة، لا يوجد قالب دور قياسي لإضافته دون كسر العقود.

---

## 4. المعمارية المستهدفة: المنظومة المتمحورة حول الأدوار (`Role-Based Architecture`)

### 4.1 النموذج التنظيمي الشامل (4 طبقات + طبقة التدقيق المستقلة)

تُنظَّم المنظومة في هيكل يشبه شركة هندسة برمجيات حديثة عالية الأداء:

```mermaid
flowchart TB
    OWNER["صاحب الشركة / المفوّض البشري<br/>Company Owner (Human Authority)<br/>الرؤية، الميزانية، قبول المخاطر، اعتماد الإنتاج"]

    subgraph PLANE0["الطبقة 0: طبقة القيادة والتنسيق (Control & Management Plane)"]
        ORCH["1. Delivery Orchestrator<br/>(Engineering Manager & Workflow Control)<br/>WorkPackages, DAG, WIP Limits, Handoffs"]
    end

    subgraph PLANE1["الطبقة 1: طبقة المنتج والاكتشاف (Product & Discovery Plane)"]
        PM["2. Product Manager<br/>الرؤية، تجزئة الدفعات، الأولويات"]
        REQ["3. Requirements Analyst<br/>SRS, Requirement@2.0.0, RTM"]
        UX["4. UX/UI Designer<br/>الرحلات، التصميم، الوصولية"]
    end

    subgraph PLANE2["الطبقة 2: طبقة المعمارية والتصميم (Architecture & Design Plane)"]
        DOM["5. Domain Architect<br/>Bounded Contexts, Invariants"]
        ARC["6. Solution & Staff Architect<br/>C4/arc42, ADRs, Brownfield Discovery"]
        DATA["7. Data Architect<br/>Data Models, Transactions, Retention"]
        API["8. API Contract Architect<br/>OpenAPI/AsyncAPI, Compatibility"]
    end

    subgraph PLANE3["الطبقة 3: طبقة البناء والتكامل (Stream-Aligned Construction Plane)"]
        BE["9. Backend Engineer<br/>Services, DB Migrations, Workers"]
        FE["10. Frontend Engineer<br/>UI Shell, State, API Clients"]
        INT["11. System Integrator<br/>Cross-System Adapters, E2E"]
        MIG["12. Migration & Evolution Engineer<br/>Brownfield Cutover, Rollback, Refactoring"]
    end

    subgraph PLANE4["الطبقة 4: طبقة المنصة والجودة والأمن والاعتمادية (Platform & Enabling Plane)"]
        QE["13. Quality Engineer<br/>Test Strategy, Automation, CI Gates"]
        SEC["14. Security Engineer<br/>Threat Model, SDL, SBOM, Controls"]
        PLT["15. Platform Engineer<br/>IDP, Golden Paths, CI/CD, IaC"]
        SRE["16. SRE & Observability Engineer<br/>OTel, SLOs, Error Budgets, Runbooks"]
    end

    subgraph AUDIT["طبقة التدقيق المستقلة (Independent Audit Plane — software-levels)"]
        QG["QG-1..QG-7 Quality Gates<br/>Functional, Arch, Eng, Tech, Ops, Sec, Prod"]
    end

    OWNER -->|"Goals, Approvals, Risk Decisions"| ORCH
    ORCH -.->|"Coordinates & Schedules"| PLANE1
    ORCH -.->|"Coordinates & Schedules"| PLANE2
    ORCH -.->|"Coordinates & Schedules"| PLANE3
    ORCH -.->|"Coordinates & Schedules"| PLANE4

    PLANE1 -->|"Approved Specs & Journeys"| PLANE2
    PLANE2 -->|"Versioned Contracts & ADRs"| PLANE3
    PLANE4 -.->|"Enabling / X-as-a-Service / Security Guardrails"| PLANE1
    PLANE4 -.->|"Enabling / X-as-a-Service / Security Guardrails"| PLANE2
    PLANE4 -.->|"Enabling / X-as-a-Service / Security Guardrails"| PLANE3

    PLANE1 -.->|"Evidence"| QG
    PLANE2 -.->|"Evidence"| QG
    PLANE3 -.->|"Evidence"| QG
    PLANE4 -.->|"Evidence"| QG
    QG -.->|"Independent Verdicts"| ORCH
```

---

### 4.2 جدول التعيين الكامل: ربط المهارات الحالية (`v0.6.1`) بالأدوار المستهدفة (`v2.0.0`)

يضمن هذا الجدول عدم ضياع أي أصل معرفي أو عقد من المنظومة الحالية، مع معالجة الفجوات المكتشفة:

| # | الدور المستهدف (`roles/<slug>`) | الطبقة | نمط Team Topologies | مستوى SFIA المقترح | الأصل في المنظومة الحالية (`skills/<slug>`) | الحالة / التغيير |
|---|---|---|---|---|---|---|
| 1 | `delivery-orchestrator` | Control Plane | Management / Control | Level 5–6 (Ensure / Initiate) | `software-construction-orchestrator` + `orchestrator-runtime/` | ترقية ليشمل إدارة WIP وتوجيه مسارات Greenfield/Brownfield/Evolution |
| 2 | `product-manager` | Product & Discovery | Stream-aligned | Level 5 (Ensure & advise) | **دور جديد (New)** | يسد فجوة ترجمة رؤية صاحب الشركة إلى دفعات صغيرة (`PRD`, `Batching`) |
| 3 | `requirements-analyst` | Product & Discovery | Stream-aligned | Level 4 (Enable) | `system-requirements-engineer` (`v0.2.0`) | تقسيمه إلى مهارات فرعية (Discovery, NFRs, RTM, Baseline Governance) |
| 4 | `ux-ui-designer` | Product & Discovery | Stream-aligned | Level 4 (Enable) | `ux-ui-design-engineer` | تجميع مهارات Journeys, IA, Design Tokens, Accessibility |
| 5 | `domain-architect` | Architecture & Design | Enabling / Design | Level 5 (Ensure & advise) | `domain-modeling-engineer` (pilot) | ترقية وتوحيد مع `SKL-STD-001 v1.2.0` |
| 6 | `solution-architect` | Architecture & Design | Enabling / Leadership | Level 5–6 (Ensure / Initiate) | `solution-architecture-engineer` (pilot) | توسيعه ليشمل قيادة Tech Lead واكتشاف Brownfield وحوكمة الدين التقني |
| 7 | `data-architect` | Architecture & Design | Design / Complicated-Subsystem | Level 4–5 (Enable / Ensure) | `data-architecture-engineer` | تجزئته إلى Modeling, Transaction/Consistency, Retention, Migration Strategy |
| 8 | `api-contract-architect` | Architecture & Design | Design / Platform Interface | Level 4 (Enable) | `api-integration-contract-engineer` | تجزئته إلى REST/OpenAPI, Async/Events, Versioning & Compatibility |
| 9 | `backend-engineer` | Construction | Stream-aligned | Level 3–4 (Apply / Enable) | `backend-construction-engineer` | تجزئته إلى Services/Handlers, Persistence/Migrations, Workers, Unit/Int Tests |
| 10 | `frontend-engineer` | Construction | Stream-aligned | Level 3–4 (Apply / Enable) | `frontend-construction-engineer` | تجزئته إلى App Shell/Routing, State/API Client, UI Components, UI/A11y Tests |
| 11 | `system-integrator` | Construction | Stream-aligned | Level 4 (Enable) | `system-integration-engineer` | التركيز على Protocol Bridges, Event Wiring, E2E Composition |
| 12 | `migration-evolution-engineer` | Construction | Complicated-Subsystem / Transform | Level 4–5 (Enable / Ensure) | `transformation-migration-engineer` (skeleton) | تفعيل كامل لدور التحول، الترحيل، Cutover/Rollback، وصيانة الأنظمة القائمة |
| 13 | `quality-engineer` | Platform & Enabling | Enabling (Shift-Left) | Level 4 (Enable) | `quality-engineering` | تجزئته إلى Test Strategy, Automation Suites, Test Data/Fixtures, CI Gates |
| 14 | `security-engineer` | Platform & Enabling | Enabling (Cross-cutting) | Level 4–5 (Enable / Ensure) | `security-engineering` | مواءمة مع NIST SSDF/SDL: Threat Modeling, Controls, SCA/SBOM |
| 15 | `platform-engineer` | Platform & Enabling | Platform (X-as-a-Service) | Level 4–5 (Enable / Ensure) | `platform-delivery-engineering` | التركيز على Golden Paths, CI/CD, Containers/IaC, SLSA Provenance |
| 16 | `sre-observability-engineer` | Platform & Enabling | Enabling / Platform Ops | Level 4–5 (Enable / Ensure) | `observability-operations-engineering` | مواءمة مع Google SRE: OTel, SLIs/SLOs, Error Budgets, Runbooks, Recovery |

> **ملاحظة التوسع (`Extensibility Slot`):** يمكن مستقبلاً إضافة أدوار `Complicated-Subsystem` متخصصة (مثل `ai-ml-engineer` أو `data-pipeline-engineer`) داخل الطبقة 3 بنفس القالب المعياري دون تعديل نواة المنظومة.

---

## 5. الهيكل الداخلي القياسي لمجلد كل دور (`Role Package Blueprint`)

بدلاً من المجلد المسطح الحالي، يمتلك كل دور مجلدًا مستقلاً تحت `roles/<role-slug>/` يجمع **هويته، خصائصه، مهاراته المتعددة، أساليبه، عقوده، وسياساته**:

```text
roles/<role-slug>/
├── ROLE.yaml                        # التعريف الآلي للدور (Identity, Properties, SFIA, Topology, Permissions)
├── README.md                        # الدليل البشري السريع لميثاق الدور وحدوده
├── VERSION                          # إصدار حزمة الدور (SemVer مستقل عن إصدار العقود)
├── CHANGELOG.md                     # سجل تغييرات الدور
│
├── skills/                          # المهارات المتعددة التي يمتلكها هذا الدور (Granular Skills)
│   ├── _index.yaml                  # فهرس مهارات الدور ومعرفاتها وتبعياتها
│   ├── <sub-skill-1>/
│   │   ├── SKILL.md                 # مواصفة المهارة الفرعية وفق SKL-STD-001 v1.2.0
│   │   ├── references/              # مراجع تقنية مخصصة لهذه المهارة فقط
│   │   └── templates/               # قوالب المخرجات لهذه المهارة
│   └── <sub-skill-2>/
│       └── SKILL.md
│
├── methods/                         # الأساليب وإجراءات التشغيل المعيارية (SOPs)
│   ├── sop-greenfield.md            # أسلوب العمل عند بناء نظام جديد
│   ├── sop-brownfield.md            # أسلوب العمل عند تعديل نظام قائم (Discovery + Baseline)
│   ├── sop-feature-evolution.md     # أسلوب العمل عند إضافة ميزات وتطوير النظام
│   └── sop-blocker-escalation.md    # أسلوب التعامل مع العوائق وتصعيد القرارات
│
├── contracts/                       # العقود والتكامل مع باقي المنظومة
│   ├── consumes.yaml                # العقود والإصدارات التي يستهلكها الدور وشروط قبولها
│   ├── produces.yaml                # المخرجات التي يملكها الدور حصريًا ومخططاتها (JSON Schema)
│   ├── handoffs.md                  # بروتوكول التسليم والاستلام (Accept / Reject / Block)
│   └── schemas/                     # (اختياري) مخططات محلية خاصة بالدور
│
├── policies/                        # الخصائص الحوكمية والأمنية للدور
│   ├── ownership-boundaries.md      # ما يملكه الدور وما لا يملكه (Single-Owner Rule)
│   ├── permissions-and-tools.md     # مصفوفة الصلاحيات (Read / Write / Execute / Approval-Gated)
│   ├── rules-catalog.md             # القواعد الإلزامية للدور (Rule IDs)
│   └── threat-appendix.md           # التهديدات الخاصة بالدور وضوابط التخفيف
│
├── profiles/                        # ملفات السياق المدعومة (Context Profiles)
│   └── supported-profiles.yaml      # ربط الدور بـ product/tech/env/assurance profiles
│
└── tests/                           # الاختبارات والتقييمات الخاصة بالدور
    ├── acceptance-tests.md          # سيناريوهات القبول الإيجابية والسلبية
    ├── handoff-contract-tests.md    # اختبارات التحقق من عقود التسليم
    └── evaluation-rubric.md         # معايير تقييم أداء الدور (G4 Readiness)
```

### 5.1 نموذج الخصائص القياسية للدور (`ROLE.yaml` Schema)

يجب أن يصرّح كل دور في ملف `ROLE.yaml` عن خصائصه (`Properties`) بشكل قابل للتحقق الآلي من قِبل `orchestrator-runtime/`:

```yaml
role_id: "software-construction.role.<role-slug>"
version: "1.0.0"
status: "Draft"
plane: "Product | Architecture | Construction | Platform-Enabling | Control"
team_topology: "Stream-aligned | Platform | Enabling | Complicated-subsystem | Control"

properties:
  sfia_level: 4                      # 1..7 (Follow -> Set Strategy)
  primary_archetype: "Construction / Implementation"
  secondary_archetypes: []
  autonomy_mode: "bounded-autonomous" # supervised | bounded-autonomous | advisory-only
  cognitive_load_limit: "single-domain-slice"
  concurrency_policy: "worktree-isolated" # كيف يعمل بالتوازي مع أدوار أخرى

authority_and_permissions:
  default_workspace_access: "read-only"
  write_scope: ["src/backend/**", "tests/backend/**"]
  forbidden_actions:
    - "production-deployment"
    - "destructive-db-migration"
    - "silent-contract-modification"
  human_approval_required_for:
    - "breaking-schema-change"
    - "external-network-transfer"

interaction_modes:
  - target_role: "api-contract-architect"
    mode: "X-as-a-Service"           # Collaboration | X-as-a-Service | Facilitation
    contract: "APIContractArtifact@1.0.0"
  - target_role: "security-engineer"
    mode: "Facilitation"
    contract: "DesignArtifact@1.0.0"

audit_routing:
  evidence_for_gates: ["QG-3"]
  can_issue_verdict: false           # قاعدة ثابتة: الأدوار البانية لا تصدر أحكام QG
```

---

## 6. تفصيل الأدوار: الخصائص، المهارات، الأساليب، والعقود

### 6.1 طبقة القيادة والتنسيق (`Control Plane`)

#### الدور 1: `delivery-orchestrator` (منسق التسليم الهندسي / مدير الهندسة)

- **المصدر المرجعي:** `ISO 12207 Technical Management` + `DORA Leadership` + `MetaGPT Project Manager`.
- **الخصائص:** لا يملك أي أصل تقني تخصصي؛ يملك فقط بيانات التنسيق (`Coordination Metadata`)، ويفرض حدود العمل المتزامن (`WIP Limits`) ومنع تضارب الكتابة (`Write-Set Locking`).
- **المهارات الفرعية (`skills/`):**
  1. `intake-and-scope-framing`: استخلاص الهدف، التحقق من تفويض صاحب الشركة، وحل التعارضات السياقية (`ProfileResolutionRecord`).
  2. `dag-planning-and-workpackages`: تفكيك العمل إلى `WorkPackages` محددة النطاق والمدخلات والمخرجات وبناء الرسم البياني (`DAG`).
  3. `handoff-and-dependency-control`: إدارة تسليمات `Handoff` (قبول/رفض/حظر)، تتبع حالتي التنفيذ والتحقق بشكل منفصل (`implementation_status` vs `verification_status`).
  4. `audit-routing-and-reporting`: توجيه الأدلة إلى `QG-1..QG-7` وإصدار تقرير الإغلاق التنفيذي لصاحب الشركة.
- **الأساليب (`methods/`):** الترتيب الطوبولوجي (`Topological Scheduling`)، التنفيذ المتوازي الآمن (`Parallel-Safe Execution`)، حجز الموارد المشتركة، والتصعيد البشري عند الحاجة لقرار استراتيجي أو أمني.

---

### 6.2 طبقة المنتج والاكتشاف (`Product & Discovery Plane`)

#### الدور 2: `product-manager` (مدير المنتج — دور جديد)

- **المصدر المرجعي:** `DORA Small Batches` + `Leadership Triad` + `MetaGPT Product Manager`.
- **الخصائص:** المترجم الأول لرؤية **صاحب الشركة** إلى قيمة منتجية؛ يملك **ماذا ولماذا** (`What & Why`) وأولويات التسليم، ولا يتدخل في التصميم التقني أو كتابة الشيفرة.
- **المهارات الفرعية (`skills/`):**
  1. `product-vision-and-prd`: صياغة وثيقة المنتج (`PRD`)، فرضيات القيمة، ومعايير النجاح التجارية.
  2. `feature-slicing-and-batching`: تقسيم الميزات الكبرى إلى دفعات تسليم صغيرة (`MVP / Increments`) لتقليل `Lead Time`.
  3. `feedback-and-backlog-evolution`: تحليل ملاحظات الاستخدام وطلبات التطوير وتحويلها إلى أولويات واضحة.
- **العقود:** يستهلك `ProjectContext` وأهداف صاحب الشركة؛ ينتج `ProductBrief / PRD` ويُسلّمه إلى `requirements-analyst` و`ux-ui-designer`.

#### الدور 3: `requirements-analyst` (محلل المتطلبات الهندسية)

- **الأصل الحالي:** `system-requirements-engineer` (`v0.2.0`).
- **المهارات الفرعية (`skills/`):**
  1. `elicitation-and-stakeholder-mapping`: استنباط المتطلبات ورسم خريطة أصحاب المصلحة والسلطات.
  2. `requirement-specification-and-nfrs`: صياغة `Requirement@2.0.0` (ذرية، قابلة للاختبار، مع أهداف قياسية للمتطلبات غير الوظيفية `NFRs`).
  3. `baseline-and-traceability-governance`: إدارة `RequirementsBaseline@1.0.0` ومصفوفة التتبع الثنائية (`RTM`) وتحليل أثر التغيير (`Change Impact`).
- **العقود:** يستهلك `PRD` و`ProjectContext`؛ ينتج `Requirement@2.0.0`, `RequirementsBaseline@1.0.0`, `RTM`.

#### الدور 4: `ux-ui-designer` (مصمم تجربة وواجهة المستخدم)

- **الأصل الحالي:** `ux-ui-design-engineer`.
- **المهارات الفرعية (`skills/`):**
  1. `user-journeys-and-ia`: خرائط الرحلات، تدفق المهام، ومعمارية المعلومات (`IA`).
  2. `interaction-and-state-matrices`: مصفوفات التفاعل والحالات (`Empty / Loading / Error / Success / Edge`).
  3. `design-system-and-accessibility`: نظام التصميم، رموز التصميم (`Design Tokens`)، وتصميم قابلية الوصول (`WCAG Accessibility-by-Design`).
- **العقود:** يستهلك `Requirement@2.0.0` و`DomainModel`؛ ينتج `DesignArtifact` (مواصفات UX/UI)؛ يراجع دقة التنفيذ مع `frontend-engineer` دون كتابة كود إنتاجي.

---

### 6.3 طبقة المعمارية والتصميم (`Architecture & Design Plane`)

#### الدور 5: `domain-architect` (معماري النطاق)

- **الأصل الحالي:** `domain-modeling-engineer`.
- **المهارات الفرعية (`skills/`):**
  1. `ubiquitous-language-and-glossary`: بناء المعجم الموحد ومنع تضارب المصطلحات بين المنتج والبرمجة.
  2. `bounded-contexts-and-context-map`: تحديد السياقات المحدودة وعلاقاتها (`Shared Kernel`, `ACL`, `Customer-Supplier`).
  3. `domain-invariants-and-rules`: توثيق الكيانات، التجمعات (`Aggregates`)، وقواعد العمل الثابتة.

#### الدور 6: `solution-architect` (معماري الحلول والقائد التقني — `Staff / Tech Lead`)

- **الأصل الحالي:** `solution-architecture-engineer` + توسعة `Staff/Tech Lead` و`Brownfield Discovery`.
- **المهارات الفرعية (`skills/`):**
  1. `system-views-and-adrs`: إنتاج منظورات `C4 / arc42` وسجلات القرارات المعمارية (`ArchitectureDecision`).
  2. `quality-attributes-and-coupling`: صياغة سيناريوهات الجودة (`QAS`) وضمان فك الاقتران المعماري (`Loose Coupling` لدعم DORA).
  3. `brownfield-discovery-and-debt`: مسح الأنظمة القائمة، رسم المعمارية الفعلية (`As-Is Architecture`)، ووضع خطط معالجة الدين التقني.

#### الدور 7: `data-architect` (معماري البيانات)

- **الأصل الحالي:** `data-architecture-engineer`.
- **المهارات الفرعية (`skills/`):**
  1. `conceptual-logical-physical-modeling`: نمذجة البيانات على المستويات الثلاثة وتحديد `System of Record`.
  2. `transactions-consistency-indexing`: تصميم حدود المعاملات، التزامن، واستراتيجية الفهرسة.
  3. `data-lifecycle-and-migration-design`: سياسات الاحتفاظ (`Retention`) واستراتيجية الترحيل الآمن (دون تنفيذ الترحيل بنفسه).
- **العقود:** ينتج `DataArchitectureArtifact@1.0.0`.

#### الدور 8: `api-contract-architect` (معماري عقود الواجهات والتكامل)

- **الأصل الحالي:** `api-integration-contract-engineer`.
- **المهارات الفرعية (`skills/`):**
  1. `sync-api-contracts`: مواصفات HTTP/REST/gRPC (`OpenAPI`).
  2. `async-event-contracts`: مواصفات الرسائل والأحداث (`AsyncAPI`) و`Webhooks`.
  3. `error-models-and-compatibility`: نماذج الأخطاء الموحدة، سياسات الإصدار (`SemVer`)، والتوافق الخلفي (`Backward Compatibility`).
- **العقود:** ينتج `APIContractArtifact@1.0.0`.

---

### 6.4 طبقة البناء والتكامل (`Construction Plane`)

#### الدور 9: `backend-engineer` (مهندس الخلفية)

- **الأصل الحالي:** `backend-construction-engineer`.
- **المهارات الفرعية (`skills/`):**
  1. `service-and-handler-implementation`: تنفيذ منطق التطبيق ونقاط النهاية المطابقة لـ `APIContractArtifact`.
  2. `persistence-and-migration-coding`: كتابة مستودعات البيانات (`Repositories`) وأكواد الترحيل المعتمدة من `data-architect`.
  3. `workers-and-async-processing`: بناء المهام الخلفية، الطوابير، وضمان التكرار الآمن (`Idempotency`).
  4. `backend-unit-and-integration-tests`: اختبارات الوحدة والتكامل للمكونات الخلفية.
- **العقود:** يستهلك `APIContractArtifact`, `DataArchitectureArtifact`, `DomainModel`, `ArchitectureDecision`؛ ينتج `ImplementationArtifact` + `ChangeSet v1.1.0`.

#### الدور 10: `frontend-engineer` (مهندس الواجهات الأمامية)

- **الأصل الحالي:** `frontend-construction-engineer`.
- **المهارات الفرعية (`skills/`):**
  1. `app-shell-and-routing`: هيكل التطبيق، التوجيه، وحماية المسارات.
  2. `ui-components-and-design-tokens`: بناء المكونات وفق `ux-ui-designer` ودعم الاستجابة والوصولية.
  3. `state-and-api-client-integration`: إدارة الحالة، معالجة حالات التحميل والأخطاء، والربط مع `APIContractArtifact`.
  4. `frontend-ui-tests`: اختبارات المكونات والواجهات.

#### الدور 11: `system-integrator` (مهندس تكامل الأنظمة)

- **الأصل الحالي:** `system-integration-engineer`.
- **المهارات الفرعية (`skills/`):**
  1. `adapters-and-protocol-bridges`: بناء المحولات (`Adapters`) والربط مع الأنظمة الخارجية.
  2. `e2e-flow-composition`: ربط تدفقات العمل العابرة للخدمات (`End-to-End Orchestration`).
  3. `integration-verification`: اختبارات التكامل الشاملة بين المكونات.

#### الدور 12: `migration-evolution-engineer` (مهندس التحول والترحيل والتطور)

- **الأصل الحالي:** `transformation-migration-engineer` (كان مسودة هيكلية `0.1.0`).
- **المهارات الفرعية (`skills/`):**
  1. `legacy-to-target-mapping`: رسم خرائط التحويل بين النظام القديم والجديد ونوافذ التوافق (`Compatibility Windows`).
  2. `cutover-and-rollback-runbooks`: إعداد خطط التحول التدريجي (`Strangler Fig / Blue-Green`) وخطط التراجع الحتمي (`Rollback`).
  3. `data-backfill-and-reconciliation`: سكربتات ترحيل البيانات والمطابقة (`Reconciliation`) والتحقق من التكافؤ.

---

### 6.5 طبقة المنصة والجودة والأمن والاعتمادية (`Platform & Enabling Plane`)

#### الدور 13: `quality-engineer` (مهندس الجودة — `Shift-Left QE`)

- **الأصل الحالي:** `quality-engineering`.
- **المهارات الفرعية (`skills/`):**
  1. `test-strategy-and-planning`: تصميم استراتيجية الاختبار ومصفوفة التغطية مبكرًا منذ مرحلة المتطلبات.
  2. `automated-test-suites-and-fixtures`: بناء أطر الاختبار، البيانات التجريبية (`Fixtures`)، واختبارات القبول الآلية.
  3. `ci-quality-gates-integration`: دمج الاختبارات في مسارات CI وجمع أدلة التحقق (`ValidationResult`).
- **الحد الفاصل:** يبني الاختبارات ويجمع الأدلة؛ **لا يصدر حكم QG-3**.

#### الدور 14: `security-engineer` (مهندس الأمن السيبراني)

- **الأصل الحالي:** `security-engineering`.
- **المصدر المرجعي:** `NIST SSDF`, `Microsoft SDL`, `NIST NICE`.
- **المهارات الفرعية (`skills/`):**
  1. `threat-modeling-and-security-design`: نمذجة التهديدات (`STRIDE`)، حدود الثقة، وتقليص سطح الهجوم.
  2. `security-controls-and-secure-coding`: تحديد الضوابط الأمنية ومراجعة التنفيذ الحساس (المصادقة، التشفير، الصلاحيات).
  3. `supply-chain-and-vulnerability-ops`: فحص الاعتماديات (`SCA`)، توليد `SBOM`، وتنسيق معالجة الثغرات.
- **الحد الفاصل:** دور عرضي (`Cross-cutting`) يفرض القيود على جميع الطبقات؛ **لا يصدر حكم QG-6**.

#### الدور 15: `platform-engineer` (مهندس المنصة والتسليم)

- **الأصل الحالي:** `platform-delivery-engineering`.
- **المصدر المرجعي:** `Team Topologies Platform` + `DORA` + `SLSA`.
- **المهارات الفرعية (`skills/`):**
  1. `ci-cd-and-golden-paths`: بناء قوالب البناء والنشر الموحدة لتقليل العبء المعرفي على المطورين.
  2. `containers-and-iac`: تغليف التطبيقات (`OCI Containers`) والبنية التحتية كشيفرة (`IaC`).
  3. `artifact-provenance-and-release`: توثيق مصدر الحزم (`SLSA Provenance`) وإدارة الترقية بين البيئات (النشر الإنتاجي يتطلب موافقة صاحب الشركة).

#### الدور 16: `sre-observability-engineer` (مهندس الاعتمادية والمراقبة — `SRE`)

- **الأصل الحالي:** `observability-operations-engineering`.
- **المصدر المرجعي:** `Google SRE` + `OpenTelemetry`.
- **المهارات الفرعية (`skills/`):**
  1. `telemetry-and-otel-instrumentation`: توحيد السجلات، المقاييس، والتتبع الموزع (`Logs, Metrics, Traces`).
  2. `slis-slos-and-error-budgets`: تعريف مؤشرات الخدمة (`SLIs/SLOs`) وميزانيات الأخطاء لضبط التوازن بين السرعة والاستقرار.
  3. `alerting-runbooks-and-recovery`: قواعد التنبيه الذكية، أدلة التشغيل (`Runbooks`)، وتجارب الاستعادة (`Recovery Drills`).

---

## 7. كيف تعمل المنظومة كشركة برمجيات متكاملة؟ (السيناريوهات التشغيلية الثلاثة)

توضح المخططات والمسارات التالية كيف ينظم `delivery-orchestrator` الأدوار في السيناريوهات الثلاثة التي يحتاجها صاحب الشركة:

### 7.1 السيناريو الأول: بناء نظام جديد من الصفر (`Greenfield System Construction`)

1. **التفويض والهدف:** يحدد **صاحب الشركة** الرؤية والقيود والميزانية.
2. **المنتج والمتطلبات:** يحوّل `product-manager` الرؤية إلى `PRD` مقسم إلى دفعات صغيرة، ثم يصيغ `requirements-analyst` المتطلبات (`Requirement@2.0.0`) بالتوازي الأولي مع `ux-ui-designer` (الرحلات الأولية).
3. **المعمارية والعقود:** يحدد `domain-architect` السياقات والمصطلحات، ويضع `solution-architect` القرارات (`ADRs`)، ثم يعمل `data-architect` و`api-contract-architect` بالتوازي لإصدار عقود البيانات والواجهات، تحت مراجعة `security-engineer` (نمذجة التهديدات) و`quality-engineer` (استراتيجية الاختبار).
4. **البناء المتوازي الآمن:** فور تثبيت العقود (`Version-Pinned Contracts`)، يعمل `backend-engineer` و`frontend-engineer` بالتوازي (`Parallel-Safe`) في مساحات عمل معزولة (`Worktrees`)، بينما يجهز `platform-engineer` و`sre-observability-engineer` مسارات CI/CD والمراقبة.
5. **التكامل والتحقق والتدقيق:** يربط `system-integrator` التدفقات الشاملة، وينفذ `quality-engineer` الاختبارات، ثم يرفع `delivery-orchestrator` حزم الأدلة (`Evidence`) إلى بوابات الجودة المستقلة (`QG-1..QG-6`)، ولا يُطلق الإنتاج إلا بموافقة **صاحب الشركة**.

### 7.2 السيناريو الثاني: التعديل على نظام قائم (`Brownfield Modification`)

1. **التجميد والاكتشاف (`Baseline First`):** يفرض `delivery-orchestrator` ملف `product-workload-brownfield`؛ يمنع أي كتابة قبل أخذ `Workspace Baseline`.
2. **التحليل العكسي:** يفحص `solution-architect` و`security-engineer` النظام القائم لتوثيق المعمارية الفعلية (`As-Is`)، الديون التقنية، ونقاط الهشاشة.
3. **تحديد أثر التغيير:** يحدد `requirements-analyst` و`api-contract-architect` و`data-architect` أثر التعديل على العقود والبيانات القائمة.
4. **التنفيذ المحكوم بالترحيل:** إذا تضمن التعديل تغييرًا في بنية البيانات أو الواجهات، يتدخل `migration-evolution-engineer` لوضع نافذة توافق وخطة تراجع (`Rollback Plan`) قبل أن يكتب `backend-engineer` / `frontend-engineer` التعديلات.
5. **اختبار التراجع (`Regression Testing`):** يتحقق `quality-engineer` من عدم كسر الوظائف القائمة قبل الترقية.

### 7.3 السيناريو الثالث: إضافة ميزات وتطوير النظام (`Feature Evolution`)

1. **تجزئة الميزة:** يحدد `product-manager` الميزة الجديدة كدفعة صغيرة (`Small Batch`) متوافقة مع خارطة الطريق.
2. **تحديث الأساس (`Delta Update`):** يحدّث `requirements-analyst` مصفوفة التتبع (`RTM`)، ويحدّث `ux-ui-designer` الشاشات المتأثرة، بينما يتحقق `api-contract-architect` من الحفاظ على التوافق الخلفي (`Backward Compatibility`).
3. **البناء السريع عبر المنصة:** يستخدم `backend-engineer` و`frontend-engineer` المسارات الذهبية (`Golden Paths`) التي وفرها `platform-engineer` لبناء الميزة ونشرها تدريجيًا (`Feature Flags / Canary`) مع مراقبة `sre-observability-engineer` لميزانية الأخطاء (`Error Budget`).

```mermaid
sequenceDiagram
    actor Owner as صاحب الشركة (Owner)
    participant Orch as Delivery Orchestrator
    participant Prod as Product & Req & UX
    participant Arch as Domain, Sol, Data & API Arch
    participant Build as BE, FE, Int & Migration
    participant Enable as QE, Sec, Platform & SRE
    participant QG as Independent QG (1..7)

    Owner->>Orch: طلب بناء / تعديل / تطوير ميزة
    Orch->>Orch: فحص الصلاحيات + Profile Resolution + Baseline
    Orch->>Prod: WorkPackage: PRD, Requirements@2.0.0, UX Spec
    Enable-->>Prod: Security & Testability Constraints
    Prod-->>Orch: Handoff (Accepted Specs)
    Orch->>Arch: WorkPackage: Domain, ADRs, Data & API Contracts
    Enable-->>Arch: Threat Model (STRIDE) & SLO Targets
    Arch-->>Orch: Handoff (Version-Pinned Contracts)
    par بناء متوازي آمن (Isolated Write-Sets)
        Orch->>Build: Backend + Frontend + Integration/Migration
    and تمكين المنصة والجودة
        Orch->>Enable: Test Suites + CI/CD + OTel/Runbooks
    end
    Build-->>Orch: ChangeSet v1.1.0 + ImplementationArtifact
    Enable-->>Orch: ValidationResult + Evidence Refs
    Orch->>QG: توجيه الأدلة للتدقيق المستقل
    QG-->>Orch: Verdicts (Pass / Fail / Waiver Needed)
    Orch->>Owner: تقرير الإغلاق + طلب اعتماد النشر الإنتاجي
```

---

## 8. بروتوكول التكامل والعقود وآليات منع التضارب (Integration & Conflict Prevention)

لضمان عمل الأدوار الستة عشر بانضباط تام دون تضارب صلاحيات أو ازدواجية مخرجات:

1. **قاعدة المالك الوحيد (`Single-Owner Rule`):** كل نوع من المخرجات (`Artifact`) له دور واحد فقط يملك حق إنشائه وتعديله. يمكن للأدوار الأخرى قراءته أو طلب تعديله عبر `Change Request` موثق، ولا يجوز تعديله صمتًا.
2. **التسليم الصريح (`Explicit Handoff Protocol`):** لا يبدأ أي دور عمله بناءً على مخرج مسودة (`Draft`) ما لم يكن مصرحًا له بذلك. يجب على الدور المستلم إصدار استجابة صريحة لعقد `Handoff`:
   - `ACCEPTED`: المدخلات مكتملة ومتوافقة مع العقد.
   - `REJECTED`: نقص في المخطط أو عدم توافق الإصدار (يرد مع السبب).
   - `BLOCKED`: تعارض جوهري في المتطلبات أو الصلاحيات (يُصعّد إلى `delivery-orchestrator`).
3. **حلقات المراجعة المغلقة (`Bounded Review Loops`):** عند فشل اختبار من `quality-engineer` أو اكتشاف ثغرة من `security-engineer`، يُعاد التسليم إلى الدور الباني (`backend-engineer` / `frontend-engineer`) مع سجل الخطأ المحدد وبحد أقصى من المحاولات (`Retry Budget`) قبل التصعيد.
4. **منع تضارب الكتابة (`Write-Set Isolation`):** يمنع `orchestrator-runtime/` جدولة دورين يكتبان في نفس المسار أو نفس المورد في وقت واحد.
5. **فصل البناء عن الحكم (`Builder != Auditor`):** تظل بوابات الجودة السبع (`software-levels`) خارج صلاحيات أي دور بناء أو تنسيق.

---

## 9. خارطة طريق الانتقال الموصى بها (`v0.6.1` -> `v2.0.0`)

لتحويل المستودع الحالي `/home/osm/my-skills/software-construction-ecosystem` إلى هيكلة الأدوار بأقل مخاطرة ودون كسر ما تم بناؤه:

| المرحلة | النطاق | الإجراءات التنفيذية | معيار التحقق |
|---|---|---|---|
| **المرحلة 1: تأسيس العقود والقوالب** | `standards/` + `contracts/` | اعتماد مخطط `ROLE.yaml` (`role-manifest.schema.json`)، وتحديث `SKL-STD-001` أو إصدار ملحق `Role Package Standard`، وإضافة عقد `ProductBrief`. | نجاح التحقق الآلي للمخططات الجديدة (`validate_ecosystem.py`). |
| **المرحلة 2: بناء الأدوار الجديدة والمحدّثة** | `roles/` | إنشاء مجلد `roles/`، نقل وتجزئة المهارات الـ 15 الحالية إلى مهارات فرعية داخل أدوارها، تفعيل `product-manager` و`migration-evolution-engineer`، وإضافة `methods/` لـ Greenfield/Brownfield/Evolution. | وجود 16 مجلد دور مكتمل البنية مع `0` روابط مكسورة. |
| **المرحلة 3: ربط محرك التشغيل (`Runtime`)** | `orchestrator-runtime/` | تحديث `SkillRegistryEntry` ليدعم `RoleRegistryEntry` وقراءة `write_scope` و`interaction_modes` من `ROLE.yaml` آليًا. | نجاح `go test -race ./...` مع سجل الأدوار الجديد. |
| **المرحلة 4: الاختبار الرأسي (`Vertical Slices`)** | `validation/` + `tests/` | تشغيل 3 اختبارات محاكاة شاملة: (1) بناء نظام مصغر `Greenfield`، (2) تعديل `Brownfield`، (3) إضافة ميزة، مع ربط الأدلة ببوابات `QG-1..QG-7`. | اجتياز اختبارات العقود والتسليمات في المسارات الثلاثة. |
| **المرحلة 5: الإيقاف التدريجي للهيكل المسطح** | `skills/` | الإبقاء على `skills/` كطبقة توافق مرحلية (`Deprecation Aliases`) حتى استقرار `roles/` ثم أرشفتها. | عدم تأثر أي مستهلك حالي قبل الترحيل الكامل. |

---

## 10. المراجع والمصادر الرسمية المعتمدة

1. **ISO/IEC/IEEE 12207:2017** — *Systems and software engineering — Software life cycle processes*.
2. **IEEE Computer Society** — *Guide to the Software Engineering Body of Knowledge (SWEBOK v4)*.
3. **SFIA Foundation** — *Skills Framework for the Information Age (SFIA): Levels of Responsibility & Professional Skills*.
4. **Matthew Skelton & Manuel Pais** — *Team Topologies: Organizing Business and Technology Teams for Fast Flow*.
5. **NIST** — *Secure Software Development Framework (SSDF), NIST SP 800-218* & *NICE Workforce Framework for Cybersecurity, NIST SP 800-181*.
6. **Microsoft** — *Microsoft Security Development Lifecycle (SDL)*.
7. **Google** — *Site Reliability Engineering (SRE)* & *DORA (DevOps Research and Assessment) / Accelerate (Forsgren, Humble, Kim)*.
8. **Will Larson** — *Staff Engineer: Leadership Beyond the Management Track* & *An Elegant Puzzle*.
9. **Hong et al. (MetaGPT) & Qian et al. (ChatDev)** — *SOP-Driven Multi-Agent Software Engineering Frameworks*.
10. **الوثائق الداخلية للمنظومة:** `SCE-ARCH-001`, `SCE-OWN-001`, `SCE-CON-001`, `SCE-ADR-LOG-001`, `SKL-STD-001 v1.2.0`, `IMPLEMENTATION_STATUS.md`.
