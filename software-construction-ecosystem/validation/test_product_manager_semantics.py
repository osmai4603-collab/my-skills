import json
from pathlib import Path
import pytest
from product_manager_semantics import (
    validate_product_brief, validate_batch_plan, validate_backlog_item,
    validate_change_proposal, validate_outcome_review,
    validate_business_acceptance, validate_release_package,
)
ROOT = Path(__file__).resolve().parents[1]
EX = ROOT / 'roles/product-manager/contracts/examples'
def sample(name): return json.loads((EX / f'{name}.example.json').read_text())

def test_product_brief_example_is_draft_without_approval_claim():
    brief = json.loads((ROOT/'contracts/examples/product-brief.example.json').read_text())
    assert brief['status'] == 'draft'
    assert validate_product_brief(brief) == []

def test_approved_product_brief_requires_matching_authorized_control_record():
    brief = json.loads((ROOT/'contracts/examples/product-brief.example.json').read_text()); brief['status']='approved'
    assert 'approved_brief_missing_control_record' in validate_product_brief(brief)
    control = sample('product-brief-control-record')
    control.update({'lifecycle_state':'approved','approval':{'decision_id':'DEC-1','decision':'approved','approver':'owner','authority_ref':'authority:owner','scope_ref':'brief:PB-SALES-001','decided_at':'2026-12-23T10:00:00Z'}})
    assert validate_product_brief(brief, control) == []

def test_product_brief_dangling_hypothesis_is_rejected():
    brief = json.loads((ROOT/'contracts/examples/product-brief.example.json').read_text())
    brief['small_batches'][0]['hypothesis_ids']=['VH-MISSING']
    assert any(x.startswith('batch_unknown_hypothesis') for x in validate_product_brief(brief))

def test_batch_plan_example_has_valid_references_and_graph():
    assert validate_batch_plan(sample('product-batch-plan')) == []

def test_batch_plan_detects_dependency_cycle_and_technical_false_confirmation():
    p = sample('product-batch-plan'); p['dependencies']=[
        {'from_batch_id':'SB-QUEUE','to_batch_id':'SB-ACTION','dependency_type':'product','description':'a','owner_role':'product-manager'},
        {'from_batch_id':'SB-ACTION','to_batch_id':'SB-QUEUE','dependency_type':'external_technical','description':'b','owner_role':'product-manager','status':'confirmed'}]
    errors=validate_batch_plan(p)
    assert 'dependency_cycle' in errors
    assert 'technical_dependency_confirmed_without_external_owner_evidence' in errors

def test_selected_backlog_item_requires_batch_and_decision():
    item=sample('product-backlog-item'); item['status']='selected'
    assert 'selected_backlog_item_missing_batch_or_decision' in validate_backlog_item(item)

def test_approved_change_proposal_requires_current_revision_and_decision():
    p=sample('product-brief-change-proposal'); p['approval_state']='approved_for_application'
    assert 'approved_change_proposal_missing_decision' in validate_change_proposal(p, 1)
    assert 'stale_product_brief_change_proposal' in validate_change_proposal(p, 2)

def test_not_measured_outcome_must_not_claim_observation():
    p=sample('product-outcome-review-record')
    assert validate_outcome_review(p) == []
    p['observed_result']=3.0
    assert 'not_measured_contains_observed_result' in validate_outcome_review(p)

def test_positive_business_acceptance_requires_all_mandatory_evidence():
    p=sample('business-acceptance-record')
    assert validate_business_acceptance(p) == []
    p['criteria_evaluations'][0]['evidence_refs']=[]
    assert 'met_criterion_missing_evidence:AC-001' in validate_business_acceptance(p)
    assert 'positive_recommendation_with_mandatory_gap' in validate_business_acceptance(p)

def test_accepted_business_decision_requires_attribution():
    p=sample('business-acceptance-record'); p['decision_status']='accepted'
    assert 'business_decision_reference_missing' in validate_business_acceptance(p)

def test_release_package_is_reference_only():
    p=sample('release-decision-evidence-package')
    assert validate_release_package(p) == []
    p['release_authorized']=True
    assert 'release_package_contains_forbidden_verdict' in validate_release_package(p)

