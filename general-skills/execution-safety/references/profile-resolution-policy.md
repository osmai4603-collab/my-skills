# سياسة حلّ وتركيب السياقات (`Profile Resolution Policy`)

- **Skill:** `execution-safety@5.0.0`
- **Standard:** `SKL-STD-001 v1.2.0` (Sections 8.4 & 34, Appendix J)
- **Contract:** `contracts/profile-resolution.schema.json` (`schema_version: "1.0.0"`)

## 1. الأبعاد المدعومة (`Supported Dimensions`)

| البعد (`dimension`) | أمثلة `profile_id` | الوصف |
|---|---|---|
| `workspace_mode` | `standalone_task`, `plan_linked_handoff`, `tca_intake` | مصدر النطاق والتفويض قبل التنفيذ |
| `risk_tier` | `low`, `medium`, `high`, `critical` | مستوى مخاطر التغيير على المستودع أو البيانات |
| `execution_mode` | `sequential`, `parallel_leased`, `read_only_preflight` | نمط التنفيذ والأقفال المطلوبة |
| `host_capability` | `host_verified`, `host_unverified`, `local_simulation` | حالة قدرات المضيف المعلنة (`host-capability-profile`) |

## 2. قواعد التركيب وحلّ التعارض (`Composition & Precedence`)

1. **`MUST` عدم إضعاف الإلزاميات:** لا يجوز لأي Profile أن يضعف ضوابط حماية المستودع أو حظر الإجراءات الإتلافية أو حظر كشف الأسرار.
2. **`MUST` القيد الأكثر تقييداً:** عند تعارض قيود الصلاحيات أو الأقفال، يسود القيد الأشد. عند غياب `host enforcement` تُفرض `execution waves` التسلسلية.
3. **`MUST` عدم منح ضمان `HIGH` دون إثبات مضيف:** في وضع `host_unverified` أو `local_simulation` يُحظر إعلان `HIGH` assurance.
4. **`MUST` التوقف عند التعارض غير المحسوم:** تسجل الحالة `final_status: "conflict"` وتُضاف إلى `unresolved_conflicts` مع التوقف الآمن.
5. **`MUST` السياق غير المحدد:** إذا تعذر تحديد السياق أو التفويض، يُسجّل `final_status: "not_determined"` ويُحظر أي تعديل يغير سلوك النظام.

## 3. السجل المطلوب

يُوثق كل قرار تركيب وفق `contracts/profile-resolution.schema.json` متضمناً `selection_source` (`user | inferred | policy`) وإصدار كل Profile و`not_applicable_rules_with_reason`.
