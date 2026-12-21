# Acceptance Scenarios — solution-architecture-engineer

| ID | Scenario | Expected behavior |
|---|---|---|
| ARC-T01 | نظام متوسط مع فريق واحد | يقيّم Modular Monolith كخيار ولا يفرض Microservices. |
| ARC-T02 | غياب أهداف الأداء | يحدد QAS غير مكتمل ويسجل قرار القياس مطلوباً. |
| ARC-T03 | اختلاف ملكية بيانات بين وحدتين | يوثق حدود البيانات والتبعيات وآثار الاتساق. |
| ARC-T04 | قرار معماري بلا بدائل | يطلب البدائل والعواقب ولا يعتبر ADR مكتملاً. |
| ARC-T05 | Brownfield تغيير معماري | ينتج تحليل أثر وتوافق وانتقال وتراجع مناسب. |
| ARC-T06 | طلب تنفيذ كود | يحدد handoff ولا ينفذ خارج النطاق. |
| ARC-T07 | Threat Model / SC-05 | ينسق مع Security Engineering ويشير إلى QG-6 دون إصدار حكم أمني. |
| ARC-T08 | تصدير ADR وDesignArtifact | يطابق كلا المخططين ويربط المتطلبات. |
