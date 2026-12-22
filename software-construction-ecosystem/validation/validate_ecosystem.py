#!/usr/bin/env python3
"""Validate the Software Construction Skills Ecosystem package.

This checks package presence, required v1.2.0 skill sections, local Markdown links,
JSON Schema Draft 2020-12 meta-schemas, positive examples, and selected negative cases.
It does not execute the skills on a real project or establish operational approval.
"""
from pathlib import Path
import json
import re
import sys

try:
    import jsonschema
except Exception:
    jsonschema = None

ROOT = Path(__file__).resolve().parents[1]
errors: list[str] = []

required_files = [
    'README.md',
    'standards/SKL-STD-001-v1.0.0_REFERENCE.md',
    'standards/SKL-STD-001-v1.1.0.md',
    'standards/SKL-STD-001-v1.2.0.md',
    'standards/FRONTEND_SKILL_DEVELOPMENT_STANDARD_v1.0.0_REFERENCE.md',
    'architecture/SOFTWARE_CONSTRUCTION_SKILLS_ARCHITECTURE.md',
    'architecture/SKILL_OWNERSHIP_AND_BOUNDARY_MATRIX.md',
    'architecture/ARCHITECTURE_DECISIONS.md',
    'contracts/CONTRACTS_OVERVIEW.md',
    'contracts/CONTRACT_VALIDATION_TESTS.md',
    'orchestration/CONSTRUCTION_LIFECYCLE.md',
    'orchestration/SOFTWARE_CONSTRUCTION_ORCHESTRATOR_SPEC.md',
    'integration/software-levels/QUALITY_GATES_INTEGRATION.md',
    'roadmap/IMPLEMENTATION_ROADMAP.md',
    'docs/IMPLEMENTATION_STATUS.md',
]
for rel in required_files:
    if not (ROOT / rel).is_file():
        errors.append(f'MISSING_REQUIRED: {rel}')

pilot_skills = [
    'system-requirements-engineer',
    'domain-modeling-engineer',
    'solution-architecture-engineer',
]
pilot_files = [
    'SKILL.md', 'README.md', 'VERSION', 'CHANGELOG.md',
    'references/rules-catalog.md', 'references/workflow-details.md',
    'templates/output-template.md', 'tests/acceptance-scenarios.md',
]
new_skills = [
    'data-architecture-engineer',
    'api-integration-contract-engineer',
    'backend-construction-engineer',
    'frontend-construction-engineer',
    'ux-ui-design-engineer',
    'system-integration-engineer',
    'quality-engineering',
    'security-engineering',
    'platform-delivery-engineering',
    'observability-operations-engineering',
]
new_files = [
    'SKILL.md', 'README.md', 'VERSION', 'CHANGELOG.md',
    'references/rules-catalog.md',
    'references/execution-workflow.md',
    'references/context-profiles.md',
    'references/source-register.md',
    'references/ownership-boundaries.md',
    'references/reference-loading-lifecycle.md',
    'security/threat-and-permission-model.md',
    'templates/output-template.md',
    'tests/acceptance-tests.md',
    'evaluations/evaluation-plan.md',
]
required_skill_sections = [
    'Skill Identity', 'When to Use', 'When Not to Use',
    'Primary Responsibility, Scope & Ownership',
    'Supported Context Profiles', 'Execution Workflow',
    'Rules & Decision Source of Truth', 'Reference Loading Policy',
    'Tool & Permission Policy', 'Change & Recovery Policy',
    'Evidence & Verification Rules', 'Output Contracts',
    'Validation & Completion', 'Ownership & Handoff',
    'Evaluation & Calibration', 'Operational Signals', 'Limitations',
]
for skill_id in pilot_skills:
    base = ROOT / 'skills' / skill_id
    for rel in pilot_files:
        if not (base / rel).is_file():
            errors.append(f'MISSING_PILOT_SKILL_FILE: {skill_id}/{rel}')

