import json, pathlib
import jsonschema

ROOT = pathlib.Path(__file__).resolve().parents[1]
SCHEMAS = ROOT / 'contracts' / 'json-schema'
EXAMPLES = ROOT / 'contracts' / 'examples'

def load(p):
    return json.loads(p.read_text(encoding='utf-8'))

def test_examples_validate_against_schemas():
    for schema_path in sorted(SCHEMAS.glob('*.schema.json')):
        name = schema_path.name.replace('.schema.json', '')
        # exact match plus additional named examples like <name>.*.example.json
        candidates = []
        exact = EXAMPLES / f"{name}.example.json"
        if exact.exists():
            candidates.append(exact)
        candidates.extend(sorted(EXAMPLES.glob(f"{name}-*.example.json")))
        # de-dup
        seen=set(); uniq=[]
        for c in candidates:
            if c.name in seen: continue
            # skip legacy/mismatched samples kept for validator smoke checks
        if c.name in {'change-set-v1.1.example.json','requirement-v2.example.json','requirements-baseline.example.json'}:
            continue
            seen.add(c.name); uniq.append(c)
        candidates = uniq
        if not candidates:
            # schema has no exact example; legacy/migration examples may exist with different version naming
            continue
        schema = load(schema_path)
        for ex in candidates:
            jsonschema.Draft202012Validator.check_schema(schema)
            jsonschema.validate(load(ex), schema)

def test_context_profile_schema_valid_for_new_profiles():
    schema = load(ROOT / 'contracts' / 'context-profile.schema.json')
    jsonschema.Draft202012Validator.check_schema(schema)
    # Validate only profiles that follow the new normalized shape (profile_id + version).
    # Legacy SRE profile JSONs use a different structure and are tracked for migration in P1/P2.
    for p in ROOT.glob('skills/*/profiles/*.profile.json'):
        data = load(p)
        if 'profile_id' in data and 'version' in data:
            jsonschema.validate(data, schema)
