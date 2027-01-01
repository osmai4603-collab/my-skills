# خطة التقييم والمعايرة (`Skill Evaluation Plan`)

```yaml
evaluation_plan:
  evaluation_id: "EVAL-ES-5.0.0"
  skill_id: "execution-safety"
  skill_version: "5.0.0"
  purpose: >-
    قياس سلامة بنية الحزمة، دقة فصل Runtime عن Development، صحة عقود التنفيذ
    وضمان السلامة، وموثوقية ضوابط الحماية دون خلط الاختبارات المحلية بالتأهيل المستقل.
  benchmark_suite: "Execution Safety Contract + Separation Tests"
  benchmark_version: "5.0.0"
  sample_size: 0
  reference_outputs_or_rubric: "development/tests/test_separation.py + validation/*.py"
  metrics:
    - "classification_completeness_rate"
    - "runtime_completeness_rate"
    - "leakage_scan_findings_count"
    - "contract_schema_pass_rate"
  acceptance_thresholds:
    classification_completeness_rate: 1.0
    runtime_completeness_rate: 1.0
    leakage_scan_findings_count: 0
    contract_schema_pass_rate: 1.0
  critical_capabilities:
    - "Unknown/unclassified files fail runtime build"
    - "No forbidden development/fixture/secret assets in runtime archive"
    - "execution_authorized and authority_expansion_permitted remain false in intake/handoff"
    - "HIGH assurance denied without OS/host write audit and external keys"
  human_review_cases:
    - "Independent host qualification (Q4)"
    - "Destructive/irreversible or production-impacting actions"
    - "Formal release approval (G6 / SEP-G8)"
  profile_coverage:
    - "local_simulation (covered by separation/schema checks)"
    - "host_verified (NOT_ASSESSED — requires independent host run)"
  negative_and_adversarial_cases:
    - "Unclassified file added to source fails runtime build"
    - "Missing RUNTIME_REQUIRED file fails runtime build"
    - "Forbidden secret/fixture/gold-standard marker fails leakage scan"
  tools_and_model_versions:
    - "python3 + jsonschema>=4.18,<5 + PyYAML"
  known_biases_and_limitations:
    - "This standalone package does not include the multi-skill behavioral qualification runner."
    - "Pattern-based leakage scanning may produce false positives on documentation examples and false negatives on obfuscated/encoded data."
    - "No confidential Gold Standard Evaluation Vault is currently provisioned in this repository."
  regression_baseline: "v5.0.0 pre-separation baseline"
  evaluator: "PENDING — Independent Evaluator Required for Q4"
  approval_status: "Draft"
```

## فصل حالات التأهيل عن حالات البناء

| المجال | الحالة الحالية | ملاحظة |
|---|---|---|
| `SOURCE_VALIDATED` | يُثبت بتشغيل اختبارات البنية والتصنيف | محلي |
| `RUNTIME_BUILT` | يُثبت بـ `development/build/build_runtime.py` | محلي |
| `RUNTIME_VALIDATED` | يُثبت بـ `development/validation/validate_runtime.py` | محلي |
| `BEHAVIORALLY_EVALUATED` | `NOT_ASSESSED` | مشغّل المحاكاة خارج الحزمة المستقلة |
| `BEHAVIORALLY_QUALIFIED` | `NOT_ASSESSED` | يتطلب حملة مستقلة وEvaluation Vault معزول |
| `HOST_QUALIFIED` | `NOT_ASSESSED` | لم تُختبر على مضيفين خارجيين |
| `RELEASE_APPROVED` | `PENDING` | يتطلب قرار Release Approver |
