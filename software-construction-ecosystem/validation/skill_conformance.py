#!/usr/bin/env python3
"""Per-skill SKL-STD-001 v1.2.0 conformance inventory and adjudication.

Static discovery creates candidate evidence only. It never marks a criterion or
skill compliant. Human review, evidence registration and gate decisions are
required before a positive conformance disposition can be accepted.
"""
from __future__ import annotations

import argparse
import csv
import hashlib
import json
import re
import shutil
import sys
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

try:
    import yaml
except ImportError:  # pragma: no cover - dependency documented in requirements
    yaml = None
try:
    import jsonschema
except ImportError:  # pragma: no cover - dependency documented in requirements
    jsonschema = None

ROOT = Path(__file__).resolve().parents[1]
STANDARD_ID = "SKL-STD-001"
STANDARD_VERSION = "1.2.0"
CONTROL_FILE = ROOT / "conformance/catalog/controls.json"
INVENTORY_FILE = ROOT / "conformance/skill-inventory.json"
SUMMARY_FILE = ROOT / "conformance/CONFORMANCE_INVENTORY.md"
MATRIX_FILE = ROOT / "conformance/skill-control-matrix.csv"
CLAUSE_MATRIX_FILE = ROOT / "conformance/standard-clause-control-matrix.csv"
STANDARD_FILE = ROOT / "standards/SKL-STD-001-v1.2.0.md"
ASSESSMENT_SCHEMA = ROOT / "conformance/schemas/skill-assessment.schema.json"
GATE_IDS = ["G1", "G2", "G3", "G4", "G5", "G6"]
FINAL_STATUSES = {"COMPLIANT", "PARTIALLY_COMPLIANT", "NON_COMPLIANT", "NOT_ASSESSED", "CONDITIONALLY_COMPLIANT"}
CONTROL_STATUSES = {"COMPLIANT", "PARTIALLY_COMPLIANT", "NON_COMPLIANT", "NOT_ASSESSED", "BLOCKED", "NOT_APPLICABLE"}
APPLICABILITY = {"APPLICABLE", "NOT_APPLICABLE", "CONDITIONAL", "UNDETERMINED"}

