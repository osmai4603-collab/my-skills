# Solution Architecture Rules Catalog

| Rule ID | Rule | Acceptance condition |
|---|---|---|
| ARC-01 | Driver traceability | كل قرار رئيسي مرتبط بمتطلب أو قيد أو خطر. |
| ARC-02 | Views fit-for-purpose | المناظير تغطي السياقات والمكونات والتبعيات اللازمة. |
| ARC-03 | Decision records | القرار الحاسم يوثق السياق والبدائل والاختيار والعواقب. |
| ARC-04 | Quality attribute measurability | QAS يحدد source/stimulus/environment/response/measure. |
| ARC-05 | Component ownership | لكل مكون مسؤولية وحدود وواجهات واعتماديات واضحة. |
| ARC-06 | Data ownership | ملكية البيانات والتعديلات والاتساق موضحة. |
| ARC-07 | Complexity control | التعقيد والمقايضات مبررة مقارنة بالمتطلبات. |
| ARC-08 | Evolution path | التغيير على نظام قائم يحدد الانتقال والتوافق والتراجع. |
| ARC-09 | Security handoff | المخاطر الأمنية تمر إلى Security Engineering وQG-6. |
| ARC-10 | No implementation claims | التصميم يميز بين Proposed وImplemented وVerified. |

هذه قواعد إنتاج داخلية؛ QG-2 وحده يقيّم AR-01..AR-06، وQG-6 يملك SC-05.
