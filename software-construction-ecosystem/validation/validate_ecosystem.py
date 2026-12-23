#!/usr/bin/env python3
"""Validate the Software Construction Skills Ecosystem package.

This checks legacy skill packages, role-package manifests and trees, local Markdown links,
JSON Schema Draft 2020-12 meta-schemas, positive examples, and selected negative cases.
It does not execute the skills on a real project or establish operational approval.
"""
from pathlib import Path, PurePosixPath
import json
import re
import sys

try:
    import jsonschema
except ImportError:
    jsonschema = None

try:
    import yaml
except ImportError:
    yaml = None

ROOT = Path(__file__).resolve().parents[1]
errors: list[str] = []


ROLE_PACKAGE_COUNT = 16
ROLE_REQUIRED_FILES = [
    'README.md',
    'VERSION',
    'CHANGELOG.md',
    'skills/_index.yaml',
    'methods/sop-greenfield.md',
    'methods/sop-brownfield.md',
    'methods/sop-feature-evolution.md',
    'methods/sop-blocker-escalation.md',
    'contracts/consumes.yaml',
    'contracts/produces.yaml',
    'contracts/handoffs.md',
    'policies/ownership-boundaries.md',
    'policies/permissions-and-tools.md',
    'policies/rules-catalog.md',
    'policies/threat-appendix.md',
    'profiles/supported-profiles.yaml',
    'tests/acceptance-tests.md',
    'tests/handoff-contract-tests.md',
    'tests/evaluation-rubric.md',
]
ROLE_MANIFEST_SCHEMA = 'contracts/json-schema/role-manifest.schema.json'
PRODUCT_BRIEF_ID = 'software-construction.ProductBrief'


def validate_role_manifest_data(role_slug, manifest, validator):
    """Return semantic and schema errors for one parsed role manifest."""
    found = []
    if not isinstance(manifest, dict):
        return [f'ROLE_MANIFEST_NOT_OBJECT: {role_slug}']
    try:
        validator.validate(manifest)
    except jsonschema.ValidationError as exc:
        found.append(f'ROLE_MANIFEST_SCHEMA_INVALID: {role_slug}: {exc.message}')
    if manifest.get('role_id') != f'software-construction.role.{role_slug}':
        found.append(f'ROLE_MANIFEST_ID_MISMATCH: {role_slug}')
    audit_routing = manifest.get('audit_routing')
    if not isinstance(audit_routing, dict) or audit_routing.get('can_issue_verdict') is not False:
        found.append(f'ROLE_VERDICT_AUTHORITY_UNSAFE: {role_slug}')
    return found