def test_all_product_manager_local_schema_examples_validate():
    from jsonschema import Draft202012Validator
    schemas = ROOT/'roles/product-manager/contracts/schemas'
    examples = ROOT/'roles/product-manager/contracts/examples'
    schema_files = sorted(schemas.glob('*.schema.json'))
    assert len(schema_files) == 11
    for schema_path in schema_files:
        schema = json.loads(schema_path.read_text())
        Draft202012Validator.check_schema(schema)
        example_path = examples/(schema_path.name[:-len('.schema.json')] + '.example.json')
        assert example_path.is_file(), f'missing example: {example_path.name}'
        Draft202012Validator(schema).validate(json.loads(example_path.read_text()))

def test_role_and_all_active_consumers_use_canonical_product_brief_contract():
    import yaml
    canonical = 'software-construction.ProductBrief'
    role = yaml.safe_load((ROOT/'roles/product-manager/ROLE.yaml').read_text())
    assert role['version'] == '1.1.0'
    reg = json.loads((ROOT/'orchestrator-runtime/config/role-registry.json').read_text())
    item = next(x for x in reg['roles'] if x['role_id']=='software-construction.role.product-manager')
    assert item['version']=='1.1.0' and item['enabled'] is False
    for path in ROOT.glob('roles/*/contracts/consumes.yaml'):
        data=yaml.safe_load(path.read_text())
        pbs=[x for x in data.get('consumes',[]) if x.get('contract_id') in {'ProductBrief','ProductBrief@1.0.0','software-construction.ProductBrief'}]
        for entry in pbs:
            assert entry['contract_id']==canonical
            assert entry['version']=='1.0.0'
            assert 'contract_id' in entry['acceptance']['required_fields']
            assert 'brief_id' in entry['acceptance']['required_fields']

def test_business_acceptance_decision_is_separate_human_owned_input():
    decision=sample('business-acceptance-decision')
    record=sample('business-acceptance-record')
    record['decision_status']='accepted'
    assert 'business_decision_reference_missing' in validate_business_acceptance(record)
    record['decision_ref']='BusinessAcceptanceDecision:BAD-001'
    assert validate_business_acceptance(record)==[]
    assert decision['approver']=='authorized-business-owner'
    assert decision['decision']=='accepted'

def test_feedback_quantitative_evidence_requires_metric_context():
    from jsonschema import Draft202012Validator
    schema=json.loads((ROOT/'roles/product-manager/contracts/schemas/product-feedback-evidence.schema.json').read_text())
    data=sample('product-feedback-evidence')
    data['evidence_type']='quantitative'
    with pytest.raises(Exception): Draft202012Validator(schema).validate(data)
    data.update({'metric_name':'approval_cycle_days','metric_definition':'median elapsed approval time','metric_unit':'days','observation_window':'four weeks','sample_size':42,'metric_value':3.0})
    Draft202012Validator(schema).validate(data)

def test_product_brief_control_approved_state_requires_approval_schema():
    from jsonschema import Draft202012Validator
    schema=json.loads((ROOT/'roles/product-manager/contracts/schemas/product-brief-control-record.schema.json').read_text())
    data=sample('product-brief-control-record'); data['lifecycle_state']='approved'
    with pytest.raises(Exception): Draft202012Validator(schema).validate(data)


def test_skill_rule_catalogs_are_versioned_and_domain_specific():
    import yaml

    root = Path(__file__).resolve().parents[1]
    expected = {
        "product-vision-and-prd": {"PM-VIS-HYP-01", "PM-VIS-REV-01", "PM-VIS-BAT-01", "PM-VIS-CHANGE-01"},
        "feature-slicing-and-batching": {"PM-BAT-MODEL-01", "PM-BAT-SIZE-01", "PM-BAT-DEP-01", "PM-BAT-EST-01"},
        "feedback-and-backlog-evolution": {"PM-FDB-SRC-01", "PM-FDB-BKL-01", "PM-FDB-PBR-01", "PM-FDB-OUT-01"},
        "business-acceptance-and-release-signoff": {"PM-ACC-CRIT-01", "PM-ACC-SUF-01", "PM-ACC-DEC-01", "PM-ACC-REL-01"},
    }
    for slug, required_ids in expected.items():
        skill_dir = root / "roles/product-manager/skills" / slug
        assert (skill_dir / "VERSION").read_text(encoding="utf-8").strip() == "1.1.0"
        catalog = yaml.safe_load((skill_dir / "rules-catalog.yaml").read_text(encoding="utf-8"))
        assert catalog["version"] == "1.1.0"
        ids = [item["id"] for item in catalog["rules"]]
        assert len(ids) == len(set(ids))
        assert required_ids.issubset(set(ids))
