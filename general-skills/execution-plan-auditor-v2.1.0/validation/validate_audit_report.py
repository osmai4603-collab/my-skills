#!/usr/bin/env python3
"""Fail-closed validator for Execution Plan Auditor 2.0.0 reports."""
from __future__ import annotations
import argparse, hashlib, json, sys
from pathlib import Path, PurePosixPath
from urllib.parse import urlparse
from typing import Any
try:
    from jsonschema import Draft202012Validator, FormatChecker
except ImportError as exc:
    print("ERROR: missing dependency 'jsonschema'. Install the pinned package requirements in an approved environment.", file=sys.stderr)
    raise SystemExit(2) from exc

BLOCKING_SEVERITIES={"CRITICAL","HIGH"}
NON_VERIFIED={"PARTIALLY_VERIFIED","NEEDS_VERIFICATION","NOT_ASSESSED","BLOCKED"}
UNVERIFIED_STATES={"NEEDS_VERIFICATION","NOT_ASSESSED","BLOCKED"}
GATES={f"PG{i}" for i in range(9)}

def load_json(path: Path) -> Any:
    try:
        with path.open('r',encoding='utf-8') as stream: return json.load(stream)
    except json.JSONDecodeError as exc:
        raise ValueError(f"invalid JSON at line {exc.lineno}, column {exc.colno}: {exc.msg}") from exc

def _within(path: Path, root: Path) -> bool:
    try: path.relative_to(root); return True
    except ValueError: return False

def _expected_mandatory(profile: str, criterion_id: str, policy: dict, change: dict | None) -> bool:
    p=policy['profiles'][profile]
    required=set(p.get('mandatory_criteria_ids',[]))
    if profile=='PLAN_CHANGE_IMPACT' and change:
        required.update(change.get('affected_criterion_ids',[]))
    return criterion_id in required