def validate_role_index_data(role_slug, index, skill_directories, role_version=None):
    """Validate indexed atomic skills against their on-disk directory names."""
    found = []
    if not isinstance(index, dict):
        return [f'ROLE_SKILL_INDEX_NOT_OBJECT: {role_slug}']
    if index.get('role_id') != f'software-construction.role.{role_slug}':
        found.append(f'ROLE_SKILL_INDEX_ID_MISMATCH: {role_slug}')
    if role_version is not None and index.get('role_version') != role_version:
        found.append(f'ROLE_SKILL_INDEX_VERSION_MISMATCH: {role_slug}')

    skills = index.get('skills')
    if not isinstance(skills, list) or not 3 <= len(skills) <= 5:
        found.append(f'ROLE_SKILL_COUNT_INVALID: {role_slug}')
    if not isinstance(skills, list):
        skills = []

    indexed_slugs = set()
    owned_outputs = set()
    skill_id_pattern = re.compile(r'^software-construction\.skill\.([a-z0-9]+(?:-[a-z0-9]+)*)$')
    for item in skills:
        if not isinstance(item, dict):
            found.append(f'ROLE_SKILL_INDEX_ENTRY_INVALID: {role_slug}')
            continue
        skill_id = item.get('skill_id')
        match = skill_id_pattern.fullmatch(skill_id) if isinstance(skill_id, str) else None
        if not match:
            found.append(f'ROLE_SKILL_ID_INVALID: {role_slug}: {skill_id}')
            continue
        skill_slug = match.group(1)
        if skill_slug in indexed_slugs:
            found.append(f'ROLE_SKILL_ID_DUPLICATE: {role_slug}: {skill_slug}')
        indexed_slugs.add(skill_slug)

        skill_path = item.get('path')
        path_parts = PurePosixPath(skill_path).parts if isinstance(skill_path, str) else ()
        if path_parts != ('skills', skill_slug):
            found.append(f'ROLE_SKILL_PATH_INVALID: {role_slug}: {skill_slug}')
        if item.get('status') not in {'Draft', 'Published', 'Deprecated', 'Retired'}:
            found.append(f'ROLE_SKILL_STATUS_INVALID: {role_slug}: {skill_slug}')

        outputs = item.get('owned_outputs')
        if not isinstance(outputs, list) or not outputs or any(not isinstance(value, str) or not value.strip() for value in outputs):
            found.append(f'ROLE_SKILL_OUTPUTS_MISSING: {role_slug}: {skill_slug}')
            continue
        if len(outputs) != len(set(outputs)):
            found.append(f'ROLE_SKILL_OUTPUT_DUPLICATE: {role_slug}: {skill_slug}')
        for output in outputs:
            if output in owned_outputs:
                found.append(f'ROLE_SKILL_OUTPUT_HAS_MULTIPLE_OWNERS: {role_slug}: {output}')
            owned_outputs.add(output)

    if indexed_slugs != set(skill_directories):
        found.append(
            f'ROLE_SKILL_TREE_MISMATCH: {role_slug}: '
            f'missing={sorted(indexed_slugs - set(skill_directories))} '
            f'unindexed={sorted(set(skill_directories) - indexed_slugs)}'
        )
    return found


def validate_role_products_data(role_slug, products_data, role_dir, ecosystem_root):
    """Validate producer declarations and resolve their referenced schemas."""
    found = []
    if not isinstance(products_data, dict) or products_data.get('role_id') != f'software-construction.role.{role_slug}':
        return [f'ROLE_PRODUCTS_ID_INVALID: {role_slug}']
    products = products_data.get('produces')
    if not isinstance(products, list) or not products:
        return [f'ROLE_PRODUCTS_EMPTY: {role_slug}']

    artifact_ids = set()
    has_product_brief = False
    for product in products:
        if not isinstance(product, dict):
            found.append(f'ROLE_PRODUCT_ENTRY_INVALID: {role_slug}')
            continue
        artifact_id = product.get('artifact_id')
        if not isinstance(artifact_id, str) or not artifact_id.strip():
            found.append(f'ROLE_PRODUCT_ID_MISSING: {role_slug}')
            continue
        if artifact_id in artifact_ids:
            found.append(f'ROLE_PRODUCT_ID_DUPLICATE: {role_slug}: {artifact_id}')
        artifact_ids.add(artifact_id)
        has_product_brief = has_product_brief or artifact_id == PRODUCT_BRIEF_ID
        product_version = product.get('version')
        if not isinstance(product_version, str) or not product_version:
            found.append(f'ROLE_PRODUCT_VERSION_MISSING: {role_slug}: {artifact_id}')
        if artifact_id == PRODUCT_BRIEF_ID:
            if product_version != '1.0.0':
                found.append(f'PRODUCT_BRIEF_VERSION_INVALID: {role_slug}')
            if not product.get('schema'):
                found.append(f'PRODUCT_BRIEF_SCHEMA_REFERENCE_MISSING: {role_slug}')

        schema_ref = product.get('schema')
        if schema_ref is None:
            continue
        if not isinstance(schema_ref, str) or not schema_ref:
            found.append(f'ROLE_PRODUCT_SCHEMA_INVALID: {role_slug}: {artifact_id}')
            continue
        repository_root = ecosystem_root.parent.resolve()
        candidates = (
            role_dir / schema_ref,
            role_dir / 'contracts' / schema_ref,
            repository_root / schema_ref,
        )
        schema_path = None
        escaped = False
        for candidate in candidates:
            resolved = candidate.resolve()
            try:
                resolved.relative_to(repository_root)
            except ValueError:
                escaped = True
                continue
            if resolved.is_file():
                schema_path = resolved
                break
        if schema_path is None:
            code = 'ROLE_PRODUCT_SCHEMA_LINK_ESCAPES_ROOT' if escaped else 'ROLE_PRODUCT_SCHEMA_LINK_BROKEN'
            found.append(f'{code}: {role_slug}: {artifact_id}: {schema_ref}')
        elif artifact_id == PRODUCT_BRIEF_ID and schema_path != (
            ecosystem_root / 'contracts/json-schema/product-brief.schema.json'
        ).resolve():
            found.append(f'PRODUCT_BRIEF_SCHEMA_REFERENCE_INVALID: {role_slug}')

    if role_slug == 'product-manager' and not has_product_brief:
        found.append(f'PRODUCT_BRIEF_NOT_DECLARED: {role_slug}')
    if role_slug != 'product-manager' and has_product_brief:
        found.append(f'PRODUCT_BRIEF_WRONG_OWNER: {role_slug}')
    return found