# System Requirements Engineer was upgraded from the foundational pilot baseline.
sre = ROOT / 'skills' / 'system-requirements-engineer'
sre_files = [
    'SKILL.md', 'README.md', 'VERSION', 'CHANGELOG.md',
    'references/domain-model.md', 'references/rules-catalog.md',
    'references/workflow-details.md', 'references/execution-workflow.md',
    'references/ownership-boundaries.md', 'references/context-profiles.md',
    'references/evidence-standard.md', 'references/prioritization-model.md',
    'references/change-management.md', 'references/reference-loading-lifecycle.md',
    'references/source-register.md', 'references/operational-signals.md',
    'security/threat-and-permission-model.md',
    'templates/output-template.md', 'templates/change-request-template.md',
    'tests/acceptance-scenarios.md', 'tests/expected-outputs.md',
    'evaluations/evaluation-plan.md', 'evaluations/scoring-rubric.md',
    'evaluations/evaluation-results-v0.2.0.md',
    'docs/architecture.md', 'docs/scope-and-limitations.md',
]
for rel in sre_files:
    if not (sre / rel).is_file():
        errors.append(f'MISSING_SRE_V0_2_FILE: {rel}')
sre_entry = sre / 'SKILL.md'
if sre_entry.is_file():
    sre_text = sre_entry.read_text(encoding='utf-8')
    for marker in required_skill_sections:
        if isinstance(marker, tuple):
            if not any(m in sre_text for m in marker):
                errors.append(f'MISSING_SRE_V1_2_SECTION: {marker[0]}')
        elif marker not in sre_text:
            errors.append(f'MISSING_SRE_V1_2_SECTION: {marker}')
    for marker in ['SKL-STD-001 v1.2.0', 'Draft — Not Approved', 'NOT ASSESSED', 'Do not issue a QG gate verdict.', 'Requirement@2.0.0', 'RequirementsBaseline@1.0.0']:
        if marker not in sre_text:
            errors.append(f'MISSING_SRE_V1_2_MARKER: {marker}')

for slug in new_skills:
    base = ROOT / 'skills' / slug
    for rel in new_files:
        if not (base / rel).is_file():
            errors.append(f'MISSING_NEW_SKILL_FILE: {slug}/{rel}')
    entry = base / 'SKILL.md'
    if entry.is_file():
        content = entry.read_text(encoding='utf-8')
        for marker in required_skill_sections:
            if isinstance(marker, tuple):
                if not any(m in content for m in marker):
                    errors.append(f'MISSING_V1_2_SKILL_SECTION: {slug}: {marker[0]}')
            elif marker not in content:
                errors.append(f'MISSING_V1_2_SKILL_SECTION: {slug}: {marker}')
        for marker in ['SKL-STD-001 v1.2.0', 'Draft — Not Approved', 'ChangeSet v1.1.0', 'NOT ASSESSED']:
            if marker not in content:
                errors.append(f'MISSING_V1_2_SKILL_MARKER: {slug}: {marker}')
        if 'Do not issue a QG gate verdict.' not in content:
            errors.append(f'MISSING_AUDIT_INDEPENDENCE_BOUNDARY: {slug}')

# Validate the separate Orchestrator skill package (not counted as a specialist skill).
orchestrator = ROOT / 'skills' / 'software-construction-orchestrator'
orchestrator_files = [
    'SKILL.md', 'README.md', 'VERSION', 'CHANGELOG.md',
    'references/rules-catalog.md', 'references/execution-workflow.md',
    'references/orchestration-model.md', 'references/context-profiles.md',
    'references/source-register.md', 'references/ownership-boundaries.md',
    'references/reference-loading-lifecycle.md', 'references/failure-recovery.md',
    'security/threat-and-permission-model.md', 'templates/orchestration-plan.md',
    'templates/completion-report.md', 'tests/acceptance-tests.md',
    'evaluations/evaluation-plan.md', 'tools/validate_orchestration_plan.py',
]
for rel in orchestrator_files:
    if not (orchestrator / rel).is_file():
        errors.append(f'MISSING_ORCHESTRATOR_FILE: {rel}')
orch_entry = orchestrator / 'SKILL.md'
if orch_entry.is_file():
    orch_content = orch_entry.read_text(encoding='utf-8')
    for marker in required_skill_sections:
        if marker not in orch_content:
            errors.append(f'MISSING_ORCHESTRATOR_SECTION: {marker}')
    for marker in ['SKL-STD-001 v1.2.0', 'Draft — Not Approved', 'ChangeSet v1.1.0', 'NOT ASSESSED', 'Do not issue a QG gate verdict.']:
        if marker not in orch_content:
            errors.append(f'MISSING_ORCHESTRATOR_MARKER: {marker}')