def validate(report: dict[str, Any], schema_path: Path, evidence_root: Path | None=None, previous_audit_path: Path | None=None, source_root: Path | None=None, source_snapshot_path: Path | None=None) -> list[str]:
    package_root=Path(__file__).resolve().parents[1]
    schema=load_json(schema_path); Draft202012Validator.check_schema(schema)
    errors=sorted(Draft202012Validator(schema,format_checker=FormatChecker()).iter_errors(report),key=lambda e:list(map(str,e.path)))
    out=[f"schema: {'.'.join(map(str,e.path)) or '<root>'}: {e.message}" for e in errors]
    catalog=load_json(package_root/'references/criteria-catalog.json')
    policy=load_json(package_root/'profiles/profile-policy.json')
    gate_document=load_json(package_root/'references/gate-criteria-map.json')
    gate_map=gate_document['gates']
    if gate_document.get('map_version')!='2.0.0' or set(gate_map)!=GATES:
        out.append('package: gate map version/content invalid; expected map 2.0.0 with PG0-PG8')
    catalog_by_id={c['criterion_id']:c for c in catalog['criteria']}
    known=set(catalog_by_id)
    if catalog.get('catalog_version')!='2.0.0' or policy.get('policy_version')!='2.0.0':
        out.append('package: criteria catalog/profile policy versions must both be 2.0.0')
    # Detect catalog-policy drift independently from the report.
    for cid, criterion in catalog_by_id.items():
        declared=set(criterion.get('mandatory_profiles',[]))
        expected_declared={pid for pid,pdata in policy.get('profiles',{}).items() if cid in set(pdata.get('mandatory_criteria_ids',[]))}
        if declared!=expected_declared:
            out.append(f"package: mandatory_profiles drift for {cid}: catalog={sorted(declared)} policy={sorted(expected_declared)}")
    profile=report.get('profile'); verdict=report.get('verdict'); readiness=report.get('readiness')
    if profile not in policy.get('profiles',{}):
        out.append(f"semantic: unknown/inactive profile {profile}")
        return out
    checks=report.get('checks',[]); findings=report.get('findings',[]); gates=report.get('planning_gates',[]); evidence=report.get('evidence_index',[])
    change=report.get('change_impact')
    check_ids=[c.get('criterion_id') for c in checks]
    if len(check_ids)!=len(set(check_ids)): out.append('semantic: duplicate criterion_id in checks')
    for cid in check_ids:
        if cid not in known: out.append(f"semantic: unknown criterion_id {cid}")
    expected=set(policy['profiles'][profile].get('mandatory_criteria_ids',[]))
    if profile=='PLAN_CHANGE_IMPACT' and isinstance(change,dict): expected.update(change.get('affected_criterion_ids',[]))
    missing=expected-set(check_ids)
    if missing: out.append('semantic: missing profile-mandatory criteria: '+', '.join(sorted(missing)))
    for check in checks:
        cid=check.get('criterion_id'); is_expected=_expected_mandatory(profile,cid,policy,change)
        if check.get('mandatory') is not is_expected:
            out.append(f"semantic: {cid} mandatory={check.get('mandatory')} contradicts authoritative profile policy (expected {is_expected})")
        if cid in catalog_by_id and profile not in catalog_by_id[cid].get('profile_constraints',[]):
            out.append(f"semantic: {cid} is outside allowed profile_constraints for {profile}")
        rationale=check.get('applicability_rationale','')
        if not isinstance(rationale,str) or len(rationale.strip())<20:
            out.append(f"semantic: {cid} must include a substantive applicability_rationale")
        applicability=check.get('applicability'); state=check.get('verification_status')
        if applicability=='NOT_APPLICABLE':
            if state!='NOT_APPLICABLE': out.append(f"semantic: {cid} is NOT_APPLICABLE but verification_status differs")
            if len(rationale.strip())<35: out.append(f"semantic: {cid} NOT_APPLICABLE rationale is too short to justify scope exclusion")
            if is_expected:
                na_refs=check.get('evidence_refs',[])
                if not na_refs: out.append(f"semantic: mandatory N/A criterion {cid} requires evidence supporting non-applicability")
                for eid in na_refs:
                    ev=next((x for x in evidence if x.get('evidence_id')==eid),None)
                    if not ev or cid not in ev.get('criterion_refs',[]) or ev.get('status')!='CURRENT' or ev.get('result')!='PASS':
                        out.append(f"semantic: N/A evidence for mandatory criterion {cid} must be CURRENT/PASS and explicitly reference the criterion")
        elif applicability=='APPLICABLE' and state=='NOT_APPLICABLE':
            out.append(f"semantic: {cid} is APPLICABLE but verification_status is NOT_APPLICABLE")

    finding_ids=[f.get('finding_id') for f in findings]
    if len(finding_ids)!=len(set(finding_ids)): out.append('semantic: duplicate finding_id')
    known_findings=set(finding_ids)
    evidence_ids=[e.get('evidence_id') for e in evidence]
    if len(evidence_ids)!=len(set(evidence_ids)): out.append('semantic: duplicate evidence_id')
    evidence_by_id={e.get('evidence_id'):e for e in evidence}
    # A CONFIRMED read-only claim must be backed by a separately inspectable,
    # hash-verified local verification record, not just a report boolean.
    scope=report.get('scope',{})
    snapshot_evidence=None; verification_evidence=None
    if scope.get('read_only_preservation')=='CONFIRMED':
        baseline_ref=scope.get('read_only_snapshot_ref')
        verification_ref=scope.get('read_only_verification_ref')
        snapshot_evidence=evidence_by_id.get(baseline_ref)
        verification_evidence=evidence_by_id.get(verification_ref)
        if not baseline_ref or not snapshot_evidence:
            out.append('semantic: CONFIRMED read-only preservation requires read_only_snapshot_ref to existing evidence')
        elif snapshot_evidence.get('evidence_type')!='SOURCE_TREE_SNAPSHOT' or snapshot_evidence.get('locator_type')!='LOCAL_PATH' or snapshot_evidence.get('status')!='CURRENT' or snapshot_evidence.get('result')!='PASS' or not snapshot_evidence.get('sha256'):
            out.append('semantic: source snapshot evidence must be SOURCE_TREE_SNAPSHOT and CURRENT/PASS local evidence with SHA-256')
        if not verification_ref or not verification_evidence:
            out.append('semantic: CONFIRMED read-only preservation requires read_only_verification_ref to existing evidence')
        elif verification_evidence.get('evidence_type')!='READ_ONLY_VERIFICATION' or verification_evidence.get('locator_type')!='LOCAL_PATH' or verification_evidence.get('status')!='CURRENT' or verification_evidence.get('result')!='PASS' or not verification_evidence.get('sha256'):
            out.append('semantic: read-only verification must be READ_ONLY_VERIFICATION and CURRENT/PASS local evidence with SHA-256')
        if verification_evidence and not verification_evidence.get('limitations'):
            out.append('semantic: read-only verification evidence must disclose method/limitations')
    elif scope.get('read_only_verification_ref') or scope.get('read_only_snapshot_ref'):
        out.append('semantic: read-only snapshot/verification refs are only valid when read_only_preservation is CONFIRMED')
    # Evidence integrity, freshness metadata and locator safety.
    for e in evidence:
        eid=e.get('evidence_id'); status=e.get('status'); loc=e.get('locator'); kind=e.get('locator_type')
        if status=='CURRENT':
            if not e.get('collected_at'): out.append(f"semantic: CURRENT evidence {eid} lacks collected_at")
            if not (e.get('source_revision') or e.get('sha256')): out.append(f"semantic: CURRENT evidence {eid} lacks source_revision or sha256")
        if kind=='URI' and status=='CURRENT':
            out.append(f"semantic: URI evidence {eid} cannot be CURRENT unless captured as a local inspected artifact")
        if kind=='LOCAL_PATH':
            if not isinstance(loc,str) or not loc or PurePosixPath(loc).is_absolute() or '..' in PurePosixPath(loc).parts or '\\' in loc:
                out.append(f"security: unsafe evidence locator for {eid}: {loc}")
            elif status=='CURRENT' and evidence_root is None:
                out.append(f"semantic: evidence_root is required to verify CURRENT local evidence {eid}")
            elif status=='CURRENT' and not e.get('sha256'):
                out.append(f"semantic: CURRENT local evidence {eid} must include sha256")
            elif evidence_root is not None:
                root=evidence_root.resolve()
                target=(root/loc).resolve()
                if not _within(target,root): out.append(f"security: evidence path escapes approved root: {eid}")
                elif not target.is_file(): out.append(f"semantic: local evidence file missing/not a file: {eid} ({loc})")
                elif e.get('sha256'):
                    actual=hashlib.sha256(target.read_bytes()).hexdigest()
                    if actual.lower()!=e['sha256'].lower():
                        out.append(f"semantic: evidence hash mismatch for {eid}")
                    elif e.get('evidence_type')=='READ_ONLY_VERIFICATION':
                        try:
                            proof=json.loads(target.read_text(encoding='utf-8'))
                            if not isinstance(proof,dict): raise ValueError('verification record root must be an object')
                            if proof.get('verification_schema_version')!='1.0.0' or proof.get('status')!='UNCHANGED':
                                out.append(f"semantic: read-only verification {eid} must be schema 1.0.0 with status UNCHANGED")
                            if not proof.get('root_name') or not proof.get('verified_at'):
                                out.append(f"semantic: read-only verification {eid} lacks root identity or verified_at")
                            if not proof.get('baseline_snapshot_sha256') or not proof.get('baseline_tree_sha256') or not proof.get('current_tree_sha256'):
                                out.append(f"semantic: read-only verification {eid} lacks snapshot/tree hashes")
                            if proof.get('baseline_tree_sha256')!=proof.get('current_tree_sha256') or any(proof.get(k) for k in ('added','removed','changed')):
                                out.append(f"semantic: read-only verification {eid} does not prove an unchanged input tree")
                            if e.get('source_revision')!=proof.get('current_tree_sha256'):
                                out.append(f"semantic: read-only verification {eid} source_revision must equal current_tree_sha256")
                        except (OSError,ValueError,UnicodeDecodeError) as exc:
                            out.append(f"semantic: cannot parse read-only verification evidence {eid}: {exc}")
        for cid in e.get('criterion_refs',[]):
            if cid not in check_ids: out.append(f"semantic: evidence {eid} references criterion absent from checks: {cid}")
        for fid in e.get('finding_refs',[]):
            if fid not in known_findings: out.append(f"semantic: evidence {eid} references unknown finding {fid}")
        for gid in e.get('gate_refs',[]):
            if gid not in GATES: out.append(f"semantic: evidence {eid} references unknown gate {gid}")

    if scope.get('read_only_preservation')=='CONFIRMED' and snapshot_evidence and verification_evidence:
        if evidence_root is not None and snapshot_evidence.get('locator_type')=='LOCAL_PATH':
            baseline_path=(evidence_root.resolve()/snapshot_evidence.get('locator','')).resolve()
            if _within(baseline_path,evidence_root.resolve()) and baseline_path.is_file():
                try:
                    baseline=json.loads(baseline_path.read_text(encoding='utf-8'))
                    if not isinstance(baseline,dict) or baseline.get('snapshot_version')!='1.0.0' or not isinstance(baseline.get('entries'),dict):
                        out.append('semantic: source tree snapshot evidence has invalid format')
                    else:
                        if baseline.get('tree_sha256')!=hashlib.sha256(json.dumps(baseline['entries'],ensure_ascii=False,sort_keys=True,separators=(',',':')).encode('utf-8')).hexdigest():
                            out.append('semantic: source tree snapshot inventory hash is invalid')
                        if snapshot_evidence.get('source_revision')!=baseline.get('tree_sha256'):
                            out.append('semantic: source snapshot evidence source_revision must equal tree_sha256')
                except (OSError,ValueError,UnicodeDecodeError) as exc:
                    out.append(f'semantic: cannot parse source tree snapshot evidence: {exc}')
        if evidence_root is not None and verification_evidence.get('locator_type')=='LOCAL_PATH':
            verification_path=(evidence_root.resolve()/verification_evidence.get('locator','')).resolve()
            if _within(verification_path,evidence_root.resolve()) and verification_path.is_file():
                try:
                    proof=json.loads(verification_path.read_text(encoding='utf-8'))
                    baseline_hash=snapshot_evidence.get('sha256')
                    baseline_tree=None
                    if evidence_root is not None:
                        baseline_path=(evidence_root.resolve()/snapshot_evidence.get('locator','')).resolve()
                        if baseline_path.is_file(): baseline_tree=load_json(baseline_path).get('tree_sha256')
                    if not isinstance(proof,dict) or proof.get('baseline_snapshot_sha256')!=baseline_hash:
                        out.append('semantic: read-only verification must reference the exact SOURCE_TREE_SNAPSHOT SHA-256')
                    if isinstance(proof,dict) and proof.get('baseline_tree_sha256')!=baseline_tree:
                        out.append('semantic: read-only verification baseline_tree_sha256 differs from source snapshot')
                except (OSError,ValueError,UnicodeDecodeError,AttributeError) as exc:
                    out.append(f'semantic: cannot cross-check read-only verification with source snapshot: {exc}')

    # Every VERIFIED criterion must be supported by current PASS evidence that explicitly names it.
    for c in checks:
        cid=c.get('criterion_id')
        if c.get('verification_status')=='VERIFIED' and c.get('applicability')=='APPLICABLE':
            refs=c.get('evidence_refs',[])
            if not refs: out.append(f"semantic: VERIFIED criterion {cid} has no evidence")
            valid=False
            for eid in refs:
                e=evidence_by_id.get(eid)
                if not e: out.append(f"semantic: {cid} references unknown evidence {eid}"); continue
                if cid not in e.get('criterion_refs',[]): out.append(f"semantic: evidence {eid} does not explicitly support criterion {cid}")
                if e.get('status')=='CURRENT' and e.get('result')=='PASS': valid=True
                if e.get('status')!='CURRENT' or e.get('result') in {'FAIL','UNKNOWN',None}:
                    out.append(f"semantic: VERIFIED criterion {cid} relies on stale/failed/unknown evidence {eid}")
            if refs and not valid: out.append(f"semantic: VERIFIED criterion {cid} has no CURRENT/PASS supporting evidence")
        for fid in c.get('finding_ids',[]):
            if fid not in known_findings: out.append(f"semantic: {cid} references unknown finding {fid}")

    # Gates must be supported by evidence which links both the gate and relevant criteria.
    gate_ids=[g.get('gate_id') for g in gates]
    if len(gate_ids)!=len(set(gate_ids)): out.append('semantic: duplicate planning gate')
    required_gates=set(policy['profiles'][profile].get('required_gates',[]))
    if profile=='PLAN_CHANGE_IMPACT' and isinstance(change,dict):
        required_gates.update(change.get('affected_gate_ids',[]))
    missing_gates=required_gates-set(gate_ids)
    if missing_gates:
        out.append('semantic: missing profile-required planning gates: '+', '.join(sorted(missing_gates)))
    for gid in gate_ids:
        if gid not in GATES: out.append(f'semantic: unknown planning gate {gid}')
    for g in gates:
        gid=g.get('gate_id')
        refs=g.get('evidence_refs',[])
        for eid in refs:
            e=evidence_by_id.get(eid)
            if not e: out.append(f"semantic: {gid} references unknown evidence {eid}"); continue
            if g.get('status')=='PASS':
                if gid not in e.get('gate_refs',[]): out.append(f"semantic: evidence {eid} is not explicitly linked to {gid}")
                if not set(e.get('criterion_refs',[])).intersection(set(gate_map.get(gid,[]))):
                    out.append(f"semantic: evidence {eid} does not support any criterion mapped to {gid}")
                if e.get('status')!='CURRENT' or e.get('result')!='PASS': out.append(f"semantic: {gid} PASS relies on non-current/non-PASS evidence {eid}")
        if g.get('status')=='PASS' and not refs: out.append(f"semantic: {gid} is PASS without evidence")
        if gid=='PG8' and g.get('status')=='PASS' and (not g.get('decision_authority') or not g.get('decision_reference')):
            out.append('semantic: PG8 PASS requires decision_authority and decision_reference')

    # Findings cross-links and hard blocker classification.
    for f in findings:
        fid=f.get('finding_id')
        if f.get('severity') in BLOCKING_SEVERITIES and f.get('blocking') is not True:
            out.append(f"semantic: {fid} severity {f.get('severity')} must be blocking")
        if f.get('blocking') is True and len(f.get('blocking_rationale','').strip())<20:
            out.append(f"semantic: blocking finding {fid} lacks substantive blocking_rationale")
        for eid in f.get('evidence_refs',[]):
            if eid not in evidence_by_id: out.append(f"semantic: {fid} references unknown evidence {eid}")
        for cid in f.get('criterion_ids',[]):
            if cid not in check_ids: out.append(f"semantic: {fid} references criterion absent from checks: {cid}")
            match=next((c for c in checks if c.get('criterion_id')==cid),None)
            if match and fid not in match.get('finding_ids',[]): out.append(f"semantic: finding/check cross-reference mismatch for {fid} and {cid}")
        for other in f.get('related_finding_ids',[]):
            if other not in known_findings: out.append(f"semantic: {fid} references unknown related finding {other}")
    blocking=[f for f in findings if f.get('blocking') is True or f.get('severity') in BLOCKING_SEVERITIES]

    # Profile semantics.
    if profile=='PLAN_CHANGE_IMPACT':
        if not isinstance(change,dict): out.append('semantic: PLAN_CHANGE_IMPACT requires change_impact record')
        else:
            if previous_audit_path is None:
                out.append('semantic: --previous-audit is required for PLAN_CHANGE_IMPACT to verify prior audit identity/hash')
            else:
                try:
                    prior_bytes=previous_audit_path.read_bytes()
                    if hashlib.sha256(prior_bytes).hexdigest().lower()!=change.get('previous_audit_sha256','').lower():
                        out.append('semantic: previous audit SHA-256 mismatch')
                    prior=json.loads(prior_bytes.decode('utf-8'))
                    if not isinstance(prior,dict):
                        out.append('semantic: previous audit root must be a JSON object')
                        prior={}
                    if prior.get('schema_version')!='2.0.0': out.append('semantic: previous audit must use report contract 2.0.0')
                    if prior.get('target_plan',{}).get('plan_id')!=report.get('target_plan',{}).get('plan_id'):
                        out.append('semantic: previous audit plan_id does not match current target plan')
                    if prior.get('target_plan',{}).get('plan_version')==report.get('target_plan',{}).get('plan_version'):
                        out.append('semantic: change-impact audit must reference a prior plan version, not the current version')
                except (OSError,ValueError,UnicodeDecodeError) as exc:
                    out.append(f'semantic: cannot verify previous audit: {exc}')
            for cid in change.get('affected_criterion_ids',[]):
                if cid not in known: out.append(f"semantic: unknown affected criterion {cid}")
            if not set(change.get('affected_criterion_ids',[])).issubset(set(check_ids)):
                out.append('semantic: every affected criterion must have a check')
    elif change is not None: out.append('semantic: change_impact is only allowed for PLAN_CHANGE_IMPACT')

    # Verdict invariants.
    if verdict in {'AUDIT_PASSED','AUDIT_PASSED_WITH_NONBLOCKING_FINDINGS'} and profile in {'FULL_PLAN_AUDIT','EXECUTION_HANDOFF_REVIEW'} and report.get('compatibility',{}).get('compatibility_status')!='COMPATIBLE':
        out.append('semantic: positive full/handoff verdict requires COMPATIBLE planner/contract status')
    if verdict=='AUDIT_PASSED':
        if findings: out.append('semantic: AUDIT_PASSED cannot be used while any finding remains')
        for cid in expected:
            c=next((x for x in checks if x.get('criterion_id')==cid),None)
            if c and c.get('applicability')=='APPLICABLE' and c.get('verification_status')!='VERIFIED':
                out.append(f"semantic: positive verdict requires mandatory criterion {cid} VERIFIED")
            if c and c.get('applicability')=='NOT_APPLICABLE' and c.get('verification_status')!='NOT_APPLICABLE':
                out.append(f"semantic: positive verdict has inconsistent applicability state for {cid}")
    if verdict=='AUDIT_PASSED_WITH_NONBLOCKING_FINDINGS':
        if not findings: out.append('semantic: nonblocking verdict must have at least one finding')
        if blocking: out.append('semantic: nonblocking verdict cannot contain blocking findings')
        if policy['profiles'][profile].get('positive_verdict_requires_all_mandatory_verified_or_justified_na'):
            for cid in expected:
                c=next((x for x in checks if x.get('criterion_id')==cid),None)
                if c and c.get('applicability')=='APPLICABLE' and c.get('verification_status')!='VERIFIED':
                    out.append(f"semantic: positive nonblocking verdict requires {cid} VERIFIED")
    if verdict=='AUDIT_FAILED' and not any(f.get('verification_status')=='VERIFIED' and (f.get('blocking') or f.get('severity') in BLOCKING_SEVERITIES) for f in findings):
        out.append('semantic: AUDIT_FAILED requires at least one verified blocking finding')
    if verdict=='AUDIT_BLOCKED' and not (report.get('scope',{}).get('sources_unavailable') or report.get('scope',{}).get('areas_not_assessed') or any(c.get('verification_status')=='BLOCKED' for c in checks) or report.get('compatibility',{}).get('compatibility_status')=='BLOCKED'):
        out.append('semantic: AUDIT_BLOCKED requires an explicit blocking condition')
    if verdict=='AUDIT_INCOMPLETE' and not (report.get('scope',{}).get('sources_unavailable') or report.get('scope',{}).get('areas_not_assessed') or any(c.get('verification_status') in NON_VERIFIED for c in checks)):
        out.append('semantic: AUDIT_INCOMPLETE requires declared unassessed/unverified scope')
    if profile=='DRAFT_PLAN_REVIEW' and verdict!='DRAFT_REVIEW_COMPLETE': out.append('semantic: DRAFT_PLAN_REVIEW must use DRAFT_REVIEW_COMPLETE verdict')
    if verdict=='DRAFT_REVIEW_COMPLETE' and profile!='DRAFT_PLAN_REVIEW': out.append('semantic: DRAFT_REVIEW_COMPLETE requires DRAFT_PLAN_REVIEW')
    if verdict=='DRAFT_REVIEW_COMPLETE' and readiness!='DRAFT_REVIEW_ONLY': out.append('semantic: DRAFT_REVIEW_COMPLETE requires DRAFT_REVIEW_ONLY')

    # Baseline readiness is a separate, fail-closed decision.
    if readiness=='PLAN_BASELINE_READY':
        if profile!='FULL_PLAN_AUDIT': out.append('semantic: baseline readiness requires FULL_PLAN_AUDIT')
        if not policy['profiles'][profile].get('baseline_readiness_allowed'): out.append('semantic: profile policy prohibits baseline readiness')
        if verdict not in {'AUDIT_PASSED','AUDIT_PASSED_WITH_NONBLOCKING_FINDINGS'}: out.append('semantic: baseline readiness requires a positive full-audit verdict')
        if report.get('compatibility',{}).get('compatibility_status')!='COMPATIBLE': out.append('semantic: baseline readiness requires COMPATIBLE planner/contract status')
        if report.get('scope',{}).get('read_only_preservation')!='CONFIRMED': out.append('semantic: baseline readiness requires confirmed read-only preservation')
        if not report.get('scope',{}).get('read_only_verification_ref') or evidence_root is None:
            out.append('semantic: baseline readiness requires a locally verified read-only preservation record and --evidence-root')
        if source_root is None or source_snapshot_path is None:
            out.append('semantic: baseline readiness requires --source-root and --source-snapshot for current-tree re-verification')
        elif snapshot_evidence and evidence_root is not None:
            try:
                expected_snapshot=(evidence_root.resolve()/snapshot_evidence.get('locator','')).resolve()
                if source_snapshot_path.resolve()!=expected_snapshot:
                    out.append('semantic: --source-snapshot must be the exact snapshot file referenced by read_only_snapshot_ref')
                baseline=load_json(source_snapshot_path)
                if not source_root.resolve().is_dir(): out.append('semantic: --source-root must be an existing directory')
                else:
                    from os import walk, readlink
                    current={}
                    for base,dirs,files in walk(source_root.resolve(),followlinks=False):
                        kept=[]
                        for d in dirs:
                            dp=Path(base)/d
                            if dp.is_symlink(): current[dp.relative_to(source_root.resolve()).as_posix()]={'type':'symlink','target':readlink(dp)}
                            else: kept.append(d)
                        dirs[:]=kept
                        for name in files:
                            fp=Path(base)/name; rel=fp.relative_to(source_root.resolve()).as_posix()
                            if fp.is_symlink(): current[rel]={'type':'symlink','target':readlink(fp)}
                            elif fp.is_file():
                                h=hashlib.sha256(fp.read_bytes()).hexdigest(); current[rel]={'type':'file','sha256':h,'size':fp.stat().st_size}
                    if baseline.get('root_name')!=source_root.resolve().name: out.append('semantic: source snapshot root_name differs from --source-root')
                    if baseline.get('entries')!=current: out.append('semantic: source tree changed after snapshot; baseline readiness is prohibited')
            except (OSError,ValueError,KeyError,TypeError,AttributeError) as exc:
                out.append(f'semantic: cannot re-verify source tree against snapshot: {exc}')
        if report.get('audit_context',{}).get('independent_review') is not True: out.append('semantic: baseline readiness requires an auditor independent of plan authorship')
        if report.get('scope',{}).get('sources_unavailable') or report.get('scope',{}).get('areas_not_assessed'):
            out.append('semantic: baseline readiness cannot coexist with unavailable sources or unassessed areas')
        if set(gate_ids)!=GATES: out.append('semantic: baseline readiness requires exactly PG0 through PG8')
        for gid in GATES:
            g=next((x for x in gates if x.get('gate_id')==gid),None)
            if not g or g.get('status')!='PASS' or not g.get('evidence_refs'):
                out.append(f"semantic: {gid} must be PASS with linked evidence for baseline readiness")
        for cid in expected:
            c=next((x for x in checks if x.get('criterion_id')==cid),None)
            if not c: continue
            if c.get('mandatory') is not True: out.append(f"semantic: mandatory criterion {cid} cannot be downgraded")
            if c.get('applicability')=='APPLICABLE' and c.get('verification_status')!='VERIFIED': out.append(f"semantic: mandatory criterion {cid} is not VERIFIED")
            if c.get('applicability')=='NOT_APPLICABLE' and (c.get('verification_status')!='NOT_APPLICABLE' or len(c.get('applicability_rationale',''))<35):
                out.append(f"semantic: mandatory criterion {cid} has an invalid NOT_APPLICABLE decision")
        if blocking: out.append('semantic: baseline readiness cannot coexist with blocking findings')
    elif profile=='DRAFT_PLAN_REVIEW' and readiness!='DRAFT_REVIEW_ONLY':
        out.append('semantic: DRAFT_PLAN_REVIEW must use DRAFT_REVIEW_ONLY readiness')
    elif profile in {'PLAN_CHANGE_IMPACT','EXECUTION_HANDOFF_REVIEW'}:
        if readiness!='NOT_DETERMINED':
            out.append(f"semantic: {profile} must use NOT_DETERMINED readiness; this scoped review cannot decide overall baseline readiness")
    if readiness in {'PLAN_BASELINE_NOT_READY','DRAFT_REVIEW_ONLY','NOT_DETERMINED'} and verdict in {'AUDIT_BLOCKED','AUDIT_FAILED','AUDIT_INCOMPLETE'} and readiness=='PLAN_BASELINE_READY':
        out.append('semantic: negative/uncertain verdict cannot claim baseline readiness')
    if report.get('execution_authorization') is not False: out.append('semantic: execution_authorization must always be false')

    # Summary must exactly reflect normalized report contents.
    summary=report.get('summary',{})
    expected_summary={
      'criteria_total':len(checks),
      'criteria_verified':sum(c.get('verification_status')=='VERIFIED' for c in checks),
      'criteria_partial':sum(c.get('verification_status')=='PARTIALLY_VERIFIED' for c in checks),
      'criteria_unverified':sum(c.get('verification_status') in UNVERIFIED_STATES for c in checks),
      'findings_total':len(findings),
      'critical_findings':sum(f.get('severity')=='CRITICAL' for f in findings),
      'high_findings':sum(f.get('severity')=='HIGH' for f in findings),
      'medium_findings':sum(f.get('severity')=='MEDIUM' for f in findings),
      'low_findings':sum(f.get('severity')=='LOW' for f in findings),
      'observation_findings':sum(f.get('severity')=='OBSERVATION' for f in findings)
    }
    for k,v in expected_summary.items():
        if summary.get(k)!=v: out.append(f"semantic: summary.{k}={summary.get(k)} but actual is {v}")
    return out