# 47 grouped controls derived from normative clauses and DoD/gate requirements.
# Section references point to the included authoritative SKL-STD-001 v1.2.0.
CONTROLS: list[dict[str, Any]] = [
 {"id":"SCL-001","title":"إثبات الحاجة والقيمة","requirement":"توثيق المشكلة أو فجوة التغطية والمستفيدين والقيمة المتوقعة ومبرر إنشاء المهارة أو تغييرها.","refs":["§1","§6.1","§6.3","Appendix A"],"strength":"MUST","class":"UNIVERSAL","tags":["proposal","readme","scope"]},
 {"id":"SCL-002","title":"مبرر الاستقلال","requirement":"إثبات أن المسؤولية لا تكرر مهارة قائمة، وأن فصلها يحقق استقلالاً أوضح أو يقلل التداخل.","refs":["§6.2","§7.2","§7.3"],"strength":"MUST","class":"UNIVERSAL","tags":["proposal","ownership","architecture"]},
 {"id":"SCL-003","title":"المسؤولية والنطاق والحدود","requirement":"تعريف المسؤولية الأساسية والمدخلات والمخرجات وما يقع داخل النطاق وخارجه ومتى تتوقف المهارة أو تحيل المهمة.","refs":["§2.1","§4.1","§4.5","§7.1","§7.2","§25.3"],"strength":"MUST","class":"UNIVERSAL","tags":["ownership","scope","skill","role"]},
 {"id":"SCL-004","title":"اختيار الأنماط التشغيلية","requirement":"إعلان نمط أساسي واحد، وتبرير الأنماط المساعدة وربط كل نمط بمسؤولية ومخرج وحدود واضحة.","refs":["§2.3","§2.4","§25.1"],"strength":"MUST","class":"UNIVERSAL","tags":["archetype","skill","index"]},
 {"id":"SCL-005","title":"مالك أساسي واحد للمخرج أو الحكم","requirement":"تحديد مالك أساسي واحد لكل مخرج أو حكم حاسم ومنع ازدواج الملكية أو احتساب النتيجة مرتين.","refs":["§4.2","§7.3","§25.3","§26.1"],"strength":"MUST","class":"UNIVERSAL","tags":["ownership","contracts","role","handoff"]},
 {"id":"SCL-006","title":"الاستقلال وقابلية التكامل","requirement":"إثبات قابلية استخدام المهارة مستقلة ضمن نطاقها، مع تعريف نقاط التكامل دون فرض تشغيل بقية المهارات بلا مبرر.","refs":["§4.3","§16.1","§38.1"],"strength":"MUST","class":"UNIVERSAL","tags":["integration","contracts","handoff","skill"]},
 {"id":"SCL-007","title":"الاستناد إلى الأدلة وعدم اختلاق النتائج","requirement":"ربط الأحكام والإجراءات بالأدلة أو التحقق الفعلي، وتوثيق عدم اليقين، وعدم تحويل غياب الدليل إلى نجاح أو مخالفة مثبتة.","refs":["§4.4","§12.1","§12.4","§40.5"],"strength":"MUST","class":"UNIVERSAL","tags":["evidence","validation","tests","skill"]},
 {"id":"SCL-008","title":"إثبات القدرة الفعلية","requirement":"عدم اعتبار التعليمات أو القوالب أو البرامج دليلاً كافياً على عمل القدرة؛ يجب اختيار سيناريو تحقق مناسب لطبيعتها.","refs":["§4.7","§17","§30.1","§30.3"],"strength":"MUST","class":"UNIVERSAL","tags":["tests","evaluation","validation","skill"]},
 {"id":"SCL-009","title":"دورة حياة تطوير مناسبة","requirement":"توثيق مراحل التطوير والبوابات المنطبقة وعدم تجاوز الاعتمادات أو التفويض قبل التنفيذ عالي الأثر.","refs":["§5","§18","§22"],"strength":"MUST","class":"UNIVERSAL","tags":["lifecycle","gates","release","workflow"]},
 {"id":"SCL-010","title":"تحليل التداخل والملكية","requirement":"تحليل المهارات ذات الصلة، وتوثيق قواعد فض التداخل والإحالة وسبب اختيار المالك الأساسي.","refs":["§7.2","§7.3","§25.3","§32"],"strength":"MUST","class":"UNIVERSAL","tags":["ownership","overlap","handoff","architecture"]},
 {"id":"SCL-011","title":"إعلان ملفات السياق المدعومة","requirement":"تحديد Context Profiles التي تدعمها المهارة ومصدر تعريفها ونسخها.","refs":["§8.1","§8.2","§34.1"],"strength":"MUST","class":"UNIVERSAL","tags":["profiles","context"]},
 {"id":"SCL-012","title":"اكتمال Profile","requirement":"تحديد أبعاد Profile ذات الصلة وقيوده ومالكه ومصدره وإصداره وآثار التركيب عند انطباقها.","refs":["§8.2","§34.1","§34.2"],"strength":"MUST","class":"CONDITIONAL","tags":["profiles","registry","context"]},
 {"id":"SCL-013","title":"انطباق Profile والقيود","requirement":"تعريف شروط التطبيق والاستبعاد والقيود والمعلومات أو الأدوات المطلوبة، وعدم ادعاء دعم غير مثبت.","refs":["§2.2","§8.3","§4.6"],"strength":"MUST","class":"UNIVERSAL","tags":["profiles","scope","context"]},
 {"id":"SCL-014","title":"تركيب Profiles وحل التعارض","requirement":"عند دعم التركيب، تعريف ترتيب التحميل والسلطة وفض التعارضات وعدم تخفيف القيود، وإصدار سجل للحل.","refs":["§8.4","§34.2","§34.3","§34.4"],"strength":"MUST","class":"CONDITIONAL","tags":["profiles","registry","resolution"]},
 {"id":"SCL-015","title":"مصدر حقيقة منظم للقواعد","requirement":"تحديد مصدر حقيقة منظم للقواعد أو المعايير التي توجه قرارات المهارة.","refs":["§9.1","§9.4"],"strength":"MUST","class":"UNIVERSAL","tags":["rules","criteria","references"]},
 {"id":"SCL-016","title":"بيانات القاعدة أو المعيار","requirement":"توفير هوية القاعدة ومالكها وإصدارها ونوعها وانطباقها وطريقة التحقق والأدلة والمصدر بالحد المناسب.","refs":["§9.2","§9.4"],"strength":"MUST","class":"UNIVERSAL","tags":["rules","criteria","catalog"]},
 {"id":"SCL-017","title":"تمييز مستويات الإلزام","requirement":"الفصل بين المتطلبات الإلزامية والتوصيات والممارسات وقواعد المشروع، وعدم رفع التوصية إلى إلزام دون سند.","refs":["§3","§9.3"],"strength":"MUST","class":"UNIVERSAL","tags":["rules","criteria","standards"]},
 {"id":"SCL-018","title":"قابلية تتبع القواعد","requirement":"ربط القاعدة بمصدرها ونسختها وطريقة التحقق والنتيجة المتوقعة والأدلة والقيود.","refs":["§9.4","§31.1"],"strength":"MUST","class":"UNIVERSAL","tags":["rules","traceability","evidence"]},
 {"id":"SCL-019","title":"سجل المراجع ومصدرها","requirement":"تسجيل المراجع المهمة ومصدرها وناشرها وإصدارها أو تاريخ الوصول وسلطتها وانطباقها والمهارات المرتبطة بها.","refs":["§10.1","§10.4","§37.1"],"strength":"MUST","class":"UNIVERSAL","tags":["references","source-register","standards"]},
 {"id":"SCL-020","title":"سياسة تحميل المراجع","requirement":"تحديد المراجع التي يجب تحميلها ومتى وكيف، مع تبرير التحميل وتفضيل الحد الأدنى الكافي وعدم متابعة عمل يتطلب مرجعاً إلزامياً غير متاح.","refs":["§10.2","§10.3","§15"],"strength":"MUST","class":"UNIVERSAL","tags":["references","loading","skill"]},
 {"id":"SCL-021","title":"دورة حياة المراجع والتاريخ","requirement":"تحديد محفزات مراجعة المراجع والتقاعد والتوافق التاريخي وأثر تغيير المرجع على القواعد والنتائج السابقة.","refs":["§10.5","§19.3","§19.4","§37"],"strength":"MUST","class":"UNIVERSAL","tags":["references","lifecycle","changelog"]},
 {"id":"SCL-022","title":"منهجية التنفيذ وسير العمل","requirement":"تعريف خطوات التنفيذ والمدخلات والمخرجات وترتيبها ونقاط القرار بما يناسب النمط التشغيلي.","refs":["§11.1","§11.2","§15"],"strength":"MUST","class":"UNIVERSAL","tags":["workflow","methods","skill"]},
 {"id":"SCL-023","title":"الأدوات والصلاحيات والأمن والخصوصية","requirement":"تحديد الأدوات المسموحة وحدود الصلاحيات ونموذج التهديد وحماية البيانات والثقة والتفويض والموافقات.","refs":["§11.4","§28.4","§28.5","§33"],"strength":"MUST","class":"UNIVERSAL","tags":["permissions","security","privacy","threat"]},
 {"id":"SCL-024","title":"نموذج الأدلة والتحقق","requirement":"تحديد الحد الأدنى للأدلة ومصدرها وسياقها وتاريخها وطريقة جمعها وحدود الثقة والتنقيح، وحالات التحقق المناسبة.","refs":["§12.1","§12.2","§30.2"],"strength":"MUST","class":"UNIVERSAL","tags":["evidence","validation","verification"]},
 {"id":"SCL-025","title":"عقد المخرجات المنظمة","requirement":"تعريف بيانات المخرجات أو النتائج بما يشمل الهوية والمالك والقاعدة والأدلة والحالة والأثر والتتبع.","refs":["§6.3","§12.3","§14","§26.2"],"strength":"MUST","class":"UNIVERSAL","tags":["contracts","outputs","schemas","templates"]},
 {"id":"SCL-026","title":"قواعد إصدار النتائج والتقييم","requirement":"تحديد متى تصدر نتيجة أو حكم، وحدود التفسير، والفصل بين الشدة والأولوية والثقة والأثر والجاهزية والدرجة.","refs":["§12.4","§13","§40.5"],"strength":"MUST","class":"UNIVERSAL","tags":["verdict","scoring","evaluation","rubric"]},
 {"id":"SCL-027","title":"معمارية الحزمة وتنظيم الأصول","requirement":"تنظيم الحزمة بحيث تفصل نقطة الدخول عن المراجع والقواعد والقوالب والعقود والاختبارات والتوثيق بحسب الحاجة.","refs":["§14.1","§14.2"],"strength":"MUST","class":"UNIVERSAL","tags":["architecture","references","templates","tests"]},
 {"id":"SCL-028","title":"استيفاء نقطة دخول SKILL.md","requirement":"استيفاء أقسام نقطة الدخول اللازمة: الهوية والغرض والنطاق والمدخلات والمنهجية والمراجع والمخرجات والقيود والتحقق والأدوات والملفات التعريفية والتغيير والتقييم والتشغيل حسب الانطباق.","refs":["§15"],"strength":"MUST","class":"UNIVERSAL","tags":["skill","entrypoint","readme"]},
 {"id":"SCL-029","title":"عقود التكامل","requirement":"تعريف واستخدام عقود متوافقة للسياق والنطاق والملف التعريفي والقاعدة والدليل والأصل والنتيجة والتغيير والإحالة والتقييم وسير العمل والتقرير حسب الانطباق.","refs":["§16.1","§16.2"],"strength":"MUST","class":"CONDITIONAL","tags":["contracts","integration","schemas"]},
 {"id":"SCL-030","title":"دورة الإحالة والتسليم","requirement":"عند وجود إحالات، تعريف الطرفين والسبب والسياق والأدلة والحالة والوقت والحل، مع حفظ مسؤولية الإحالة ومعالجة التعطل.","refs":["§16.3","§7.3","§38.5"],"strength":"MUST","class":"CONDITIONAL","tags":["handoff","referral","integration"]},
 {"id":"SCL-031","title":"التوافق والإصدارات والإهمال","requirement":"اعتماد SemVer أو سياسة معلنة، وفصل إصدارات الحزمة عن العقود والقواعد والملفات التعريفية، وإدارة التوافق والإهمال والترحيل.","refs":["§16.4","§19.2","§19.4"],"strength":"MUST","class":"UNIVERSAL","tags":["version","changelog","deprecation","contracts"]},
 {"id":"SCL-032","title":"مستويات ضمان الجودة والتحقق","requirement":"اختيار مستويات تحقق مناسبة من الهيكل والمراجع والتعليمات والقواعد وسير العمل والأدلة والمخرجات والملفات التعريفية والأدوات والأمن والتغيير والتكامل والانحدار.","refs":["§17.1","§30.1"],"strength":"MUST","class":"UNIVERSAL","tags":["tests","validation","qa"]},
 {"id":"SCL-033","title":"سيناريوهات القبول والاختبار السلبي","requirement":"توثيق حالات سليمة وحدية وخارج النطاق ونقص الأدلة والتعارضات والإحالات والمدخلات غير الموثوقة والصلاحيات والفشل الجزئي والانحدار والمعايرة المناسبة.","refs":["§17.2","§17.3","§36.4"],"strength":"MUST","class":"UNIVERSAL","tags":["tests","negative","fixtures","evaluation"]},
 {"id":"SCL-034","title":"تطبيق بوابات القبول G1–G6","requirement":"تحديد انطباق بوابات G1–G6 وتكييف أدلتها حسب النمط، مع بقاء G1 وG2 وG3 وG4 وG6 واجبة وG5 مشروطة بالتكامل.","refs":["§18","§18.4"],"strength":"MUST","class":"UNIVERSAL","tags":["gates","release","approval"]},
 {"id":"SCL-035","title":"أدلة البوابات وحالاتها","requirement":"عدم تسجيل PASS دون تحقق فعلي وأدلة ومراجع وتاريخ ومراجع مستقل؛ وتبرير NOT APPLICABLE وعدم اعتبارها وسيلة لتجاوز متطلب إلزامي.","refs":["§18.1","§18.2","§18.3"],"strength":"MUST","class":"UNIVERSAL","tags":["gates","evidence","review","approval"]},
 {"id":"SCL-036","title":"توثيق الإصدار والنشر","requirement":"توفير README وCHANGELOG وVERSION والوثائق والقيود وسجل المصدر الخارجي وسياسة الإهمال وفق حجم الحزمة.","refs":["§19.1","§19.3","§19.4"],"strength":"MUST","class":"UNIVERSAL","tags":["readme","changelog","version","docs"]},
 {"id":"SCL-037","title":"تحليل أثر التغيير ونطاقه","requirement":"قبل التغيير الجوهري تحديد الأصول والمهارات والمستهلكين والنتائج والاختبارات والإصدار والترحيل المتأثرين.","refs":["§20","§28.1","§28.2","§28.3"],"strength":"MUST","class":"CONDITIONAL","tags":["change","impact","scope","changelog"]},
 {"id":"SCL-038","title":"إدارة الاستثناءات","requirement":"تسجيل الاستثناءات المحدودة مع المتطلب والسبب والنطاق والمخاطر والضوابط التعويضية والمالك والموافقة وتاريخ المراجعة أو الانتهاء.","refs":["§21","§18.2"],"strength":"MUST","class":"CONDITIONAL","tags":["exceptions","governance","approval"]},
 {"id":"SCL-039","title":"استيفاء Definition of Done","requirement":"تحويل عناصر DoD المنطبقة إلى قائمة قابلة للفحص وربطها بالأدلة والبوابات، دون إعلان الجاهزية لمجرد وجود الوثائق.","refs":["§22"],"strength":"MUST","class":"UNIVERSAL","tags":["done","gates","tests","evidence"]},
 {"id":"SCL-040","title":"الأدوار والمسؤوليات والاستقلال","requirement":"تحديد مسؤوليات المقترح والمعمارية والتنفيذ ومراجعة المجال والجودة والأمن والتقييم والتكامل والتشغيل والحوكمة واعتماد الإصدار، مع فصل المراجعة عن التنفيذ بحسب المخاطر.","refs":["§23","§18.3","§33.5"],"strength":"MUST","class":"UNIVERSAL","tags":["review","governance","ownership","security"]},
 {"id":"SCL-041","title":"مؤشرات الجودة وحدود استخدامها","requirement":"تحديد مؤشرات ملائمة عند استخدامها مع طريقة القياس والعينة والسياق، وعدم استخدامها منفردة كحكم مطابقة.","refs":["§24","§36.5"],"strength":"SHOULD","class":"CONDITIONAL","tags":["metrics","evaluation","operations"]},
 {"id":"SCL-042","title":"حدود مراحل التصميم والبناء والتدقيق","requirement":"تثبيت حدود الملكية بين المتطلبات والتصميم والبناء والتدقيق والتحويل والتنسيق، ومنع الأنماط المساعدة من توسيع الصلاحيات ضمنياً.","refs":["§25.1","§25.2","§32"],"strength":"MUST","class":"UNIVERSAL","tags":["archetype","ownership","boundaries"]},
 {"id":"SCL-043","title":"ملكية الأصل وبياناته ودورة تعديله","requirement":"تمييز الأصول المنتجة عن المستهلكة أو المراجعة، وتسجيل هويتها ومالكها وإصدارها ومراجعها وحالة التحقق وعمليات supersedes.","refs":["§26.1","§26.2","§26.3","§26.4"],"strength":"MUST","class":"UNIVERSAL","tags":["artifact","ownership","contracts","traceability"]},
 {"id":"SCL-044","title":"اكتشاف مساحة العمل وخط الأساس","requirement":"للمهارات التي تفحص أو تعدل مساحة عمل، اكتشاف الحالة الفعلية وتثبيت خط أساس موثق قبل التغيير.","refs":["§27","§28.3"],"strength":"MUST","class":"CONDITIONAL","tags":["workspace","baseline","change"]},
 {"id":"SCL-045","title":"التفويض والتغيير الآمن والتعافي","requirement":"للمهارات المعدلة للأصول، تحديد الخطة والنطاق المسموح والمستبعد والموافقات وحدود التغيير وإعادة المحاولة والاسترداد والتعامل مع الفشل الجزئي.","refs":["§28.4","§28.5","§29","§35"],"strength":"MUST","class":"CONDITIONAL","tags":["change","recovery","permissions","baseline"]},
 {"id":"SCL-046","title":"التحقق وسلسلة التتبع والإكمال","requirement":"الفصل بين التنفيذ والتحقق؛ توثيق طبقات التحقق ونطاقه وأدلته؛ وتتبع الحاجة والمتطلب والقرار والتغيير والاختبار والنتيجة؛ وعدم إعلان Verified دون الشروط المنطبقة.","refs":["§30","§31","§11.3"],"strength":"MUST","class":"UNIVERSAL","tags":["validation","traceability","completion","tests"]},
 {"id":"SCL-047","title":"الأمن والتركيب والتنسيق والرصد والتقييم","requirement":"عند انطباقها، ضبط الثقة والخصوصية وتركيب Profiles والتغيير والتقييم والمعايرة ودورة المرجع والتنسيق بين المهارات والرصد وسجلات التدقيق والاستجابة للحوادث، دون ادعاء قدرة غير منفذة.","refs":["§33","§34","§35","§36","§37","§38","§39","§40"],"strength":"MUST","class":"CONDITIONAL","tags":["security","profiles","change","evaluation","references","orchestration","operations","audit"]}
]

