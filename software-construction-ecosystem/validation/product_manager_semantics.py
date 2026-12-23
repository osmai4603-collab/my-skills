"""Semantic invariants for the Product Manager role-local contracts.

These checks complement JSON Schema; they do not execute skills or certify behavior.
"""
from collections import defaultdict


def _duplicates(values):
    seen, dup = set(), set()
    for value in values:
        if value in seen:
            dup.add(value)
        seen.add(value)
    return sorted(dup)


def validate_product_brief(brief, control=None):
    errors = []
    hypotheses = brief.get("value_hypotheses", [])
    batches = brief.get("small_batches", [])
    hids = [x.get("hypothesis_id") for x in hypotheses]
    bids = [x.get("batch_id") for x in batches]
    if _duplicates(hids): errors.append("duplicate_hypothesis_id")
    if _duplicates(bids): errors.append("duplicate_batch_id")
    known = set(hids)
    for batch in batches:
        missing = sorted(set(batch.get("hypothesis_ids", [])) - known)
        if missing: errors.append(f"batch_unknown_hypothesis:{batch.get('batch_id')}:{','.join(missing)}")
    if brief.get("status") == "approved":
        if not isinstance(control, dict):
            errors.append("approved_brief_missing_control_record")
        else:
            if control.get("brief_id") != brief.get("brief_id"): errors.append("control_brief_id_mismatch")
            if control.get("brief_contract_version") != brief.get("contract_version"): errors.append("control_contract_version_mismatch")
            if control.get("lifecycle_state") != "approved": errors.append("control_not_approved")
            approval = control.get("approval") or {}
            if approval.get("decision") not in {"approved", "approved_with_conditions"}: errors.append("approval_decision_invalid")
            if not all(approval.get(k) for k in ("approver", "authority_ref", "scope_ref", "decided_at")):
                errors.append("approval_attribution_incomplete")
            rev = control.get("artifact_revision")
            if not isinstance(rev, int) or rev < 1: errors.append("control_revision_invalid")
    if control:
        if control.get("brief_id") != brief.get("brief_id"): errors.append("control_brief_id_mismatch")
        if control.get("lifecycle_state") != brief.get("status"): errors.append("control_lifecycle_state_mismatch")
        control_ref = f"ProductBriefControlRecord:{control.get('control_id')}"
        if control_ref not in brief.get("source_refs", []): errors.append("control_record_not_referenced_by_product_brief")
        measured = [x.get("hypothesis_id") for x in control.get("hypothesis_measurements", [])]
        if set(measured) - known: errors.append("control_unknown_hypothesis_measurement")
        if _duplicates(measured): errors.append("duplicate_control_hypothesis_measurement")
        if set(measured) != known: errors.append("control_hypothesis_measurement_coverage_incomplete")
    return errors


def validate_batch_plan(plan):
    errors = []
    features = plan.get("features", []); slices = plan.get("slices", []); batches = plan.get("batches", [])
    fids = [x.get("feature_id") for x in features]
    sids = [x.get("slice_id") for x in slices]
    bids = [x.get("batch_id") for x in batches]
    for label, values in (("feature", fids), ("slice", sids), ("batch", bids)):
        if _duplicates(values): errors.append(f"duplicate_{label}_id")
    feature_set, slice_set, batch_set = set(fids), set(sids), set(bids)
    feature_by_id = {x.get("feature_id"): x for x in features}
    for sl in slices:
        if sl.get("feature_id") not in feature_set: errors.append(f"slice_unknown_feature:{sl.get('slice_id')}")
        else:
            allowed_hypotheses = set(feature_by_id[sl.get("feature_id")].get("hypothesis_ids", []))
            if set(sl.get("hypothesis_ids", [])) - allowed_hypotheses: errors.append(f"slice_unknown_feature_hypothesis:{sl.get('slice_id')}")
    seq = [x.get("sequence") for x in batches]
    if len(seq) != len(set(seq)): errors.append("duplicate_batch_sequence")
    if seq and sorted(seq) != list(range(1, len(seq) + 1)): errors.append("non_contiguous_batch_sequence")
    assigned_slices = set()
    for batch in batches:
        missing = sorted(set(batch.get("slice_ids", [])) - slice_set)
        if missing: errors.append(f"batch_unknown_slice:{batch.get('batch_id')}")
        assigned_slices.update(batch.get("slice_ids", []))
        if batch.get("status") in {"selected", "approved"} and not batch.get("decision_ref"):
            errors.append(f"selected_batch_missing_decision:{batch.get('batch_id')}")
    if slice_set - assigned_slices: errors.append("unbatched_product_slice")
    graph = defaultdict(list)
    for dep in plan.get("dependencies", []):
        a, b = dep.get("from_batch_id"), dep.get("to_batch_id")
        if a not in batch_set or b not in batch_set:
            errors.append("dependency_unknown_batch")
            continue
        if a == b: errors.append("dependency_self_edge")
        graph[a].append(b)
        if dep.get("dependency_type") == "external_technical" and dep.get("status") == "confirmed":
            if not dep.get("technical_evidence_ref") or not dep.get("owner_role") or dep.get("owner_role") == "product-manager":
                errors.append("technical_dependency_confirmed_without_external_owner_evidence")
    # Directed cycle detection.
    visiting, visited = set(), set()
    def visit(node):
        if node in visiting: return True
        if node in visited: return False
        visiting.add(node)
        for nxt in graph[node]:
            if visit(nxt): return True
        visiting.remove(node); visited.add(node); return False
    if any(visit(n) for n in batch_set if n not in visited): errors.append("dependency_cycle")
    if plan.get("status") == "approved" and not plan.get("decision_ref"):
        errors.append("approved_plan_missing_decision_ref")
    return errors


