# نموذج قرار وتقييم التقنية

## الغرض

يوثق هذا النموذج تقييم التقنية على مستوى المكون ويربطه بتوافق حزمة التقنيات على مستوى النظام.

## حقول Technology Decision Record

| الحقل | المطلوب | القاعدة |
|---|---:|---|
| `technology_decision_id` | نعم | معرف ثابت |
| `component_ref` | نعم | مرجع المكون |
| `technology_name` | نعم | الاسم الرسمي |
| `observed_version` | نعم عند التوفر | الإصدار المرصود؛ لا يُفترض |
| `recommended_version` | نعم عند الاعتماد | معرف فقط بدليل دعم |
| `lifecycle_status` | نعم | `SUPPORTED`, `MAINTENANCE`, `EOL`, أو `UNKNOWN` |
| `license` | نعم | الترخيص أو `UNKNOWN` |
| `cost` | نعم | تكلفة مقياس أو ملكية أو `UNKNOWN` |
| `security_posture` | نعم | دليل وحالة ومخاطر |
| `runtime_requirements` | نعم | runtime وإصدارات وموارد |
| `support_constraints` | نعم | ضمان أو دورة دعم أو مالك |
| `requirements_refs` | نعم | متطلبات وقيود مرتبطة |
| `observed_vs_recommended` | نعم | فصل الرصود عن التوصية |
| `evidence_refs` | نعم | مصدر ووقت الدليل |
| `confidence` | نعم | مستوى الثقة |
| `risk_refs` | نعم | المخاطر ومسارات التخفيف |
| `status` | نعم | `DRAFT`, `PROPOSED`, `APPROVED`, أو `REJECTED` |

## Per-component technology scorecard

لكل اختيار تقنية تُسجل الدرجات أو الحالة في المجالات التالية:

- Requirements fit
- Lifecycle/support
- License
- Cost
- Security
- Runtime and operations
- Integration compatibility
- Skill/owner availability

يجب عدم جمع الدرجة دون توثيق الأدلة والقيود. الدرجة لا ترفع الحقيقة المجهولة إلى `PASS`.

## System Stack Compatibility Assessment

تفحص الحزمة باختيار كل التقنيات المرتبطة بالمكونات في جوانب:

- توافق الإصدارات وruntime.
- توافق البروتوكولات والواجهات والهوية والبيانات.
- دورة الدعم والترخيص والأمان.
- التشغيل والرصد والتوسع والتعافي.
- أثر اختيار واحد على المكونات التابعة.

نتيجة الحزمة يجب أن تكون `PASS`, `FAIL`, أو `UNKNOWN` وتبقى `UNKNOWN/FAIL` مانعاً للاعتماد.

## قواعد الإيقاف

- غياب دليل الدعم أو Lifecycle.
- ترخيص غير محدد أو غير مقبول للقيود المؤكدة.
- تعارض runtime أو إصدار مثبت.
- غياب توافق التكامل الأساسي.
- تقنية مرصودة ومحتملة التوصية دون فصل واضح.

## الربط بالمتطلبات

- REQ-004 وREQ-005 وREQ-006
- AC-031 إلى AC-033