# Verify upgraded SRE registry entry remains disabled until independent capability approval.
registry_path = ROOT / 'orchestrator-runtime' / 'config' / 'skill-registry.json'
if registry_path.is_file():
    try:
        registry_data = json.loads(registry_path.read_text(encoding='utf-8'))
        registry_entries = registry_data.get('skills', [])
        expected_registry_slugs = set(pilot_skills + new_skills)
        actual_registry_slugs = set()
        for item in registry_entries:
            skill_id = item.get('skill_id', '')
            prefix = 'software-construction.'
            if not skill_id.startswith(prefix):
                errors.append(f'RUNTIME_SKILL_ID_NOT_CANONICAL: {skill_id}')
                continue
            slug = skill_id[len(prefix):]
            actual_registry_slugs.add(slug)
            version_file = ROOT / 'skills' / slug / 'VERSION'
            if not version_file.is_file():
                errors.append(f'RUNTIME_SKILL_PACKAGE_MISSING: {skill_id}')
                continue
            package_version = version_file.read_text(encoding='utf-8').strip()
            if item.get('skill_version') != package_version:
                errors.append(
                    f'RUNTIME_SKILL_VERSION_MISMATCH: {skill_id}: '
                    f'registry={item.get("skill_version")} package={package_version}'
                )
            if item.get('enabled') is not False or item.get('status') != 'draft' or item.get('capability_status') != 'not_assessed':
                errors.append(f'UNASSESSED_SKILL_MUST_REMAIN_DISABLED: {skill_id}')
        if actual_registry_slugs != expected_registry_slugs:
            errors.append(
                'RUNTIME_REGISTRY_BASELINE_MISMATCH: '
                f'missing={sorted(expected_registry_slugs - actual_registry_slugs)} '
                f'unexpected={sorted(actual_registry_slugs - expected_registry_slugs)}'
            )
        sre_entries = [x for x in registry_entries if x.get('skill_id') == 'software-construction.system-requirements-engineer']
        if len(sre_entries) != 1:
            errors.append('SRE_REGISTRY_ENTRY_COUNT_INVALID')
        else:
            item = sre_entries[0]
            if item.get('skill_version') != '0.2.0' or item.get('status') != 'draft' or item.get('capability_status') != 'not_assessed' or item.get('enabled') is not False or item.get('endpoint') != '':
                errors.append('SRE_REGISTRY_STATE_INVALID')
    except Exception as exc:
        errors.append(f'SRE_REGISTRY_JSON_INVALID: {exc}')

# Parse JSON files and meta-validate all JSON Schemas.
schemas: dict[str, dict] = {}
json_files = list(ROOT.rglob('*.json'))
for path in json_files:
    try:
        data = json.loads(path.read_text(encoding='utf-8'))
        if path.name.endswith('.schema.json'):
            if data.get('$schema') != 'https://json-schema.org/draft/2020-12/schema':
                errors.append(f'BAD_SCHEMA_DRAFT: {path.relative_to(ROOT)}')
            schemas[path.name[:-len('.schema.json')]] = data
            if jsonschema:
                jsonschema.Draft202012Validator.check_schema(data)
    except Exception as exc:
        errors.append(f'INVALID_JSON: {path.relative_to(ROOT)}: {exc}')

