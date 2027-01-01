# سياسة حلّ وتركيب السياقات (`Profile Resolution Policy`)

- **Skill:** `execution-plan-engineering@5.0.0`
- **Standard:** `SKL-STD-001 v1.2.0` (Sections 8.4 & 34, Appendix J)
- **Contract:** `contracts/profile-resolution.schema.json` (`schema_version: "1.0.0"`)

## 1. الأبعاد المدعومة (`Supported Dimensions`)

| البعد (`dimension`) | أمثلة `profile_id` | الوصف |
|---|---|---|
| `workload_type` | `web_application`, `api_service`, `cli_tool`, `data_pipeline`, `library_sdk` | نوع المنتج/العمل الذي تُهندس له الخطة |
| `execution_mode` | `single_agent`, `multi_agent_wave`, `human_in_the_loop` | نمط التنفيذ المخطط له |
| `assurance_level` | `standard`, `high_assurance`, `regulated` | مستوى الضمان والمراجعة المستقلة |
| `host_capability` | `host_verified`, `host_unverified`, `local_simulation` | حالة قدرات المضيف المعلنة (`host-capability-profile`) |

## 2. قواعد التركيب وحلّ التعارض (`Composition & Precedence`)

1. **`MUST` عدم إضعاف الإلزاميات:** لا يجوز لأي Profile أن يضعف متطلباً قانونياً أو تنظيمياً أو أمنياً أو تعاقدياً إلزامياً.
2. **`MUST` القيد الأكثر تقييداً عند تعارض الصلاحيات:** يسود القيد الأشد ما لم يوجد تفويض موثق أعلى صلاحية.
3. **`MUST` التوقف عند التعارض غير المحسوم:** إذا تعارضت قاعدتان من المستوى نفسه، تسجل الحالة `final_status: "conflict"` وتُضاف إلى `unresolved_conflicts` ولا تُحسم ضمنياً.
4. **`MUST` تقاطع النطاقات:** عند اختلاف نطاقات السماح، يُستخدم التقاطع ما لم ينص العقد صراحةً على غير ذلك.
5. **`MUST` السياق غير المحدد:** إذا تعذر تحديد السياق، يُسجّل `final_status: "not_determined"` مع بيان أثره على التخطيط؛ ولا يُفترض Profile غير مثبت.
6. **`MUST` خلو الوراثة من الدورات:** أي تركيب هرمي للـ Profiles يجب أن يكون خالياً من الدورات (`acyclic`).

## 3. السجل المطلوب

يُوثق كل قرار تركيب وفق `contracts/profile-resolution.schema.json` متضمناً `selection_source` (`user | inferred | policy`) وإصدار كل Profile و`not_applicable_rules_with_reason`.
