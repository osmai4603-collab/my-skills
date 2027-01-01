# خطة التقييم والمعايرة (`Skill Evaluation Plan`)

```yaml
evaluation_plan:
  evaluation_id: "EVAL-EPE-5.0.0"
  skill_id: "execution-plan-engineering"
  skill_version: "5.0.0"
  purpose: >-
    قياس سلامة بنية الحزمة، دقة فصل Runtime عن Development، صحة العقود،
    وموثوقية التخطيط والتتبع دون خلط المحاكاة المحلية بالتأهيل المستقل.
  benchmark_suite: "PE/ES/INT Role Simulation + Separation Tests"
  benchmark_version: "5.0.0"
  sample_size: 70
  reference_outputs_or_rubric: "validation/skill-validation-suite.md + development/tests/test_separation.py"
  metrics:
    - "classification_completeness_rate"
    - "runtime_completeness_rate"
    - "leakage_scan_findings_count"
    - "contract_schema_pass_rate"
    - "role_simulation_pass_rate"
  acceptance_thresholds:
    classification_completeness_rate: 1.0
    runtime_completeness_rate: 1.0
    leakage_scan_findings_count: 0
    contract_schema_pass_rate: 1.0
    role_simulation_pass_rate: 1.0
  critical_capabilities:
    - "No requirements lost during decomposition"
    - "Unknown/unclassified files fail runtime build"
    - "No forbidden development/fixture/secret assets in runtime archive"
    - "execution_authorized remains false in planning/handoff artifacts"
  human_review_cases:
    - "Independent host qualification (Q4)"
    - "High/Critical risk plans"
    - "Formal release approval (G6 / SEP-G8)"
  profile_coverage:
    - "local_simulation (covered by unit/simulation tools)"
    - "host_verified (NOT_ASSESSED — requires independent host run)"
  negative_and_adversarial_cases:
    - "Unclassified file added to source fails runtime build"
    - "Missing RUNTIME_REQUIRED file fails runtime build"
    - "Forbidden secret/fixture/gold-standard marker fails leakage scan"
    - "Embedded approval decision in Verification Record 2.0.0 rejected"
  tools_and_model_versions:
    - "python3 + jsonschema>=4.18,<5 + PyYAML"
  known_biases_and_limitations:
    - "Local role simulation does not substitute for multi-agent host qualification (Q4)."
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
| `BEHAVIORALLY_EVALUATED` | محاكاة أدوار محلية فقط (`ROLE_SIMULATION+TOOL_VERIFICATION`) | لا تعادل `Q4` |
| `BEHAVIORALLY_QUALIFIED` | `NOT_ASSESSED` | يتطلب حملة مستقلة وEvaluation Vault معزول |
| `HOST_QUALIFIED` | `NOT_ASSESSED` | لم تُختبر على مضيفين خارجيين |
| `RELEASE_APPROVED` | `PENDING` | يتطلب قرار Release Approver |