def main() -> int:
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('report',type=Path)
    parser.add_argument('--schema',type=Path,default=Path(__file__).resolve().parents[1]/'contracts'/'plan-audit-report.schema.json')
    parser.add_argument('--evidence-root',type=Path,help='Approved root for local evidence locators; required to validate LOCAL_PATH evidence.')
    parser.add_argument('--previous-audit',type=Path,help='Pinned prior v2.0.0 audit report; required for PLAN_CHANGE_IMPACT.')
    parser.add_argument('--source-root',type=Path,help='Source plan root to re-snapshot before accepting PLAN_BASELINE_READY.')
    parser.add_argument('--source-snapshot',type=Path,help='Exact pre-audit snapshot referenced by scope.read_only_snapshot_ref.')
    args=parser.parse_args()
    try:
        report=load_json(args.report)
        if not isinstance(report,dict): raise ValueError('report root must be a JSON object')
        diagnostics=validate(report,args.schema,args.evidence_root,args.previous_audit,args.source_root,args.source_snapshot)
    except (OSError,ValueError,KeyError,TypeError) as exc:
        print(f'ERROR: {exc}',file=sys.stderr); return 2
    if diagnostics:
        for item in diagnostics: print('ERROR: '+item)
        print(f'FAIL: {len(diagnostics)} diagnostic(s)'); return 1
    print('PASS: report schema, profile policy, evidence links, verdict invariants and readiness checks valid (0 errors)')
    return 0
if __name__=='__main__': raise SystemExit(main())