def markdown_link_errors(text, source, root):
    """Return broken or escaping local Markdown link errors."""
    found = []
    link_re = re.compile(r'!?' r'\[[^\]]*\]\(([^)]+)\)')
    source_path = Path(source).resolve()
    try:
        source_label = source_path.relative_to(root.resolve())
    except ValueError:
        source_label = source_path
    for match in link_re.finditer(text):
        target = match.group(1).strip().split('#', 1)[0]
        if not target or re.match(r'^(https?://|mailto:|urn:|#)', target):
            continue
        target = target.split()[0].strip('<>')
        resolved = (source_path.parent / target).resolve()
        try:
            resolved.relative_to(root.resolve())
        except ValueError:
            found.append(f'LINK_ESCAPES_ROOT: {source_label} -> {target}')
            continue
        if not resolved.exists():
            found.append(f'BROKEN_LINK: {source_label} -> {target}')
    return found


def _load_role_yaml(path, label, found, yaml_module):
    try:
        return yaml_module.safe_load(path.read_text(encoding='utf-8'))
    except Exception as exc:
        found.append(f'ROLE_YAML_INVALID: {label}: {exc}')
        return None


def validate_role_packages(ecosystem_root, jsonschema_module, yaml_module):
    """Validate the role package tree without relaxing legacy flat-skill checks."""
    found = []
    roles_root = ecosystem_root / 'roles'
    role_dirs = sorted((path for path in roles_root.iterdir() if path.is_dir()), key=lambda path: path.name) if roles_root.is_dir() else []
    if len(role_dirs) != ROLE_PACKAGE_COUNT:
        found.append(f'ROLE_PACKAGE_COUNT_INVALID: expected {ROLE_PACKAGE_COUNT}, found {len(role_dirs)}')
    if not roles_root.is_dir():
        found.append('ROLE_PACKAGES_DIRECTORY_MISSING')
        return found, 0
    if jsonschema_module is None:
        found.append('ROLE_JSONSCHEMA_UNAVAILABLE: jsonschema package is required for role validation')
    if yaml_module is None:
        found.append('ROLE_YAML_PARSER_UNAVAILABLE: PyYAML package is required for role validation')
    if jsonschema_module is None or yaml_module is None:
        return found, 0

    schema_path = ecosystem_root / ROLE_MANIFEST_SCHEMA
    try:
        manifest_schema = json.loads(schema_path.read_text(encoding='utf-8'))
        if manifest_schema.get('$schema') != 'https://json-schema.org/draft/2020-12/schema':
            found.append(f'ROLE_MANIFEST_SCHEMA_DRAFT_INVALID: {ROLE_MANIFEST_SCHEMA}')
        jsonschema_module.Draft202012Validator.check_schema(manifest_schema)
        manifest_validator = jsonschema_module.Draft202012Validator(manifest_schema)
    except (OSError, json.JSONDecodeError, jsonschema_module.SchemaError, AttributeError) as exc:
        found.append(f'ROLE_MANIFEST_SCHEMA_INVALID: {exc}')
        return found, 0

    manifests = {}
    valid_manifests = 0
    for role_dir in role_dirs:
        slug = role_dir.name
        if not re.fullmatch(r'[a-z0-9]+(?:-[a-z0-9]+)*', slug):
            found.append(f'ROLE_SLUG_INVALID: {slug}')
        for relative in ROLE_REQUIRED_FILES:
            if not (role_dir / relative).is_file():
                found.append(f'ROLE_REQUIRED_FILE_MISSING: {slug}/{relative}')

        manifest_path = role_dir / 'ROLE.yaml'
        if not manifest_path.is_file():
            found.append(f'ROLE_MANIFEST_MISSING: {slug}')
            continue
        manifest = _load_role_yaml(manifest_path, f'{slug}/ROLE.yaml', found, yaml_module)
        if manifest is None:
            continue
        manifests[slug] = manifest
        manifest_errors = validate_role_manifest_data(slug, manifest, manifest_validator)
        found.extend(manifest_errors)
        if not manifest_errors:
            valid_manifests += 1

        index_path = role_dir / 'skills' / '_index.yaml'
        if index_path.is_file():
            index = _load_role_yaml(index_path, f'{slug}/skills/_index.yaml', found, yaml_module)
            skill_root = role_dir / 'skills'
            skill_dirs = [path.name for path in skill_root.iterdir() if path.is_dir()]
            found.extend(validate_role_index_data(slug, index, skill_dirs, manifest.get('version')))
            for skill_slug in skill_dirs:
                skill_dir = skill_root / skill_slug
                for required in ('SKILL.md', 'references', 'templates'):
                    required_path = skill_dir / required
                    if (required == 'SKILL.md' and not required_path.is_file()) or (
                        required != 'SKILL.md' and not required_path.is_dir()
                    ):
                        found.append(f'ROLE_SKILL_TREE_FILE_MISSING: {slug}/{skill_slug}/{required}')

        for relative, expected_key in (
            ('contracts/consumes.yaml', 'consumes'),
            ('contracts/produces.yaml', 'produces'),
        ):
            contract_path = role_dir / relative
            if not contract_path.is_file():
                continue
            contract_data = _load_role_yaml(contract_path, f'{slug}/{relative}', found, yaml_module)
            if not isinstance(contract_data, dict) or contract_data.get('role_id') != f'software-construction.role.{slug}':
                found.append(f'ROLE_CONTRACT_ID_INVALID: {slug}/{relative}')
            elif not isinstance(contract_data.get(expected_key), list):
                found.append(f'ROLE_CONTRACT_LIST_INVALID: {slug}/{relative}: {expected_key}')
            elif expected_key == 'consumes':
                if not contract_data[expected_key]:
                    found.append(f'ROLE_CONTRACT_LIST_EMPTY: {slug}/{relative}: {expected_key}')
                for contract in contract_data[expected_key]:
                    if not isinstance(contract, dict) or not all(
                        isinstance(contract.get(field), str) and contract[field].strip()
                        for field in ('contract_id', 'version', 'owner')
                    ):
                        found.append(f'ROLE_CONSUMED_CONTRACT_INVALID: {slug}')
            if relative.endswith('produces.yaml'):
                found.extend(validate_role_products_data(slug, contract_data, role_dir, ecosystem_root))

        profiles_path = role_dir / 'profiles' / 'supported-profiles.yaml'
        if profiles_path.is_file():
            profiles = _load_role_yaml(profiles_path, f'{slug}/profiles/supported-profiles.yaml', found, yaml_module)
            if not isinstance(profiles, dict):
                found.append(f'ROLE_PROFILES_INVALID: {slug}')

    seen_role_ids = set()
    for slug, manifest in manifests.items():
        role_id = manifest.get('role_id')
        if role_id in seen_role_ids:
            found.append(f'ROLE_ID_DUPLICATE: {role_id}')
        seen_role_ids.add(role_id)

    product_brief_schema = ecosystem_root / 'contracts' / 'json-schema' / 'product-brief.schema.json'
    product_brief_example = ecosystem_root / 'contracts' / 'examples' / 'product-brief.example.json'
    if not product_brief_schema.is_file():
        found.append('PRODUCT_BRIEF_SCHEMA_MISSING')
    if not product_brief_example.is_file():
        found.append('PRODUCT_BRIEF_EXAMPLE_MISSING')
    elif product_brief_schema.is_file():
        try:
            schema = json.loads(product_brief_schema.read_text(encoding='utf-8'))
            example = json.loads(product_brief_example.read_text(encoding='utf-8'))
            if schema.get('$schema') != 'https://json-schema.org/draft/2020-12/schema':
                found.append('PRODUCT_BRIEF_SCHEMA_DRAFT_INVALID')
            jsonschema_module.Draft202012Validator.check_schema(schema)
            jsonschema_module.Draft202012Validator(schema).validate(example)
        except (
            OSError,
            json.JSONDecodeError,
            jsonschema_module.SchemaError,
            jsonschema_module.ValidationError,
            AttributeError,
        ) as exc:
            found.append(f'PRODUCT_BRIEF_INVALID: {exc}')
    return found, valid_manifests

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
# Bilingual section assertions: English legacy headings or Arabic localization headings.
required_skill_sections = [
    ('Skill Identity', 'هوية المهارة'),
    ('When to Use', 'الغرض ومتى تستخدم', 'متى تستخدم'),
    ('When Not to Use', 'متى لا تستخدم'),
    ('Primary Responsibility, Scope & Ownership', 'المسؤولية والنطاق والملكية'),
    ('Supported Context Profiles', 'ملفات تعريف السياق المدعومة'),
    ('Execution Workflow', 'سير العمل التنفيذي'),
    ('Rules & Decision Source of Truth', 'القواعد ومصدر الحقيقة للقرار'),
    ('Reference Loading Policy', 'سياسة تحميل المراجع'),
    ('Tool & Permission Policy', 'سياسة الأدوات والصلاحيات'),
    ('Change & Recovery Policy', 'سياسة التغيير والتعافي'),
    ('Evidence & Verification Rules', 'قواعد الأدلة والتحقق'),
    ('Output Contracts', 'عقود المخرجات'),
    ('Validation & Completion', 'التحقق والإكمال'),
    ('Ownership & Handoff', 'الملكية والتسليم'),
    ('Evaluation & Calibration', 'التقييم والمعايرة'),
    ('Operational Signals', 'الإشارات التشغيلية'),
    ('Limitations', 'القيود'),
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
    for marker in ['SKL-STD-001 v1.2.0', 'Draft — Not Approved', 'NOT ASSESSED', 'Requirement@2.0.0', 'RequirementsBaseline@1.0.0']:
        if marker not in sre_text:
            errors.append(f'MISSING_SRE_V1_2_MARKER: {marker}')
    if 'Do not issue a QG gate verdict.' not in sre_text and 'لا تصدر حكماً مستقلاً لأي بوابة جودة QG.' not in sre_text:
        errors.append('MISSING_SRE_V1_2_MARKER: QG independence boundary')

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
        if 'Do not issue a QG gate verdict.' not in content and 'لا تصدر حكماً مستقلاً لأي بوابة جودة QG.' not in content:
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
        if not any(option in orch_content for option in marker):
            errors.append(f'MISSING_ORCHESTRATOR_SECTION: {marker[0]}')
    for marker in ['SKL-STD-001 v1.2.0', 'Draft — Not Approved', 'ChangeSet v1.1.0', 'NOT ASSESSED']:
        if marker not in orch_content:
            errors.append(f'MISSING_ORCHESTRATOR_MARKER: {marker}')
    if 'Do not issue a QG gate verdict.' not in orch_content and 'لا تصدر حكماً مستقلاً لأي بوابة جودة QG.' not in orch_content:
        errors.append('MISSING_ORCHESTRATOR_MARKER: QG independence boundary')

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

role_package_errors, role_manifests_validated = validate_role_packages(ROOT, jsonschema, yaml)
errors.extend(role_package_errors)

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
for path in ROOT.rglob('*.md'):
    text = path.read_text(encoding='utf-8')
    errors.extend(markdown_link_errors(text, path, ROOT))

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
print(f'ROLE_PACKAGES={ROLE_PACKAGE_COUNT}')
print(f'ROLE_MANIFESTS_VALIDATED={role_manifests_validated}')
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