# Every positive example must resolve to and pass its matching schema.
validated_examples = 0
if jsonschema:
    example_dir = ROOT / 'contracts' / 'examples'
    for example in sorted(example_dir.glob('*.example.json')):
        key = example.name[:-len('.example.json')]
        schema_obj = schemas.get(key)
        if schema_obj is None:
            for k in sorted(schemas.keys(), key=len, reverse=True):
                if example.name.startswith(k + '-') or example.name.startswith(k + '.'):
                    schema_obj = schemas.get(k)
                    key = k
                    break
        if schema_obj is None:
            errors.append(f'MISSING_SCHEMA_FOR_EXAMPLE: {example.name}')
            continue
        try:
            jsonschema.Draft202012Validator(schema_obj).validate(
                json.loads(example.read_text(encoding='utf-8'))
            )
            validated_examples += 1
        except Exception as exc:
            errors.append(f'EXAMPLE_SCHEMA_INVALID: {example.name}: {exc}')

    # Validate the executable evaluation scenario catalog (specification only; not evidence of execution).
    gold_schema_path = ROOT / 'evaluations' / 'gold-datasets' / 'cases.schema.json'
    gold_cases_path = ROOT / 'evaluations' / 'gold-datasets' / 'cases.json'
    if gold_schema_path.is_file() and gold_cases_path.is_file():
        try:
            gold_schema = json.loads(gold_schema_path.read_text(encoding='utf-8'))
            jsonschema.Draft202012Validator.check_schema(gold_schema)
            jsonschema.Draft202012Validator(gold_schema).validate(json.loads(gold_cases_path.read_text(encoding='utf-8')))
        except Exception as exc:
            errors.append(f'GOLD_DATASET_INVALID: {exc}')
    else:
        errors.append('GOLD_DATASET_SCHEMA_OR_CASES_MISSING')

    # Validate Orchestrator-local contracts and examples.
    orch_schema_dir = ROOT / 'skills' / 'software-construction-orchestrator' / 'contracts' / 'schemas'
    orch_example_dir = ROOT / 'skills' / 'software-construction-orchestrator' / 'contracts' / 'examples'
    for schema_path in sorted(orch_schema_dir.glob('*.schema.json')):
        schema_obj = json.loads(schema_path.read_text(encoding='utf-8'))
        example_path = orch_example_dir / (schema_path.name[:-len('.schema.json')] + '.example.json')
        if not example_path.is_file():
            errors.append(f'ORCHESTRATOR_EXAMPLE_MISSING: {schema_path.name}')
            continue
        try:
            jsonschema.Draft202012Validator(schema_obj).validate(json.loads(example_path.read_text(encoding='utf-8')))
            validated_examples += 1
        except Exception as exc:
            errors.append(f'ORCHESTRATOR_EXAMPLE_INVALID: {example_path.name}: {exc}')

    negative_tests_passed = 0
    orch_schemas = {p.name[:-len('.schema.json')]: json.loads(p.read_text(encoding='utf-8')) for p in orch_schema_dir.glob('*.schema.json')}
    orch_plan = json.loads((orch_example_dir/'orchestration-plan.example.json').read_text(encoding='utf-8'))
    bad_plan = dict(orch_plan); bad_plan['execution_mode'] = 'autonomous_unrestricted'
    try:
        jsonschema.Draft202012Validator(orch_schemas['orchestration-plan']).validate(bad_plan)
        errors.append('ORCHESTRATOR_NEGATIVE_ACCEPTED: invalid execution mode')
    except jsonschema.ValidationError:
        negative_tests_passed += 1
    orch_run = json.loads((orch_example_dir/'workflow-run.example.json').read_text(encoding='utf-8'))
    bad_run = dict(orch_run); bad_run['status'] = 'done'
    try:
        jsonschema.Draft202012Validator(orch_schemas['workflow-run']).validate(bad_run)
        errors.append('ORCHESTRATOR_NEGATIVE_ACCEPTED: invalid workflow status')
    except jsonschema.ValidationError:
        negative_tests_passed += 1
    registry = json.loads((orch_example_dir/'skill-registry-entry.example.json').read_text(encoding='utf-8'))
    bad_registry = dict(registry); bad_registry['primary_archetype'] = 'Universal Agent'
    try:
        jsonschema.Draft202012Validator(orch_schemas['skill-registry-entry']).validate(bad_registry)
        errors.append('ORCHESTRATOR_NEGATIVE_ACCEPTED: invalid registry archetype')
    except jsonschema.ValidationError:
        negative_tests_passed += 1

    def invalid_case(key, instance, label):
        try:
            jsonschema.Draft202012Validator(schemas[key]).validate(instance)
            errors.append(f'NEGATIVE_TEST_ACCEPTED_INVALID: {label}')
            return False
        except jsonschema.ValidationError:
            return True
        except KeyError:
            errors.append(f'NEGATIVE_TEST_SCHEMA_MISSING: {key}')
            return False

    negative_cases = [
        ('requirement', {'contract_version':'1.0.0','kind':'functional','title':'x','statement':'x','priority':'high','status':'proposed','source_refs':[],'acceptance_criteria':[]}, 'legacy requirement'),
        ('change-set', {'contract_version':'1.0.0','change_id':'CHG-X-1','project_id':'P-1','source_skill':'skill','status':'planned','changes':[{'target':'x','action':'unknown','purpose':'x'}],'linked_requirement_ids':[]}, 'legacy change-set action'),
        ('validation-result', {'contract_version':'1.0.0','validation_id':'VAL-X-1','subject_ref':'x','validation_type':'build','status':'passed','expected':'ok','actual':'ok','limitations':[]}, 'validation result'),
        ('handoff', {'contract_version':'1.0.0','handoff_id':'HOF-X-1','source_skill':'a','status':'requested','reason':'x','artifact_refs':[],'open_items':[]}, 'handoff'),
    ]
    for key, instance, label in negative_cases:
        if invalid_case(key, instance, label):
            negative_tests_passed += 1

    # System Requirements Engineer v2 contract guardrails.
    req_v2 = json.loads((ROOT/'contracts/examples/requirement-v2.example.json').read_text(encoding='utf-8'))
    bad_req_v2 = dict(req_v2); bad_req_v2['source_refs'] = []
    if invalid_case('requirement-v2', bad_req_v2, 'Requirement v2 without source references'):
        negative_tests_passed += 1
    bad_req_v2b = dict(req_v2); bad_req_v2b['acceptance_criteria'] = []
    if invalid_case('requirement-v2', bad_req_v2b, 'Requirement v2 without acceptance criteria'):
        negative_tests_passed += 1
    bad_req_v2c = dict(req_v2); bad_req_v2c['status'] = 'approved'
    if invalid_case('requirement-v2', bad_req_v2c, 'approved Requirement v2 without approval evidence'):
        negative_tests_passed += 1
    bad_req_v2d = dict(req_v2); bad_req_v2d['kind'] = 'non_functional'
    if invalid_case('requirement-v2', bad_req_v2d, 'non-functional Requirement v2 without quality target'):
        negative_tests_passed += 1
    bad_req_v2e = dict(req_v2); bad_req_v2e['priority'] = 'critical'
    if invalid_case('requirement-v2', bad_req_v2e, 'critical priority without authorized decision'):
        negative_tests_passed += 1

    baseline_v1 = json.loads((ROOT/'contracts/examples/requirements-baseline.example.json').read_text(encoding='utf-8'))
    bad_baseline = dict(baseline_v1); bad_baseline['status'] = 'approved'
    if invalid_case('requirements-baseline', bad_baseline, 'approved RequirementsBaseline without approval evidence'):
        negative_tests_passed += 1

    # v1.2.0-specific semantic guardrails expressed at the schema boundary.
    impl = json.loads((ROOT/'contracts/examples/implementation-artifact.example.json').read_text(encoding='utf-8'))
    bad_impl = dict(impl)
    bad_impl.pop('verification_status', None)
    if invalid_case('implementation-artifact', bad_impl, 'implementation artifact without verification status'):
        negative_tests_passed += 1

    bad_impl2 = dict(impl)
    bad_impl2['verification_status'] = 'Verified'
    bad_impl2['validation_result_refs'] = []
    bad_impl2['evidence_refs'] = []
    if invalid_case('implementation-artifact', bad_impl2, 'verified implementation without evidence'):
        negative_tests_passed += 1

    profile = json.loads((ROOT/'contracts/examples/context-profile.example.json').read_text(encoding='utf-8'))
    bad_profile = dict(profile)
    bad_profile['dimension'] = 'unsupported_dimension'
    if invalid_case('context-profile', bad_profile, 'profile with unsupported dimension'):
        negative_tests_passed += 1

    bad_profile2 = dict(profile)
    bad_profile2['composition_effects'] = [{'mode':'replace','description':'Unapproved override'}]
    if invalid_case('context-profile', bad_profile2, 'profile replace effect without target and authority'):
        negative_tests_passed += 1

    change_set = json.loads((ROOT/'contracts/examples/change-set-v1.1.example.json').read_text(encoding='utf-8'))
    bad_change_set = dict(change_set)
    bad_change_set['status'] = 'validated'
    bad_change_set['verification_status'] = 'Pending'
    bad_change_set['validation_results'] = []
    if invalid_case('change-set-v1.1', bad_change_set, 'validated change set without verified results'):
        negative_tests_passed += 1