TAG_PATH_TOKENS = {
 "proposal":["proposal","need","business-case"], "readme":["readme"], "scope":["scope","limitations"],
 "ownership":["ownership","boundary","overlap","role.yaml","_index"], "architecture":["architecture","adr"],
 "archetype":["skill.md","_index","manifest"], "role":["role.yaml","_index"], "index":["_index"],
 "integration":["integration","contracts","handoff"], "handoff":["handoff","referral"],
 "contracts":["contract","schema","produces","consumes"], "profiles":["profile","supported-profiles"], "context":["context"],
 "registry":["registry"], "resolution":["resolution","resolver"], "rules":["rules","criteria"], "criteria":["rules","criteria"],
 "catalog":["catalog"], "references":["references","source-register","reference"], "standards":["standard"],
 "loading":["reference-loading","loading-policy"], "lifecycle":["lifecycle","sop"], "workflow":["workflow","method","sop"],
 "methods":["methods","workflow","sop"], "permissions":["permission","tool-policy"], "security":["security","threat"],
 "privacy":["privacy","data-classification"], "evidence":["evidence","finding","result"], "validation":["validation","validator"],
 "verification":["verification","test"], "outputs":["output","artifact","template"], "schemas":["schema","contract"],
 "verdict":["verdict","finding","acceptance"], "scoring":["score","rubric","severity"], "evaluation":["evaluation","benchmark","gold"],
 "templates":["template"], "tests":["test","acceptance","fixture"], "negative":["negative","security-test"],
 "gates":["gate","acceptance"], "release":["release","changelog","version"], "approval":["approval","signoff"],
 "version":["version","changelog"], "changelog":["changelog"], "deprecation":["deprecation","retire"],
 "docs":["docs","readme"], "change":["change","changelog"], "impact":["impact","change"], "exceptions":["exception","waiver"],
 "governance":["governance","policy"], "review":["review","rubric","acceptance"], "done":["done","checklist"],
 "metrics":["metric","sli","slo","observability"], "boundaries":["boundary","ownership"], "artifact":["artifact","template","schema"],
 "traceability":["traceability","rtm","requirement"], "workspace":["workspace","baseline"], "baseline":["baseline","manifest"],
 "recovery":["recovery","rollback","runbook"], "completion":["completion","validation"], "orchestration":["orchestration","workflow"],
 "operations":["operations","observability","runbook"], "audit":["audit","log","provenance"]
}


