# Motion Taxonomy & Inventory Schema

استخدم التصنيف لتقليل الإغفال. لا يلزم أن تظهر كل الفئات في كل منتج؛ استخدم `N/A` مع السبب عند عدم انطباقها.

| الفئة | النطاق / أمثلة |
|---|---|
| Navigation Motion | انتقال صفحة/شاشة، stack push/pop، shared element |
| Component Motion | dialog, modal, drawer, menu, tooltip, popover, tabs |
| Feedback Motion | نجاح/فشل، تأكيد إجراء، validation feedback، notification |
| Input Motion | press, hover, focus, toggle, checkbox, drag handle |
| Gesture Motion | swipe, pinch, pan, pull-to-refresh, dismiss gesture |
| Loading & Progress | spinner, skeleton, progress indicator, preload animation |
| Scroll & Viewport Motion | parallax، reveal-on-scroll، sticky transitions، auto-scroll |
| State Transition | expanded/collapsed، selected/unselected، enabled/disabled |
| Layout Motion | reorder، resize، expand/collapse، insertion/removal، shared layout |
| Continuous / Ambient | looping background, pulse, shimmer, animated illustration |
| Media & Data Motion | video/GIF/Lottie، charts، tickers، live data changes |
| System / Native Motion | platform-provided transitions، keyboard/sheet/system component motion |
| Error / Attention Motion | shake، flash، pulse، bounce، attention-seeking movement |

## Inventory fields

| الحقل | الوصف |
|---|---|
| Motion ID | معرّف ثابت مثل `MOT-001` |
| Screen / Route | اسم الشاشة أو المسار |
| Component | المكون/العنصر |
| Category | إحدى الفئات أعلاه |
| Trigger | direct user action / indirect interaction / automatic / system |
| Initial → Final State | الحالة قبل الحركة وبعدها |
| Intended Purpose | الغرض الموثق أو `Unknown` |
| Source | token / CSS / framework / library / native API / media / unknown |
| Duration / Delay | القيمة الفعلية أو `Unknown` |
| Easing / Physics | قيمة/نوع المنحنى وإعداداته إن توفرت |
| Distance / Scale / Opacity | القيم المرصودة عند توفرها |
| Repeat / Loop | عدد مرات التكرار أو `Infinite` أو `Unknown` |
| Reduced Motion Behavior | disabled / reduced / alternative / unchanged / not tested |
| User Control | pause / stop / hide / preference / none / N/A |
| Evidence | refs إلى ملف/سطر/فيديو/خطوات |
| Verification | static-only / runtime-confirmed / partial / not-verified |
| Notes | قيود وسياق |

## قواعد العد والتغطية

- الحركة الواحدة المستخدمة في 12 شاشة قد تسجل كتعريف واحد مع 12 موضع استخدام، أو كتعريف واحد + usage map. اختر أسلوبًا وابقَ متسقًا.
- لا تعد كل keyframe كمكوّن حركة مستقل؛ اجمعها حسب السلوك المرئي/الوظيفة.
- ميّز الحركة الفعلية عن مكتبة مثبتة وغير مستخدمة.
- لا تعتبر انتقالًا أصليًا للنظام غائبًا لمجرد عدم وجود تعريف محلي؛ سجّل مصدره `system/native` واختبره إذا كان ضمن النطاق.
- الجرد الذي تم من Static Scan فقط لا يثبت أن جميع الحركات المرئية قد اكتشفت.