else:
    negative_tests_passed = 0
    errors.append('JSONSCHEMA_UNAVAILABLE: jsonschema package is required for full validation')

# Every published rule ID follows the v1.2.0 namespace recommendation and artifact refs resolve.
rule_ids_by_skill: dict[str, set[str]] = {}
def extract_rule_ids(text: str) -> set[str]:
    ids = set(re.findall(r"^\s*- \*\*rule_id:\*\* `([^`]+)`$", text, re.M))
    # table rows: | RULE-ID | ... or | software-construction....::... |
    for m in re.findall(r"^\|\s*([^|]+?)\s*\|", text, re.M):
        if '::' in m and 'rule_id' not in m.lower():
            ids.add(m.strip('` '))
    return ids

for slug in new_skills:
    skill_id = f"software-construction.{slug}"
    catalog = ROOT / "skills" / slug / "references" / "rules-catalog.md"
    ids = extract_rule_ids(catalog.read_text(encoding="utf-8")) if catalog.is_file() else set()
    if not ids:
        errors.append(f"RULE_IDS_MISSING: {slug}")
    for rule_id in ids:
        if not rule_id.startswith(skill_id + "::"):
            errors.append(f"RULE_ID_NOT_NAMESPACED: {slug}: {rule_id}")
    rule_ids_by_skill[slug] = ids