def validate_backlog_item(item):
    errors = []
    status = item.get("status")
    if status == "selected" and (not item.get("selected_batch_refs") or not item.get("decision_ref")):
        errors.append("selected_backlog_item_missing_batch_or_decision")
    if status == "merged" and not item.get("merged_into"):
        errors.append("merged_item_missing_survivor")
    if status in {"deferred", "rejected", "superseded", "closed"} and not item.get("decision_reason"):
        errors.append("terminal_backlog_state_missing_reason")
    return errors


def validate_change_proposal(proposal, current_revision=None):
    errors = []
    if current_revision is not None and proposal.get("target_revision") != current_revision:
        errors.append("stale_product_brief_change_proposal")
    if proposal.get("approval_state") == "approved_for_application" and not proposal.get("decision_ref"):
        errors.append("approved_change_proposal_missing_decision")
    if proposal.get("approval_state") == "approved_for_application" and not proposal.get("decision_owner"):
        errors.append("approved_change_proposal_missing_decision_owner")
    return errors


def validate_outcome_review(record):
    errors = []
    if record.get("outcome_assessment") == "not_measured" and record.get("observed_result") is not None:
        errors.append("not_measured_contains_observed_result")
    if record.get("outcome_assessment") in {"supported", "weakened"} and not record.get("evidence_refs"):
        errors.append("outcome_conclusion_missing_evidence")
    return errors


def validate_business_acceptance(record):
    errors = []
    criteria = record.get("criteria_evaluations", [])
    for criterion in criteria:
        if criterion.get("evaluation_status") == "met" and not criterion.get("evidence_refs"):
            errors.append(f"met_criterion_missing_evidence:{criterion.get('criterion_id')}")
        if criterion.get("mandatory") and criterion.get("evaluation_status") == "not_applicable" and not criterion.get("rationale"):
            errors.append(f"mandatory_not_applicable_missing_rationale:{criterion.get('criterion_id')}")
    positive = record.get("recommendation") in {"recommend_accept", "recommend_conditional_accept"}
    mandatory = [c for c in criteria if c.get("mandatory")]
    if positive and any(c.get("evaluation_status") != "met" or not c.get("evidence_refs") for c in mandatory):
        errors.append("positive_recommendation_with_mandatory_gap")
    if record.get("recommendation") == "recommend_conditional_accept" and not record.get("conditions"):
        errors.append("conditional_recommendation_missing_owned_conditions")
    if record.get("recommendation") == "recommend_accept" and record.get("conditions"):
        errors.append("unexplained_conditions_on_unconditional_recommendation")
    decision_status = record.get("decision_status")
    if decision_status in {"accepted", "accepted_with_conditions"} and not record.get("decision_ref"):
        errors.append("business_decision_reference_missing")
    return errors


def validate_release_package(package):
    errors = []
    for key in ("technical_evidence_refs", "security_evidence_refs", "operational_evidence_refs"):
        if not isinstance(package.get(key), list): errors.append(f"release_package_missing_{key}")
    if not package.get("release_authority_ref"):
        errors.append("release_package_missing_external_authority")
    # Presence of the package is never itself a release decision.
    if any(k in package for k in ("release_authorized", "release_verdict", "qg_verdict")):
        errors.append("release_package_contains_forbidden_verdict")
    return errors