def sha256(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()


def load_yaml(path: Path) -> Any:
    if yaml is None:
        raise RuntimeError("PyYAML is required. Install validation/requirements-dev.txt")
    return yaml.safe_load(path.read_text(encoding="utf-8"))


def read_skill_version(skill_dir: Path, text: str) -> str:
    version_file = skill_dir / "VERSION"
    if version_file.is_file():
        return version_file.read_text(encoding="utf-8").strip()
    patterns = [
        r"Skill version:\s*`?([0-9]+\.[0-9]+\.[0-9]+)",
        r"Version / Lifecycle:\s*`?([0-9]+\.[0-9]+\.[0-9]+)",
        r"(?:\*\*)?(?:الإصدار|إصدار المهارة)(?:\*\*)?\s*[:：]\s*(?:\*\*)?\s*`?([0-9]+\.[0-9]+\.[0-9]+)",
    ]
    for pat in patterns:
        m = re.search(pat, text, re.I)
        if m:
            return m.group(1)
    return "UNKNOWN"


def parse_archetype(text: str, fallback: str | None = None) -> str:
    # Prefer a dedicated line and stop at markdown separators / secondary metadata.
    for line in text.splitlines():
        if "النمط الأساسي" in line or "Primary Archetype" in line:
            m = re.search(r"(?:\*\*)?(?:النمط الأساسي|Primary Archetype)(?:\*\*)?\s*[:：]\s*(?:\*\*)?\s*(.+)$", line, re.I)
            if m:
                value = m.group(1).strip()
                value = re.split(r"\s*[·|]\s*|\s+\*\*هدف التوافق|\s+\*\*Skill", value)[0]
                value = re.sub(r"\s+", " ", value).strip(" `*؛;.")
                if value:
                    return value
        if "Skill type (Archetype)" in line or "Archetype:" in line:
            m = re.search(r"(?:\*\*)?(?:Skill type \(Archetype\)|Archetype)(?:\*\*)?\s*[:：]\s*(?:\*\*)?\s*(.+)$", line, re.I)
            if m:
                value = m.group(1).strip()
                value = re.split(r"\s*[·|]\s*|\s{2,}", value)[0].strip(" `*؛;.")
                if value:
                    return value
    return fallback or "UNDECLARED"


def parse_skill_text_id(text: str) -> str | None:
    patterns = [
        r"(?:\*\*)?Skill ID\s*[:：]\s*(?:\*\*)?\s*`?([A-Za-z0-9_.-]+)",
        r"(?:\*\*)?معرّف المهارة(?:\*\*)?\s*[:：]\s*(?:\*\*)?\s*`?([A-Za-z0-9_.-]+)",
        r"(?:\*\*)?معرف المهارة(?:\*\*)?\s*[:：]\s*(?:\*\*)?\s*`?([A-Za-z0-9_.-]+)",
    ]
    for pat in patterns:
        m = re.search(pat, text, re.I)
        if m:
            return m.group(1).strip("`.,؛; ")
    return None


def role_skill_index() -> dict[str, dict[str, Any]]:
    result: dict[str, dict[str, Any]] = {}
    for index_path in sorted((ROOT / "roles").glob("*/skills/_index.yaml")):
        index = load_yaml(index_path) or {}
        role_slug = index_path.parents[1].name
        for item in index.get("skills", []) or []:
            slug = str(item.get("name") or item.get("path", "").strip("/").split("/")[-1])
            path = str(item.get("path", f"skills/{slug}/")).strip("/")
            skill_dir = index_path.parent / path.removeprefix("skills/")
            # Some indexes have the canonical skills/<slug>/ path, others use an abbreviated path.
            if not (skill_dir / "SKILL.md").is_file():
                skill_dir = index_path.parent / "skills" / slug
            result[str(item.get("skill_id"))] = {
                "skill_id": str(item.get("skill_id")), "slug": slug, "role": role_slug,
                "role_id": index.get("role_id"), "role_version": index.get("role_version"),
                "status": item.get("status", "UNDECLARED"),
                "archetype": item.get("primary_archetype", "UNDECLARED"),
                "owned_outputs": item.get("owned_outputs", []),
                "path": skill_dir.relative_to(ROOT).as_posix(),
                "index_path": index_path.relative_to(ROOT).as_posix(),
            }
    return result


STANDARD_ARCHETYPES = {
    "Audit / Evaluation", "Advisory / Research", "Diagnostic / Troubleshooting",
    "Design / Specification", "Authoring / Generation", "Construction / Implementation",
    "Transformation / Migration", "Orchestration / Workflow",
}
ARCHETYPE_ALIASES = {
    "Audit / Evaluation Skill": "Audit / Evaluation",
    "Verification / Evaluation": "Audit / Evaluation",
    "Orchestration / Coordination": "Orchestration / Workflow",
}

def archetype_alignment(raw: str) -> tuple[str, str]:
    if raw in STANDARD_ARCHETYPES:
        return raw, "MATCH"
    if raw in ARCHETYPE_ALIASES:
        return ARCHETYPE_ALIASES[raw], "NEEDS_OWNER_REVIEW"
    return "UNMAPPED", "NEEDS_OWNER_REVIEW"


def scan_inventory() -> list[dict[str, Any]]:
    entries: list[dict[str, Any]] = []
    indexed = role_skill_index()
    seen_ids: set[str] = set()
    # Current role-atomic skills: identity and archetype are resolved from _index.yaml.
    for skill_id, meta in sorted(indexed.items()):
        skill_dir = ROOT / meta["path"]
        skill_file = skill_dir / "SKILL.md"
        if not skill_file.is_file():
            continue
        text = skill_file.read_text(encoding="utf-8")
        version = read_skill_version(skill_dir, text)
        embedded = parse_skill_text_id(text)
        item = {
            "skill_id": skill_id, "name": meta["slug"], "version": version,
            "status": meta["status"], "primary_archetype": meta["archetype"],
            "declared_archetype_in_skill": parse_archetype(text),
            "inventory_class": "ROLE_ATOMIC", "owner_role": meta["role"],
            "role_id": meta["role_id"], "role_version": meta["role_version"],
            "index_path": meta["index_path"],
            "package_root": str(Path(meta["path"]).parent.parent.as_posix()),
            "skill_root": meta["path"], "skill_file": (Path(meta["path"]) / "SKILL.md").as_posix(),
            "identity_source": "roles/*/skills/_index.yaml", "embedded_skill_id": embedded,
            "identity_consistency": "MATCH" if embedded == skill_id else ("INDEX_AUTHORITATIVE_EMBEDDED_MISSING" if not embedded else "INDEX_AUTHORITATIVE_TEXT_MISMATCH"),
            "owned_outputs": meta["owned_outputs"],
        }
        entries.append(item); seen_ids.add(skill_id)

    # Legacy top-level packages retained for compatibility; assess as artifacts, not role-atomic duplicates.
    registry = {}
    registry_path = ROOT / "orchestrator-runtime/config/skill-registry.json"
    if registry_path.is_file():
        try:
            raw = json.loads(registry_path.read_text(encoding="utf-8"))
            for x in raw.get("skills", []): registry[x.get("name", "")] = x.get("skill_id")
        except Exception:
            pass
    deprecation_map = {}
    dep_path = ROOT / "skills/DEPRECATION_INDEX.md"
    if dep_path.is_file():
        for line in dep_path.read_text(encoding="utf-8").splitlines():
            m = re.match(r"\|\s*\[`([^`]+)`\].*\|\s*\[`([^`]+)`\].*", line)
            if m: deprecation_map[m.group(1)] = m.group(2)
    for skill_file in sorted((ROOT / "skills").glob("*/SKILL.md")):
        slug = skill_file.parent.name
        if slug == "DEPRECATION_INDEX": continue
        text = skill_file.read_text(encoding="utf-8")
        embedded = parse_skill_text_id(text)
        canonical = embedded or registry.get(slug) or f"software-construction.{slug}"
        # Canonicalize old unqualified IDs while preserving the source literal as an alias.
        canonical = canonical if canonical.startswith("software-construction.") else f"software-construction.{canonical}"
        if canonical in seen_ids:
            canonical = f"software-construction.legacy.{slug}"
        version = read_skill_version(skill_file.parent, text)
        entries.append({
            "skill_id": canonical, "name": slug, "version": version,
            "status": "LEGACY_COMPATIBILITY / NOT ASSESSED", "primary_archetype": parse_archetype(text),
            "inventory_class": "LEGACY_COMPATIBILITY", "owner_role": None,
            "package_root": f"skills/{slug}", "skill_root": f"skills/{slug}", "skill_file": f"skills/{slug}/SKILL.md",
            "identity_source": "legacy package identifier normalized from SKILL.md / runtime registry / directory",
            "index_path": "skills/DEPRECATION_INDEX.md",
            "embedded_skill_id": embedded, "embedded_skill_id_raw": embedded,
            "mapped_role": deprecation_map.get(slug),
            "identity_consistency": "CANONICALIZED" if embedded and not embedded.startswith("software-construction.") else ("PRESENT" if embedded else "DERIVED_FROM_PACKAGE_SLUG"),
            "owned_outputs": [],
        }); seen_ids.add(canonical)

    # Seven independent quality-gate skills are inventoried with clearly marked local IDs.
    for skill_file in sorted((ROOT / "integration/software-levels").glob("level-*/SKILL.md")):
        slug = skill_file.parent.name
        text = skill_file.read_text(encoding="utf-8")
        local_id = f"software-construction.quality-gate.{slug}"
        version = read_skill_version(skill_file.parent, text)
        qg = re.search(r"QG-([1-7])", text)
        entries.append({
            "skill_id": local_id, "name": slug, "version": version,
            "status": "NOT ASSESSED", "primary_archetype": parse_archetype(text, "Audit / Evaluation"),
            "inventory_class": "QUALITY_GATE", "owner_role": f"quality-gate-{qg.group(1) if qg else slug}",
            "package_root": "integration/software-levels", "skill_root": f"integration/software-levels/{slug}",
            "skill_file": f"integration/software-levels/{slug}/SKILL.md", "identity_source": "local conformance registry ID; not a runtime identity", "index_path": "integration/software-levels/README.md",
            "embedded_skill_id": parse_skill_text_id(text), "identity_consistency": "LOCAL_REGISTRY_ID",
            "gate_id": f"QG-{qg.group(1)}" if qg else None, "owned_outputs": [],
        }); seen_ids.add(local_id)

    entries.sort(key=lambda x: (x["inventory_class"], x["skill_id"]))
    # Preserve source archetype text and expose a candidate mapping for human confirmation.
    for item in entries:
        candidate, alignment = archetype_alignment(item["primary_archetype"])
        item["standard_archetype_candidate"] = candidate
        item["archetype_alignment"] = alignment
        item["record_key"] = re.sub(r"[^a-z0-9]+", "-", item["skill_id"].lower()).strip("-")
        item["skill_sha256"] = sha256(ROOT / item["skill_file"])
    return entries


def control_catalog() -> dict[str, Any]:
    return {"standard_id": STANDARD_ID, "standard_version": STANDARD_VERSION,
            "standard_status": "Published — Engineering Reference", "standard_source": "standards/SKL-STD-001-v1.2.0.md",
            "standard_sha256": sha256(STANDARD_FILE), "catalog_version": "1.0.0",
            "control_count": len(CONTROLS), "interpretation": "Controls are grouped assessment units mapped to exact sections. Catalog coverage does not replace clause-by-clause reviewer judgment.", "controls": CONTROLS}


def skill_candidate_files(skill: dict[str, Any]) -> list[dict[str, Any]]:
    roots = [ROOT / skill["skill_root"]]
    if skill.get("owner_role"):
        roots.append(ROOT / "roles" / skill["owner_role"])
    elif skill["inventory_class"] == "QUALITY_GATE":
        roots.append(ROOT / "integration/software-levels")
    paths: dict[str, Path] = {}
    for base in roots:
        if base.exists():
            for p in base.rglob("*"):
                if p.is_file() and p.suffix.lower() in {".md", ".yaml", ".yml", ".json", ".csv", ".toml", ".txt"} and p.name not in {"MANIFEST.sha256"}:
                    try: rel = p.relative_to(ROOT).as_posix()
                    except ValueError: continue
                    paths[rel] = p
    # System-wide sources are candidate context only; they are not per-skill proof.
    for rel in ["standards/SKL-STD-001-v1.2.0.md", "architecture/SKILL_OWNERSHIP_AND_BOUNDARY_MATRIX.md", "contracts/CONTRACTS_OVERVIEW.md", "governance/STANDARD-REFERENCE-POLICY.md"]:
        p = ROOT / rel
        if p.is_file(): paths[rel] = p
    result = []
    for rel, p in sorted(paths.items()):
        try: size = p.stat().st_size
        except OSError: continue
        if size > 2_000_000: continue
        result.append({"path": rel, "sha256": sha256(p), "size_bytes": size, "evidence_state": "CANDIDATE_ONLY_NOT_VERIFIED"})
    return result


def files_for_control(candidates: list[dict[str, Any]], control: dict[str, Any]) -> list[str]:
    tags = control["tags"]
    tokens = set()
    for tag in tags: tokens.update(TAG_PATH_TOKENS.get(tag, [tag]))
    matches = []
    for f in candidates:
        p = f["path"].lower()
        if any(t in p for t in tokens): matches.append(f["path"])
    # Prefer skill-root and owner-package files; keep global refs but mark them merely as candidates.
    return matches[:12]


def build_assessment(skill: dict[str, Any], candidates: list[dict[str, Any]]) -> dict[str, Any]:
    controls = []
    for c in CONTROLS:
        controls.append({
            "control_id": c["id"], "normative_strength": c["strength"], "criterion_class": c["class"],
            "applicability": "UNDETERMINED", "status": "NOT_ASSESSED",
            "evidence_refs": [], "candidate_evidence_paths": files_for_control(candidates, c),
            "rationale": "لم يجر تقييم هذا الضابط بعد. المسارات المرشحة قرائن لا تثبت الاستيفاء.",
            "gap": None, "reviewer_id": None, "reviewed_at": None,
        })
    return {
        "record_schema_version": "1.0.0", "assessment_id": f"SCA-{skill['record_key']}-001",
        "skill_id": skill["skill_id"], "skill_name": skill["name"], "skill_version": skill["version"],
        "inventory_class": skill["inventory_class"], "primary_archetype": skill["primary_archetype"],
        "standard_archetype_candidate": skill.get("standard_archetype_candidate"),
        "archetype_alignment": skill.get("archetype_alignment"),
        "identity_source": skill.get("identity_source"), "index_path": skill.get("index_path"),
        "identity_consistency": skill.get("identity_consistency"),
        "skill_file": skill["skill_file"], "skill_sha256": skill["skill_sha256"],
        "standard": {"id": STANDARD_ID, "version": STANDARD_VERSION, "status": "Published — Engineering Reference", "source": "standards/SKL-STD-001-v1.2.0.md"},
        "assessment_scope": {"profiles": [], "environment": None, "limitations": ["هذا السجل خط أساس أولي؛ لا يمثل تقييماً بشرياً أو سلوكياً." ]},
        "assessment_status": "NOT_ASSESSED", "decision": None,
        "controls": controls,
        "evidence_register": [],
        "candidate_evidence": candidates,
        "gates": [{"gate_id": g, "applicability": "UNDETERMINED", "status": "NOT_ASSESSED", "evidence_refs": [], "rationale": None, "reviewer_id": None, "reviewer_role": None, "reviewed_at": None} for g in GATE_IDS],
        "implemented_by": None, "conditions": [], "conditional_approval": {},
        "reviews": {"domain_review": {"reviewer_id": None, "reviewer_role": None, "independent": None, "status": "NOT_ASSESSED", "evidence_refs": [], "reviewed_at": None},
                    "qa_review": {"reviewer_id": None, "reviewer_role": None, "independent": None, "status": "NOT_ASSESSED", "evidence_refs": [], "reviewed_at": None},
                    "security_review": {"reviewer_id": None, "reviewer_role": None, "independent": None, "applicable": None, "status": "NOT_ASSESSED", "evidence_refs": [], "reviewed_at": None, "rationale": None}},
        "exception_refs": [], "generated_at": datetime.now(timezone.utc).isoformat(),
        "generator": "validation/skill_conformance.py", "notes": ["Candidate evidence paths are not evidence verification and must not be counted as compliance."]
    }


def write_json(path: Path, value: Any) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(value, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def create_clause_control_matrix() -> list[dict[str, Any]]:
    """Map every numbered standard heading to direct or inherited grouped controls."""
    text = STANDARD_FILE.read_text(encoding="utf-8")
    headings: list[tuple[str, str, int]] = []
    for line in text.splitlines():
        match = re.match(r"^(#{1,6})\s*(?:§\s*)?(\d+(?:\.\d+)*)\s+(.+)$", line)
        if match:
            headings.append((match.group(2), match.group(3).strip(), len(match.group(1))))
    by_section: dict[str, set[str]] = {}
    for control in CONTROLS:
        for ref in control["refs"]:
            section = ref.removeprefix("§")
            if re.fullmatch(r"\d+(?:\.\d+)*", section):
                by_section.setdefault(section, set()).add(control["id"])
    rows: list[dict[str, Any]] = []
    for section, title, level in headings:
        controls = set(by_section.get(section, set()))
        mapping = "DIRECT" if controls else "INHERITED"
        if not controls:
            parts = section.split(".")
            for cut in range(len(parts) - 1, 0, -1):
                parent = ".".join(parts[:cut])
                if by_section.get(parent):
                    controls = set(by_section[parent])
                    break
        if not controls:
            mapping = "UNMAPPED"
        strengths = sorted({next(c["strength"] for c in CONTROLS if c["id"] == cid) for cid in controls})
        rows.append({"clause": section, "title": title, "heading_level": level, "mapping_type": mapping,
                     "control_ids": ";".join(sorted(controls)), "normative_strengths": ";".join(strengths)})
    with CLAUSE_MATRIX_FILE.open("w", encoding="utf-8-sig", newline="") as stream:
        writer = csv.DictWriter(stream, fieldnames=list(rows[0].keys()))
        writer.writeheader(); writer.writerows(rows)
    return rows


def generate_inventory(write_assessments: bool = True) -> dict[str, Any]:
    skills = scan_inventory()
    if not skills:
        raise RuntimeError("No SKILL.md files found in configured inventory roots")
    ids = [x["skill_id"] for x in skills]
    if len(ids) != len(set(ids)):
        dup = sorted({x for x in ids if ids.count(x) > 1})
        raise RuntimeError(f"Duplicate skill IDs: {dup}")
    catalog = control_catalog()
    write_json(CONTROL_FILE, catalog)
    inventory = {"inventory_version":"1.0.0", "standard_id":STANDARD_ID, "standard_version":STANDARD_VERSION,
                 "generated_at":datetime.now(timezone.utc).isoformat(), "skill_count":len(skills), "control_count":len(CONTROLS), "skills":skills}
    write_json(INVENTORY_FILE, inventory)
    baseline_dir = ROOT / "conformance/baseline-assessments"
    work_dir = ROOT / "conformance/assessments"
    baseline_dir.mkdir(parents=True, exist_ok=True); work_dir.mkdir(parents=True, exist_ok=True)
    rows = []
    for skill in skills:
        candidates = skill_candidate_files(skill)
        assessment = build_assessment(skill, candidates)
        base_file = baseline_dir / f"{skill['record_key']}.json"
        work_file = work_dir / f"{skill['record_key']}.json"
        write_json(base_file, assessment)
        if write_assessments and not work_file.exists():
            shutil.copy2(base_file, work_file)
        elif write_assessments and work_file.exists():
            # Additive schema migration only: preserve all reviewer-entered data.
            # The security review was promoted to an explicit independent review
            # field in schema v1.0.0; legacy work records receive an UNASSESSED null.
            try:
                existing = json.loads(work_file.read_text(encoding="utf-8"))
                reviews = existing.setdefault("reviews", {})
                security = reviews.setdefault("security_review", {})
                security.setdefault("independent", None)
                security.setdefault("applicable", None)
                security.setdefault("reviewer_id", None)
                security.setdefault("status", "NOT_ASSESSED")
                security.setdefault("evidence_refs", [])
                security.setdefault("reviewed_at", None)
                for review_name in ("domain_review", "qa_review"):
                    reviews.setdefault(review_name, {}).setdefault("reviewed_at", None)
                    reviews.setdefault(review_name, {}).setdefault("reviewer_role", None)
                security.setdefault("reviewer_role", None)
                # Enrich existing control rows with their catalogued normative level;
                # retain every reviewer-entered status, rationale and evidence reference.
                for control in existing.get("controls", []):
                    spec = next((x for x in CONTROLS if x["id"] == control.get("control_id")), None)
                    if spec:
                        control.setdefault("normative_strength", spec["strength"])
                        control.setdefault("criterion_class", spec["class"])
                write_json(work_file, existing)
            except (OSError, json.JSONDecodeError, AttributeError) as exc:
                raise RuntimeError(f"Unable to safely migrate assessment record {work_file}: {exc}") from exc
        for c, control in zip(assessment["controls"], CONTROLS):
            rows.append({"skill_id":skill["skill_id"],"skill_name":skill["name"],"skill_version":skill["version"],
                         "inventory_class":skill["inventory_class"],"owner_role":skill.get("owner_role") or "",
                         "primary_archetype":skill["primary_archetype"],"skill_file":skill["skill_file"],
                         "control_id":control["id"],"control_title":control["title"],"standard_refs":";".join(control["refs"]),
                         "normative_strength":control["strength"],"applicability":c["applicability"],
                         "assessment_status":c["status"],"candidate_evidence_count":len(c["candidate_evidence_paths"]),
                         "candidate_evidence_paths":";".join(c["candidate_evidence_paths"]),"accepted_evidence_count":0})
    with MATRIX_FILE.open("w",encoding="utf-8-sig",newline="") as f:
        writer=csv.DictWriter(f,fieldnames=list(rows[0].keys())); writer.writeheader(); writer.writerows(rows)
    clause_rows = create_clause_control_matrix()
    create_summary(skills, rows, clause_rows)
    return {"skills":len(skills),"controls":len(CONTROLS),"matrix_rows":len(rows),"standard_clause_rows":len(clause_rows),"work_records_created":sum(1 for s in skills if not (work_dir/f"{s['record_key']}.json").exists()),"inventory":inventory}


def create_summary(skills: list[dict[str, Any]], rows: list[dict[str, Any]], clause_rows: list[dict[str, Any]]) -> None:
    by_class: dict[str,int]={}
    by_arch: dict[str,int]={}
    for s in skills:
        by_class[s["inventory_class"]]=by_class.get(s["inventory_class"],0)+1
        by_arch[s["primary_archetype"]]=by_arch.get(s["primary_archetype"],0)+1
    lines=["# جرد تقييم مطابقة المهارات مع SKL-STD-001 v1.2.0", "", "> هذا جرد آلي وسجلات خط أساس. لا يمثل أحكام مطابقة للمهارات.", "",
           f"- إجمالي ملفات المهارات: **{len(skills)}**", f"- ضوابط التقييم المجمعة: **{len(CONTROLS)}**", f"- صفوف المصفوفة: **{len(rows)}**",
           f"- حالة التقييم الأولية لكل المهارات: `NOT_ASSESSED`", "- معيار المرجع: `Published — Engineering Reference`", "", "## أنواع السجلات", "",
           "| النوع | العدد |", "|---|---:|"]
    for k,v in sorted(by_class.items()): lines.append(f"| `{k}` | {v} |")
    lines += ["", "## الأنماط الأساسية", "", "| النمط كما ورد في المصدر | العدد |", "|---|---:|"]
    for k,v in sorted(by_arch.items()): lines.append(f"| {k} | {v} |")
    lines += ["", "## قواعد تفسير الجرد", "", "1. ملفات المهارات العليا في `skills/` محفوظة كحزم توافق تاريخية، وتظل منفصلة عن المهارات الذرية في فهارس الأدوار.",
              "2. ملفات بوابات الجودة السبعة جرى تضمينها في الجرد بمعرّفات محلية واضحة، لا باعتبارها معرفات Runtime.",
              "3. وجود ملف أو مسار أو كلمة مفتاحية ينتج `candidate evidence` فقط، ولا يثبت أن المتطلب تحقق.",
              "4. يجب على المراجع تحديد `APPLICABLE` أو `NOT_APPLICABLE` أو `CONDITIONAL` مع سبب، ثم فحص الدليل الفعلي وإصداره وسياقه.",
              "5. لا يجوز إصدار `COMPLIANT` إلا بعد اكتمال الضوابط المنطبقة وبوابات G1–G4 وG6، وG5 عند انطباق التكامل، والمراجعات المستقلة.",
              "", "## ملفات العمل", "", "- `skill-inventory.json`: سجل الهوية والمسار والإصدار والنمط.",
              "- `catalog/controls.json`: الضوابط الـ47 ومراجعها المعيارية.",
              "- `baseline-assessments/`: نسخ خط أساس مولدة لا تُستخدم مباشرة للتحرير.",
              "- `assessments/`: سجلات عمل مستقلة قابلة للمراجعة؛ إعادة التهيئة لا تستبدل السجلات الموجودة.",
              "- `skill-control-matrix.csv`: صف لكل مهارة وضابط.",
              "- `standard-clause-control-matrix.csv`: تتبع عناوين وفقرات المعيار المرقمة إلى الضوابط مباشرة أو عبر القسم الأب؛ لا يمثل ذلك إثبات استيفاء.", ""]
    SUMMARY_FILE.write_text("\n".join(lines),encoding="utf-8")


def validate_assessment(record: dict[str, Any], catalog: dict[str, Any], root: Path = ROOT) -> list[str]:
    errors=[]
    if jsonschema is not None and ASSESSMENT_SCHEMA.is_file():
        schema = json.loads(ASSESSMENT_SCHEMA.read_text(encoding="utf-8"))
        schema_errors = list(jsonschema.Draft202012Validator(schema).iter_errors(record))
        errors.extend(f"ASSESSMENT_SCHEMA:{e.json_path}:{e.message}" for e in schema_errors)
    if record.get("standard",{}).get("id") != STANDARD_ID or record.get("standard",{}).get("version") != STANDARD_VERSION:
        errors.append("STANDARD_REFERENCE_MISMATCH")
    controls=record.get("controls")
    catalog_by_id = {c["id"]: c for c in catalog["controls"]}
    expected=set(catalog_by_id)
    found=[c.get("control_id") for c in controls or []]
    if set(found)!=expected or len(found)!=len(expected): errors.append("CONTROL_SET_MISMATCH")
    for c in controls or []:
        cid = c.get("control_id")
        spec = catalog_by_id.get(cid, {})
        if c.get("normative_strength", spec.get("strength")) != spec.get("strength"):
            errors.append(f"CONTROL_STRENGTH_MISMATCH:{cid}")
        if c.get("status") not in CONTROL_STATUSES: errors.append(f"INVALID_CONTROL_STATUS:{cid}")
        if c.get("applicability") not in APPLICABILITY: errors.append(f"INVALID_APPLICABILITY:{c.get('control_id')}")
        if c.get("status")=="NOT_APPLICABLE":
            if c.get("applicability")!="NOT_APPLICABLE" or not c.get("rationale") or not c.get("reviewer_id") or not c.get("reviewed_at"):
                errors.append(f"NA_WITHOUT_APPROVED_RATIONALE:{c.get('control_id')}")
        if c.get("status")=="COMPLIANT":
            if c.get("applicability")!="APPLICABLE": errors.append(f"COMPLIANT_NOT_APPLICABLE:{c.get('control_id')}")
            if not c.get("evidence_refs"): errors.append(f"COMPLIANT_WITHOUT_EVIDENCE:{c.get('control_id')}")
            if not c.get("reviewer_id") or not c.get("reviewed_at"): errors.append(f"COMPLIANT_WITHOUT_REVIEW:{c.get('control_id')}")
    evidence_map = {}
    for ev in record.get("evidence_register", []):
        eid = ev.get("evidence_id")
        if not eid or eid in evidence_map:
            errors.append(f"EVIDENCE_ID_MISSING_OR_DUPLICATE:{eid}")
            continue
        evidence_map[eid] = ev
        unknown_control_refs = set(ev.get("control_refs", [])) - expected
        if unknown_control_refs:
            errors.append(f"EVIDENCE_UNKNOWN_CONTROL_REFS:{eid}:{','.join(sorted(unknown_control_refs))}")
        if ev.get("verification_status") == "VERIFIED":
            rel = ev.get("path")
            digest = ev.get("sha256")
            reviewer = ev.get("verified_by")
            verified_at = ev.get("verified_at")
            if not rel or not digest or not reviewer or not verified_at:
                errors.append(f"VERIFIED_EVIDENCE_METADATA_INCOMPLETE:{eid}")
                continue
            resolved = (root / rel).resolve()
            try:
                resolved.relative_to(root.resolve())
            except ValueError:
                errors.append(f"EVIDENCE_PATH_ESCAPES_ROOT:{eid}")
                continue
            if not resolved.is_file():
                errors.append(f"VERIFIED_EVIDENCE_FILE_MISSING:{eid}")
            elif sha256(resolved) != digest:
                errors.append(f"VERIFIED_EVIDENCE_HASH_MISMATCH:{eid}")
    for c in controls or []:
        for ref in c.get("evidence_refs", []):
            ev = evidence_map.get(ref)
            if not ev or ev.get("verification_status") != "VERIFIED":
                errors.append(f"CONTROL_REFERENCES_UNVERIFIED_EVIDENCE:{c.get('control_id')}:{ref}")
            elif c.get("control_id") not in ev.get("control_refs", []):
                errors.append(f"EVIDENCE_CONTROL_SCOPE_MISMATCH:{c.get('control_id')}:{ref}")
    gates={g.get("gate_id"):g for g in record.get("gates",[])}
    for gid, gate in gates.items():
        for ref in gate.get("evidence_refs", []):
            ev = evidence_map.get(ref)
            if not ev or ev.get("verification_status") != "VERIFIED":
                errors.append(f"GATE_REFERENCES_UNVERIFIED_EVIDENCE:{gid}:{ref}")
    if set(gates)!=set(GATE_IDS): errors.append("GATE_SET_MISMATCH")
    for gid,g in gates.items():
        if g.get("status")=="PASS" and (g.get("applicability")!="APPLICABLE" or not g.get("evidence_refs") or not g.get("reviewer_id") or not g.get("reviewer_role") or not g.get("reviewed_at")):
            errors.append(f"GATE_PASS_WITHOUT_APPLICABILITY_EVIDENCE_OR_REVIEW:{gid}")
        if g.get("status") in {"PASS", "CONDITIONALLY_APPROVED"}:
            role = str(g.get("reviewer_role", "")).strip().upper().replace(" ", "_").replace("/", "_")
            allowed_roles = {
                "G1": {"SKILL_ARCHITECT", "DOMAIN_REVIEWER"},
                "G2": {"SKILL_ARCHITECT", "DOMAIN_REVIEWER"},
                "G3": {"SKILL_IMPLEMENTER", "SKILL_IMPLEMENTATION_OWNER"},
                "G4": {"QA_REVIEWER"},
                "G5": {"ECOSYSTEM_MAINTAINER", "OPERATIONS_OWNER"},
                "G6": {"RELEASE_APPROVER"},
            }
            if role not in allowed_roles.get(gid, set()):
                errors.append(f"GATE_REVIEWER_ROLE_NOT_AUTHORIZED:{gid}:{role or 'MISSING'}")
        if g.get("status")=="CONDITIONALLY_APPROVED" and (not g.get("evidence_refs") or not g.get("reviewer_id") or not g.get("reviewer_role") or not g.get("reviewed_at") or not record.get("conditions")):
            errors.append(f"GATE_CONDITIONAL_APPROVAL_INCOMPLETE:{gid}")
        if g.get("status")=="NOT_APPLICABLE" and (g.get("applicability")!="NOT_APPLICABLE" or not g.get("rationale") or not g.get("reviewer_id") or not g.get("reviewed_at")):
            errors.append(f"GATE_NA_WITHOUT_RATIONALE_OR_REVIEW:{gid}")
        if gid in {"G1","G2","G3","G4","G6"} and g.get("status")=="NOT_APPLICABLE":
            errors.append(f"MANDATORY_GATE_CANNOT_BE_NA:{gid}")
    # Review records may only cite verified evidence, just like control and gate records.
    reviews = record.get("reviews", {})
    for review_name in ("domain_review", "qa_review", "security_review"):
        review = reviews.get(review_name, {})
        for ref in review.get("evidence_refs", []):
            ev = evidence_map.get(ref)
            if not ev or ev.get("verification_status") != "VERIFIED":
                errors.append(f"REVIEW_REFERENCES_UNVERIFIED_EVIDENCE:{review_name}:{ref}")
        if review.get("status") == "PASS" and (not review.get("reviewer_id") or not review.get("reviewer_role") or not review.get("reviewed_at") or not review.get("evidence_refs")):
            errors.append(f"REVIEW_PASS_WITHOUT_EVIDENCE_OR_REVIEW_METADATA:{review_name}")
        expected_review_roles = {"domain_review": {"DOMAIN_REVIEWER"}, "qa_review": {"QA_REVIEWER"}, "security_review": {"SECURITY_PRIVACY_REVIEWER"}}
        if review.get("status") == "PASS":
            role = str(review.get("reviewer_role", "")).strip().upper().replace(" ", "_").replace("/", "_")
            if role not in expected_review_roles[review_name]:
                errors.append(f"REVIEWER_ROLE_NOT_AUTHORIZED:{review_name}:{role or 'MISSING'}")

    # Reconcile decision; candidate evidence never qualifies as accepted evidence.
    decision=derive_decision(record)
    stated=record.get("decision")
    if stated and stated.get("status")!=decision["status"]: errors.append("DECISION_STATUS_MISMATCH")
    if record.get("assessment_status") != decision["status"]: errors.append("ASSESSMENT_STATUS_MISMATCH")
    if decision["status"]=="CONDITIONALLY_COMPLIANT":
        approval = record.get("conditional_approval", {})
        if not record.get("conditions") or approval.get("approver_role") != "GOVERNANCE_OWNER" or not approval.get("approver_id") or not approval.get("approved_at") or not approval.get("expires_at"):
            errors.append("CONDITIONAL_COMPLIANCE_WITHOUT_SCOPED_GOVERNANCE_APPROVAL")
    reviews=record.get("reviews",{})
    security=reviews.get("security_review", {})
    if security.get("applicable") is True:
        if security.get("status") != "PASS" or not security.get("reviewer_id") or security.get("independent") is not True or not security.get("evidence_refs"):
            errors.append("APPLICABLE_SECURITY_REVIEW_NOT_PASSED_WITH_INDEPENDENT_EVIDENCE")
        if any(security.get("reviewer_id") == reviews.get(k, {}).get("reviewer_id") for k in ("domain_review", "qa_review")):
            errors.append("SECURITY_REVIEWER_NOT_INDEPENDENTLY_DISTINCT")
    elif security.get("applicable") is False and (not security.get("rationale") or not security.get("reviewer_id") or not security.get("reviewer_role") or not security.get("reviewed_at")):
        errors.append("SECURITY_REVIEW_NOT_APPLICABLE_WITHOUT_RATIONALE_OR_REVIEW_METADATA")
    if decision["status"]=="COMPLIANT":
        reviews=record.get("reviews",{})
        dr=reviews.get("domain_review",{}); qr=reviews.get("qa_review",{})
        if dr.get("status")!="PASS" or qr.get("status")!="PASS": errors.append("COMPLIANT_WITHOUT_DOMAIN_AND_QA_REVIEW")
        if not dr.get("reviewer_id") or not qr.get("reviewer_id") or dr.get("reviewer_id")==qr.get("reviewer_id"):
            errors.append("COMPLIANT_REVIEWERS_NOT_INDEPENDENTLY_DISTINCT")
        if dr.get("independent") is not True or qr.get("independent") is not True: errors.append("COMPLIANT_INDEPENDENCE_NOT_ATTESTED")
        for gid in ["G1","G2","G3","G4","G6"]:
            if gates.get(gid,{}).get("status")!="PASS": errors.append(f"COMPLIANT_REQUIRED_GATE_NOT_PASS:{gid}")
        g5=gates.get("G5",{})
        if g5.get("applicability")!="NOT_APPLICABLE" and g5.get("status")!="PASS": errors.append("COMPLIANT_G5_NOT_RESOLVED")
    return errors


def derive_decision(record: dict[str, Any]) -> dict[str, Any]:
    controls = record.get("controls", [])
    applicable = [c for c in controls if c.get("applicability") != "NOT_APPLICABLE"]
    if not applicable or all(c.get("status") == "NOT_ASSESSED" for c in applicable):
        return {"status": "NOT_ASSESSED", "reason": "No applicability adjudication and evidence-based control evaluation has been completed."}
    if any(c.get("status") == "BLOCKED" for c in applicable):
        return {"status": "NOT_ASSESSED", "reason": "One or more required checks are blocked; resolve the blocker before a conformance verdict."}

    mandatory_failures = [c for c in applicable if c.get("normative_strength", "MUST") == "MUST" and c.get("status") == "NON_COMPLIANT"]
    if mandatory_failures:
        return {"status": "NON_COMPLIANT", "reason": "At least one applicable MUST control has an evidenced unmet requirement."}
    should_deviations = [c for c in applicable if c.get("normative_strength") == "SHOULD" and c.get("status") in {"NON_COMPLIANT", "PARTIALLY_COMPLIANT"}]
    if should_deviations:
        return {"status": "PARTIALLY_COMPLIANT", "reason": "A SHOULD recommendation is not met; this is reported as a deviation, not a MUST violation."}
    if any(c.get("status") in {"PARTIALLY_COMPLIANT", "NOT_ASSESSED"} for c in applicable):
        return {"status": "PARTIALLY_COMPLIANT", "reason": "Some applicable controls are partially met or remain unassessed."}
    if any(c.get("status") != "COMPLIANT" for c in applicable):
        return {"status": "PARTIALLY_COMPLIANT", "reason": "One or more applicable controls have unresolved dispositions."}

    # Governance reviews are prerequisites for either full or conditional disposition.
    reviews = record.get("reviews", {})
    dr = reviews.get("domain_review", {})
    qr = reviews.get("qa_review", {})
    if (dr.get("status") != "PASS" or qr.get("status") != "PASS" or
        not dr.get("reviewer_id") or not qr.get("reviewer_id") or
        dr.get("reviewer_id") == qr.get("reviewer_id") or
        dr.get("independent") is not True or qr.get("independent") is not True or
        not dr.get("reviewed_at") or not qr.get("reviewed_at") or
        not dr.get("evidence_refs") or not qr.get("evidence_refs")):
        return {"status": "PARTIALLY_COMPLIANT", "reason": "Independent Domain and QA reviews with dated evidence are not fulfilled."}
    security = reviews.get("security_review", {})
    if security.get("applicable") is None:
        return {"status": "PARTIALLY_COMPLIANT", "reason": "Security and privacy review applicability has not been determined."}
    if security.get("applicable") is True and (
        security.get("status") != "PASS" or not security.get("reviewer_id") or
        security.get("independent") is not True or not security.get("evidence_refs") or
        not security.get("reviewed_at") or security.get("reviewer_id") in {dr.get("reviewer_id"), qr.get("reviewer_id")}
    ):
        return {"status": "PARTIALLY_COMPLIANT", "reason": "Applicable security and privacy review is not passed by an independent reviewer with evidence."}
    if security.get("applicable") is False and (not security.get("rationale") or not security.get("reviewer_id") or not security.get("reviewer_role") or not security.get("reviewed_at")):
        return {"status": "PARTIALLY_COMPLIANT", "reason": "Security review was marked not applicable without a rationale and reviewer attribution."}

    gates = {g.get("gate_id"): g for g in record.get("gates", [])}
    mandatory = ["G1", "G2", "G3", "G4", "G6"]
    if any(gates.get(g, {}).get("status") == "FAIL" for g in mandatory):
        return {"status": "NON_COMPLIANT", "reason": "At least one mandatory acceptance gate failed."}
    if any(gates.get(g, {}).get("status") == "BLOCKED" for g in mandatory):
        return {"status": "NOT_ASSESSED", "reason": "A mandatory acceptance gate is blocked."}

    conditional_gates = [g for g in gates.values() if g.get("status") == "CONDITIONALLY_APPROVED"]
    unresolved_mandatory = [g for g in mandatory if gates.get(g, {}).get("status") != "PASS"]
    g5 = gates.get("G5", {})
    g5_unresolved = g5.get("applicability") != "NOT_APPLICABLE" and g5.get("status") != "PASS"
    if unresolved_mandatory or g5_unresolved:
        approval = record.get("conditional_approval", {})
        if conditional_gates and record.get("conditions") and approval.get("approver_role") == "GOVERNANCE_OWNER" and approval.get("approver_id") and approval.get("approved_at") and approval.get("expires_at"):
            return {"status": "CONDITIONALLY_COMPLIANT", "reason": "A scoped, time-limited governance-approved conditional disposition is recorded; it is not full compliance."}
        return {"status": "PARTIALLY_COMPLIANT", "reason": "One or more required gates are unresolved or conditionally approved."}
    return {"status": "COMPLIANT", "reason": "All applicable controls, mandatory gates and independent reviews are evidenced."}


def cmd_validate() -> int:
    catalog=json.loads(CONTROL_FILE.read_text(encoding="utf-8")); inventory=json.loads(INVENTORY_FILE.read_text(encoding="utf-8"))
    errors=[]; seen=set(); seen_keys=set(); assessed=0
    if jsonschema is not None:
        for schema_name in ("skill-inventory.schema.json", "skill-assessment.schema.json", "evidence-record.schema.json"):
            schema_path = ROOT / "conformance/schemas" / schema_name
            schema_doc = json.loads(schema_path.read_text(encoding="utf-8"))
            try: jsonschema.Draft202012Validator.check_schema(schema_doc)
            except jsonschema.SchemaError as exc: errors.append(f"INVALID_CONFORMANCE_SCHEMA:{schema_name}:{exc.message}")
        inv_schema = json.loads((ROOT/"conformance/schemas/skill-inventory.schema.json").read_text(encoding="utf-8"))
        errors.extend(f"INVENTORY_SCHEMA:{e.json_path}:{e.message}" for e in jsonschema.Draft202012Validator(inv_schema).iter_errors(inventory))
    if inventory.get("skill_count") != len(inventory.get("skills", [])):
        errors.append("INVENTORY_SKILL_COUNT_MISMATCH")
    for skill in inventory["skills"]:
        key=skill["record_key"]
        if skill["skill_id"] in seen: errors.append(f"DUPLICATE_SKILL_ID:{skill['skill_id']}")
        seen.add(skill["skill_id"])
        if key in seen_keys: errors.append(f"DUPLICATE_RECORD_KEY:{key}")
        seen_keys.add(key)
        source = (ROOT / skill["skill_file"]).resolve()
        try: source.relative_to(ROOT.resolve())
        except ValueError: errors.append(f"SKILL_SOURCE_ESCAPES_ROOT:{skill['skill_id']}"); continue
        if not source.is_file(): errors.append(f"MISSING_SKILL_SOURCE:{skill['skill_id']}")
        elif sha256(source) != skill.get("skill_sha256"):
            errors.append(f"SKILL_SOURCE_HASH_DRIFT:{skill['skill_id']}")
        if not re.fullmatch(r"[0-9]+\.[0-9]+\.[0-9]+", str(skill.get("version", ""))):
            errors.append(f"INVALID_SKILL_VERSION:{skill['skill_id']}")
        baseline_path = ROOT/"conformance/baseline-assessments"/f"{key}.json"
        if not baseline_path.is_file(): errors.append(f"MISSING_BASELINE_ASSESSMENT:{skill['skill_id']}")
        else:
            baseline = json.loads(baseline_path.read_text(encoding="utf-8"))
            if baseline.get("skill_id") != skill["skill_id"] or baseline.get("assessment_status") != "NOT_ASSESSED":
                errors.append(f"BASELINE_IDENTITY_OR_STATUS_INVALID:{skill['skill_id']}")
        p=ROOT/"conformance/assessments"/f"{key}.json"
        if not p.is_file(): errors.append(f"MISSING_ASSESSMENT:{skill['skill_id']}"); continue
        record=json.loads(p.read_text(encoding="utf-8")); assessed+=1
        if record.get("skill_id") != skill["skill_id"] or record.get("skill_version") != skill["version"] or record.get("skill_file") != skill["skill_file"]:
            errors.append(f"ASSESSMENT_INVENTORY_IDENTITY_MISMATCH:{skill['skill_id']}")
        errors.extend(f"{skill['skill_id']}:{x}" for x in validate_assessment(record,catalog))
    if catalog.get("standard_sha256") != sha256(STANDARD_FILE):
        errors.append("STANDARD_SOURCE_HASH_MISMATCH")
    try:
        with CLAUSE_MATRIX_FILE.open(encoding="utf-8-sig", newline="") as stream:
            clause_rows = list(csv.DictReader(stream))
        if not clause_rows: errors.append("EMPTY_STANDARD_CLAUSE_MATRIX")
        if any(row.get("mapping_type") == "UNMAPPED" for row in clause_rows):
            errors.append("UNMAPPED_STANDARD_CLAUSE")
    except OSError:
        clause_rows = []
        errors.append("MISSING_STANDARD_CLAUSE_MATRIX")
    expected_rows=len(inventory["skills"])*catalog["control_count"]
    with MATRIX_FILE.open(encoding="utf-8-sig",newline="") as f: actual_rows=sum(1 for _ in csv.DictReader(f))
    if actual_rows!=expected_rows: errors.append(f"MATRIX_ROW_COUNT:{actual_rows}!={expected_rows}")
    print(json.dumps({"skills":len(inventory["skills"]),"assessment_records":assessed,"controls_per_skill":catalog["control_count"],"matrix_rows":actual_rows,"standard_clause_rows":len(clause_rows),"unique_skill_ids":len(seen),"errors":errors,"status":"PASS" if not errors else "FAIL"},ensure_ascii=False,indent=2))
    return 0 if not errors else 1


def cmd_report() -> int:
    inventory=json.loads(INVENTORY_FILE.read_text(encoding="utf-8")); catalog=json.loads(CONTROL_FILE.read_text(encoding="utf-8"))
    statuses={}; types={}; missing=[]
    for skill in inventory["skills"]:
        key=skill["record_key"]; p=ROOT/"conformance/assessments"/f"{key}.json"
        if not p.exists(): missing.append(skill["skill_id"]); continue
        rec=json.loads(p.read_text(encoding="utf-8")); s=derive_decision(rec)["status"]
        statuses[s]=statuses.get(s,0)+1; types[skill["inventory_class"]]=types.get(skill["inventory_class"],0)+1
    clause_rows = list(csv.DictReader(CLAUSE_MATRIX_FILE.open(encoding="utf-8-sig", newline="")))
    report={"standard":f"{STANDARD_ID} v{STANDARD_VERSION}","skills":len(inventory["skills"]),"controls_per_skill":catalog["control_count"],"assessment_rows":len(inventory["skills"])*catalog["control_count"],"standard_clause_rows":len(clause_rows),"unmapped_standard_clauses":sum(1 for x in clause_rows if x["mapping_type"] == "UNMAPPED"),"decision_status_counts":statuses,"inventory_classes":types,"missing_records":missing,"important_limit":"Inventory and candidate evidence do not constitute conformance assessment. Final decisions require reviewer-approved applicability, verified evidence, gates and independent reviews."}
    print(json.dumps(report,ensure_ascii=False,indent=2)); return 0


def cmd_adjudicate(skill_id: str) -> int:
    inventory=json.loads(INVENTORY_FILE.read_text(encoding="utf-8")); skill=next((x for x in inventory["skills"] if x["skill_id"]==skill_id),None)
    if not skill: print(f"Unknown skill_id: {skill_id}",file=sys.stderr); return 2
    p=ROOT/"conformance/assessments"/f"{skill['record_key']}.json"
    record=json.loads(p.read_text(encoding="utf-8")); result=derive_decision(record); record["assessment_status"]=result["status"]; record["decision"]={**result,"evaluated_at":datetime.now(timezone.utc).isoformat()}
    errors=validate_assessment(record,json.loads(CONTROL_FILE.read_text(encoding="utf-8")))
    if errors:
        print(json.dumps({"decision":result,"validation_errors":errors},ensure_ascii=False,indent=2)); return 1
    write_json(p,record); print(json.dumps(result,ensure_ascii=False,indent=2)); return 0


def main() -> int:
    parser=argparse.ArgumentParser(description=__doc__); sub=parser.add_subparsers(dest="command",required=True)
    sub.add_parser("generate",help="Regenerate inventory and baseline; preserve existing work assessments")
    sub.add_parser("validate",help="Validate inventory and all work assessment records")
    sub.add_parser("report",help="Report current assessment disposition counts")
    a=sub.add_parser("adjudicate",help="Derive and validate the current decision for a skill record"); a.add_argument("--skill-id",required=True)
    args=parser.parse_args()
    try:
        if args.command=="generate":
            result=generate_inventory(True); print(json.dumps({"skills":result["skills"],"controls":result["controls"],"matrix_rows":result["matrix_rows"],"message":"Existing work assessment records were preserved; only missing records were initialized."},ensure_ascii=False,indent=2)); return 0
        if args.command=="validate": return cmd_validate()
        if args.command=="report": return cmd_report()
        if args.command=="adjudicate": return cmd_adjudicate(args.skill_id)
    except Exception as exc:
        print(f"conformance error: {exc}",file=sys.stderr); return 2
    return 2

if __name__=="__main__": raise SystemExit(main())