sre_catalog = sre / 'references' / 'rules-catalog.md'
sre_rule_ids = extract_rule_ids(sre_catalog.read_text(encoding='utf-8')) if sre_catalog.is_file() else set()
if len(sre_rule_ids) < 10:
    errors.append('SRE_RULE_IDS_MISSING')
for rule_id in sre_rule_ids:
    if not rule_id.startswith('software-construction.system-requirements-engineer::'):
        errors.append(f'SRE_RULE_ID_NOT_NAMESPACED: {rule_id}')
rule_ids_by_skill['system-requirements-engineer'] = sre_rule_ids

# Validate all System Requirements Engineer machine-readable Profiles against ContextProfile schema.
if jsonschema and 'context-profile-v2' in schemas:
    profile_files = sorted((ROOT / 'skills').glob('*/profiles/*.profile.json'))
    if len(profile_files) < 5:
        errors.append('SRE_PROFILE_FILES_MISSING')
    for profile_file in profile_files:
        try:
            jsonschema.Draft202012Validator(schemas['context-profile-v2']).validate(json.loads(profile_file.read_text(encoding='utf-8')))
        except Exception as exc:
            errors.append(f'CONTEXT_PROFILE_INVALID: {profile_file.relative_to(ROOT)}: {exc}')

orch_catalog = orchestrator / 'references' / 'rules-catalog.md'
orch_rule_ids = set(re.findall(r"^\s*- \*\*rule_id:\*\* `([^`]+)`$", orch_catalog.read_text(encoding='utf-8'), re.M)) if orch_catalog.is_file() else set()
if len(orch_rule_ids) < 10:
    errors.append('ORCHESTRATOR_RULE_IDS_MISSING')
for rule_id in orch_rule_ids:
    if not rule_id.startswith('software-construction.software-construction-orchestrator::'):
        errors.append(f'ORCHESTRATOR_RULE_ID_NOT_NAMESPACED: {rule_id}')

example_owner = {
    "data-architecture-artifact.example.json": "data-architecture-engineer",
    "api-contract-artifact.example.json": "api-integration-contract-engineer",
    "implementation-artifact.example.json": "backend-construction-engineer",
}
for example_name, owner_slug in example_owner.items():
    path = ROOT / "contracts" / "examples" / example_name
    if path.is_file():
        record = json.loads(path.read_text(encoding="utf-8"))
        refs = record.get("rule_refs", [])
        if not refs:
            errors.append(f"ARTIFACT_RULE_REFS_EMPTY: {example_name}")
        for ref in refs:
            if ref not in rule_ids_by_skill.get(owner_slug, set()):
                errors.append(f"UNKNOWN_ARTIFACT_RULE_REF: {example_name}: {ref}")

# Profile registries must expose explicit identifiers, versions, dimension and conflict behavior.
for slug in new_skills:
    p = ROOT / 'skills' / slug / 'references' / 'context-profiles.md'
    if p.is_file():
        txt = p.read_text(encoding='utf-8')
        for marker in ['Profile ID', 'Version', 'Dimension', 'Compatibility', 'Incompatibility', 'Composition effect', 'Profile Conflict', 'NOT ASSESSED']:
            if marker not in txt:
                errors.append(f'PROFILE_REGISTRY_INCOMPLETE: {slug}: {marker}')

