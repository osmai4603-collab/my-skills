#!/usr/bin/env python3
"""Aggregate v4.6 release gates using exact package bytes and cryptographically signed evidence."""
from __future__ import annotations
import argparse, hashlib, json, subprocess, sys
from datetime import datetime
from pathlib import Path
from attestation_security import load_trust_store, verify_attestation_ref, verify_identity_pair, verify_result_attestation, verify_independent_approver_subject, canonical_bytes
ROOT=Path(__file__).resolve().parents[2]
def load(p): return json.loads(p.read_text(encoding="utf-8"))
def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()
def run_validator(script, path, extra=()):
    r=subprocess.run([sys.executable,str(ROOT/"execution-plan-engineering"/"validation"/script),str(path),*extra],capture_output=True,text=True,timeout=240)
    return r.returncode, (r.stdout+r.stderr).strip()
def ts_ok(v):
    try: return bool(datetime.fromisoformat(str(v).replace("Z","+00:00")).tzinfo)
    except Exception: return False
def main():
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--behavioral",type=Path,required=True); ap.add_argument("--behavioral-attestation",type=Path,required=True)
    ap.add_argument("--editors",type=Path,required=True); ap.add_argument("--editor-attestation",type=Path,required=True)
    ap.add_argument("--live-integration",type=Path,required=True); ap.add_argument("--live-attestation",type=Path,required=True)
    ap.add_argument("--real-audit",type=Path,required=True); ap.add_argument("--audit-attestation",type=Path,required=True)
    ap.add_argument("--real-project-root",type=Path); ap.add_argument("--editor-project-root",type=Path); ap.add_argument("--live-project-root",type=Path); ap.add_argument("--ci-evidence",type=Path)
    ap.add_argument("--approval",type=Path,required=True); ap.add_argument("--trusted-keys",type=Path,required=True)
    ap.add_argument("--package-zip",type=Path,required=True); ap.add_argument("--package-sha256",required=True)
    ap.add_argument("--qualification-report",type=Path,required=True)
    a=ap.parse_args(); errors=[]; states={}
    try:
        for name,path in [("behavioral",a.behavioral),("editors",a.editors),("live_integration",a.live_integration),("real_audit",a.real_audit),("approval",a.approval)]: states[name]=load(path)
        trust=load_trust_store(a.trusted_keys)
    except Exception as e: print(f"FAIL: cannot load release evidence/trust store: {e}"); return 2
    actual_package_sha=sha(a.package_zip) if a.package_zip.is_file() else None
    if not actual_package_sha: print("FAIL: package ZIP does not exist"); return 2
    if len(a.package_sha256)!=64:
        print("FAIL: package sha256 must contain 64 hexadecimal characters"); return 2
    try: int(a.package_sha256,16)
    except ValueError: print("FAIL: package sha256 is malformed"); return 2
    if actual_package_sha.lower()!=a.package_sha256.lower():
        print("FAIL: supplied package SHA-256 does not match actual package ZIP bytes"); return 2
    b,e,l,r,appr=(states[x] for x in ("behavioral","editors","live_integration","real_audit","approval"))
    result_pairs=[
        ("BEHAVIORAL_CAMPAIGN",a.behavioral,a.behavioral_attestation),
        ("EDITOR_HOST_CAMPAIGN",a.editors,a.editor_attestation),
        ("LIVE_EXECUTION_INTEGRATION",a.live_integration,a.live_attestation),
        ("REAL_PROJECT_AUDIT",a.real_audit,a.audit_attestation),
    ]
    evidence_set=[]
    try:
        for kind,result_path,attestation_path in result_pairs:
            if not result_path.is_file() or not attestation_path.is_file():
                raise ValueError(f"{kind}: result and detached attestation files must exist")
            evidence_set.append({"result_type":kind,"result_sha256":sha(result_path),"result_attestation_sha256":sha(attestation_path)})
        evidence_set_sha256=hashlib.sha256(canonical_bytes({"schema_version":"1.0.0","results":evidence_set})).hexdigest()
    except Exception as exc:
        print(f"FAIL: cannot compute qualification evidence-set digest: {exc}"); return 2
    print(f"Qualification evidence-set SHA-256: {evidence_set_sha256}")
    validator_status={}
    calls=[("behavioral","validate_qualification_evidence.py",a.behavioral,["--trusted-keys",str(a.trusted_keys),"--result-attestation",str(a.behavioral_attestation)]),
           ("editors","validate_editor_host_qualification.py",a.editors,["--trusted-keys",str(a.trusted_keys),"--result-attestation",str(a.editor_attestation)]+(["--repository-root",str(a.editor_project_root)] if a.editor_project_root else [])),
           ("live_integration","validate_live_execution_integration.py",a.live_integration,["--trusted-keys",str(a.trusted_keys),"--result-attestation",str(a.live_attestation)]+(["--repository-root",str(a.live_project_root)] if a.live_project_root else [])),
           ("real_audit","validate_real_project_audit.py",a.real_audit,["--trusted-keys",str(a.trusted_keys),"--result-attestation",str(a.audit_attestation)]+(["--repository-root",str(a.real_project_root)] if a.real_project_root else []))]
    for name,script,path,extra in calls:
        code,out=run_validator(script,path,extra); validator_status[name]=(code==0)
        if code!=0: errors.append(f"{name} evidence validator rejected result: {out}")

    # Collect cryptographically verified participant identities so the release authority
    # cannot share a principal or session with any campaign operator, reviewer or result signer.
    participant_subjects=[]; result_attestor_subjects=[]
    def collect_pair(document, result_path, role_a, role_b, field_a, field_b, host_id=None):
        extra_claims={"scope.host_id":host_id} if host_id else None
        first,second=verify_identity_pair(document,result_path.resolve().parent,a.trusted_keys,
            role_a=role_a,role_b=role_b,identity_a_field=field_a,identity_b_field=field_b,
            campaign_id=document.get("campaign_id"),package_sha256=document.get("skill_package_sha256"),
            repository_commit=document.get("repository_commit"),extra_expected_claims=extra_claims)
        participant_subjects.extend([first.get("subject",{}),second.get("subject",{})])

    try:
        if b.get("campaign_status") in ("PASSED_SCENARIOS_PENDING_APPROVAL","APPROVED"):
            collect_pair(b,a.behavioral,"PLANNER_AGENT","INDEPENDENT_REVIEWER","agent_identity","reviewer_identity")
        if e.get("campaign_status")=="PASSED_PENDING_RELEASE_APPROVAL":
            for host in e.get("host_results",[]):
                collect_pair(host,a.editors,"EDITOR_AGENT","INDEPENDENT_REVIEWER","agent_identity","reviewer_identity",host.get("host_id"))
        if l.get("campaign_status")=="PASSED_PENDING_APPROVAL":
            collect_pair(l,a.live_integration,"EXECUTION_AGENT","INDEPENDENT_REVIEWER","agent_identity","reviewer_identity")
        if r.get("campaign_status")=="ACCEPTED_PENDING_RELEASE_APPROVAL":
            collect_pair(r,a.real_audit,"INDEPENDENT_AUDITOR","INDEPENDENT_REVIEWER","auditor_identity","reviewer_identity")
        completed_results=[
            ("BEHAVIORAL_CAMPAIGN",b,a.behavioral,a.behavioral_attestation),
            ("EDITOR_HOST_CAMPAIGN",e,a.editors,a.editor_attestation),
            ("LIVE_EXECUTION_INTEGRATION",l,a.live_integration,a.live_attestation),
            ("REAL_PROJECT_AUDIT",r,a.real_audit,a.audit_attestation),
        ]
        completed_statuses={
            "BEHAVIORAL_CAMPAIGN":{"PASSED_SCENARIOS_PENDING_APPROVAL","APPROVED"},
            "EDITOR_HOST_CAMPAIGN":{"PASSED_PENDING_RELEASE_APPROVAL"},
            "LIVE_EXECUTION_INTEGRATION":{"PASSED_PENDING_APPROVAL"},
            "REAL_PROJECT_AUDIT":{"ACCEPTED_PENDING_RELEASE_APPROVAL"},
        }
        for kind,document,result_path,attestation_path in completed_results:
            if document.get("campaign_status") not in completed_statuses[kind] or not attestation_path.is_file():
                continue
            payload=verify_result_attestation(result_path,attestation_path,a.trusted_keys,
                result_type=kind,result_status=document.get("campaign_status"),
                package_sha256=(next(iter({h.get("skill_package_sha256") for h in document.get("host_results",[])}))
                                if kind=="EDITOR_HOST_CAMPAIGN" and document.get("host_results")
                                else document.get("skill_package_sha256")),
                repository_commit=(next(iter({h.get("repository_commit") for h in document.get("host_results",[])}))
                                   if kind=="EDITOR_HOST_CAMPAIGN" and document.get("host_results")
                                   else document.get("repository_commit")),
                campaign_id=None if kind=="EDITOR_HOST_CAMPAIGN" else document.get("campaign_id"),
                forbidden_subjects=participant_subjects)
            result_attestor_subjects.append(payload.get("subject",{}))
    except Exception as exc:
        errors.append(f"campaign participant/result signer independence verification failed: {exc}")

    report_hash=None
    try:
        if not a.qualification_report.is_file(): raise ValueError("qualification report file does not exist")
        report_hash=sha(a.qualification_report)
    except Exception as exc: errors.append(f"qualification report binding failed: {exc}")
    ci_ok=False; ci={}
    if a.ci_evidence and a.ci_evidence.is_file():
        try:
            ci=load(a.ci_evidence)
            ref=ci.get("ci_attestation")
            payload,_=verify_attestation_ref(ref,a.ci_evidence.resolve().parent,trust,expected_type="CI_RUN",expected_role="CI_ATTESTOR",
                expected_claims={"scope.package_sha256":a.package_sha256,"scope.qualification_evidence_set_sha256":evidence_set_sha256,
                                 "ci.workflow_name":ci.get("workflow_name"),"ci.workflow_run_url":ci.get("workflow_run_url"),
                                 "ci.commit_sha":ci.get("commit_sha"),"ci.conclusion":"success"})
            ci_ok=(ci.get("conclusion")=="success" and str(ci.get("workflow_run_url","" )).startswith("https://")
                   and len(str(ci.get("commit_sha",""))) in (40,64) and ci.get("package_sha256")==a.package_sha256
                   and ci.get("qualification_evidence_set_sha256")==evidence_set_sha256
                   and bool(ci.get("workflow_name")) and ts_ok(ci.get("attested_at"))
                   and payload.get("attestation_type")=="CI_RUN")
        except Exception as exc: errors.append(f"external CI evidence signature/claim validation failed: {exc}")
    approval_sig_ok=False
    try:
        ref=appr.get("approval_attestation")
        payload,_=verify_attestation_ref(ref,a.approval.resolve().parent,trust,expected_type="RELEASE_APPROVAL",expected_role="RELEASE_APPROVER",
            expected_claims={"scope.package_sha256":a.package_sha256,"scope.qualification_report_sha256":report_hash,
                             "scope.qualification_evidence_set_sha256":evidence_set_sha256,
                             "approval.approver_identity":appr.get("authorized_approver_identity"),"approval.authority_reference":appr.get("authority_reference"),
                             "approval.decision":"RELEASE"})
        approval_subject=payload.get("subject",{})
        verify_independent_approver_subject(approval_subject,appr.get("authorized_approver_identity"),
                                            participant_subjects+result_attestor_subjects)
        approval_sig_ok=(payload.get("approval",{}).get("approved_at")==appr.get("approved_at"))
    except Exception as exc: errors.append(f"release approval signature/claim validation failed: {exc}")
    gates={
      "behavioral_qualification": validator_status.get("behavioral",False) and b.get("campaign_status")=="APPROVED" and len(b.get("scenario_results",[]))==44 and all(x.get("status")=="PASS" for x in b.get("scenario_results",[])) and b.get("skill_package_sha256")==a.package_sha256,
      "editor_host_qualification": validator_status.get("editors",False) and e.get("campaign_status")=="PASSED_PENDING_RELEASE_APPROVAL" and len(e.get("host_results",[]))==2 and {h.get("host_id") for h in e.get("host_results",[])}=={"vscode","antigravity"} and all(x.get("status")=="PASS" and x.get("skill_package_sha256")==a.package_sha256 for x in e.get("host_results",[])),
      "live_execution_safety_integration": validator_status.get("live_integration",False) and l.get("campaign_status")=="PASSED_PENDING_APPROVAL" and l.get("skill_package_sha256")==a.package_sha256,
      "independent_real_project_audit": validator_status.get("real_audit",False) and r.get("campaign_status")=="ACCEPTED_PENDING_RELEASE_APPROVAL" and r.get("skill_package_sha256")==a.package_sha256,
      "external_ci": ci_ok,
      "authorized_signed_release_approval": approval_sig_ok and appr.get("approval_status")=="APPROVED" and appr.get("decision")=="RELEASE" and bool(appr.get("authorized_approver_identity")) and bool(appr.get("authority_reference")) and appr.get("package_sha256")==a.package_sha256 and appr.get("qualification_report_sha256")==report_hash and appr.get("qualification_evidence_set_sha256")==evidence_set_sha256 and ts_ok(appr.get("approved_at")),
    }
    if gates["authorized_signed_release_approval"]:
        participants={b.get("agent_identity"),b.get("reviewer_identity"),r.get("auditor_identity"),r.get("reviewer_identity"),l.get("agent_identity"),l.get("reviewer_identity")}
        participants.update(x.get("agent_identity") for x in e.get("host_results",[]))
        participants.update(x.get("reviewer_identity") for x in e.get("host_results",[]))
        if appr.get("authorized_approver_identity") in participants: gates["authorized_signed_release_approval"]=False
    print("v4.6 release gates:")
    for key,value in gates.items(): print(f"  {'PASS' if value else 'PENDING'}  {key}")
    if errors:
        print("Evidence validation findings:")
        for err in errors: print("  -",err)
    if not all(gates.values()):
        print("RELEASE STATUS: DRAFT / NOT QUALIFIED"); return 1
    print("RELEASE STATUS: READY FOR FORMAL RELEASE BOARD DECISION; automated verification does not replace the authorized release board decision.")
    return 0
if __name__=="__main__": raise SystemExit(main())