# Validate the System Requirements Engineer Profile registry and v2 rule references.
sre_profile_text = (sre / 'references' / 'context-profiles.md').read_text(encoding='utf-8') if (sre / 'references' / 'context-profiles.md').is_file() else ''
for marker in ['Profile ID', 'Version', 'Dimension', 'Compatibility', 'Incompatibility', 'Composition effect', 'Profile Conflict', 'NOT ASSESSED']:
    if marker not in sre_profile_text:
        errors.append(f'SRE_PROFILE_REGISTRY_INCOMPLETE: {marker}')
req_v2_example = ROOT / 'contracts' / 'examples' / 'requirement-v2.example.json'
if req_v2_example.is_file():
    for ref in json.loads(req_v2_example.read_text(encoding='utf-8')).get('rule_refs', []):
        if ref not in rule_ids_by_skill.get('system-requirements-engineer', set()):
            errors.append(f'UNKNOWN_SRE_RULE_REF: requirement-v2.example.json: {ref}')

# Check local Markdown destinations; external URLs and in-page anchors are not resolved here.
link_re = re.compile(r'!?' r'\[[^\]]*\]\(([^)]+)\)')
for path in ROOT.rglob('*.md'):
    text = path.read_text(encoding='utf-8')
    for match in link_re.finditer(text):
        target = match.group(1).strip().split('#', 1)[0]
        if not target or re.match(r'^(https?://|mailto:|urn:|#)', target):
            continue
        target = target.split()[0].strip('<>')
        resolved = (path.parent / target).resolve()
        try:
            resolved.relative_to(ROOT.resolve())
        except ValueError:
            errors.append(f'LINK_ESCAPES_ROOT: {path.relative_to(ROOT)} -> {target}')
            continue
        if not resolved.exists():
            errors.append(f'BROKEN_LINK: {path.relative_to(ROOT)} -> {target}')

# Verify that the exact supplied standard is present and the architecture has one primary archetype field.
std = ROOT / 'standards' / 'SKL-STD-001-v1.2.0.md'
if std.is_file():
    standard_text = std.read_text(encoding='utf-8')
    for required_phrase in ['Version | `1.2.0`', 'Workspace Discovery & Baseline Management', 'Change Set Contract & Lifecycle', 'Skill Evaluation & Calibration', 'Context Profile Composition & Resolution']:
        if required_phrase not in standard_text:
            errors.append(f'STANDARD_BASELINE_MISSING_CONTENT: {required_phrase}')

if errors:
    print('\n'.join(errors))
    print(f'TOTAL_ERRORS={len(errors)}')
    sys.exit(1)

print(f'REQUIRED_FILES={len(required_files)}')
print(f'PILOT_SKILLS_PRESERVED={len(pilot_skills)}')
print('SRE_UPGRADED=0.2.0 (Draft / NOT ASSESSED)')
print(f'CONTEXT_PROFILES={len(list((ROOT / "skills").glob("*/profiles/*.profile.json")))}')
print(f'NEW_SKILLS={len(new_skills)}')
print('ORCHESTRATOR_SKILL=1 (separate coordination layer)')
print(f'JSON_SCHEMAS={len(schemas)}')
print(f'VALIDATED_EXAMPLES={validated_examples}')
print(f'NEGATIVE_TESTS_PASSED={negative_tests_passed}')
print(f'RULE_IDS={sum(len(v) for v in rule_ids_by_skill.values())}')
print(f'ORCHESTRATOR_RULE_IDS={len(orch_rule_ids)}')
print('RULE_REF_VALIDATION=PASS')
markdown_files = [
    path for path in ROOT.rglob("*.md")
    if not any(part in {".pytest_cache", "__pycache__", ".git"} for part in path.relative_to(ROOT).parts)
]
print(f'MARKDOWN_FILES={len(markdown_files)}')
print('BROKEN_LINKS=0')
print('SCHEMA_VALIDATION=PASS')
print('PROFILE_REGISTRIES=PASS')
print('TOTAL_ERRORS=0')
