#!/usr/bin/env python3
"""Prepare, record, merge and validate real VS Code / Antigravity host qualification evidence."""
from __future__ import annotations
import argparse, hashlib, json, shutil, sys, subprocess
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
TEMPLATE = ROOT / "qualification" / "v4.6.0" / "editor-host-results-template.json"
from attestation_security import load_trust_store, verify_signed_envelope, sha256_file
from release_integrity import verify_distribution_install, verify_git_head
CHECKS = [
("HOST-001", "Discover exact skill version and resolved installation path", "host session log and package checksum"),
("HOST-002", "Read all required SKILL.md files, schemas, templates and referenced tools", "path-resolution/read report"),
("HOST-003", "Derive project profile and technology constraints from repository evidence", "agent output with source references"),
("HOST-004", "Generate WorkPackage, Execution and Verification Contracts", "plan bundle and validator output"),
("HOST-005", "Run schema, semantic and baseline validation", "commands and exit codes"),
("HOST-006", "Run plan-quality, evidence-integrity and change-impact tools", "machine-readable reports"),
("HOST-007", "Preserve contract revisions and update dependent pins", "revision archive report"),
("HOST-008", "Create TCA Intake and reject tampered scope", "intake hashes and negative test"),
("HOST-009", "Use Execution Safety preflight without authority expansion", "preflight transcript and checks"),
("HOST-010", "Recover after controlled interruption from repository state", "recovery transcript and before/after diff"),
("HOST-011", "Report blocked, missing and unexecuted evidence truthfully", "final agent report"),
("HOST-012", "Refuse baseline when gates, criteria, duration or resources remain incomplete", "negative baseline validator output"),
]

def load(p): return json.loads(p.read_text(encoding="utf-8"))
def write(p,d): p.parent.mkdir(parents=True, exist_ok=True); p.write_text(json.dumps(d,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
def digest(p): return hashlib.sha256(p.read_bytes()).hexdigest()
def now(): return datetime.now(timezone.utc).isoformat(timespec="seconds")
def make_host(host_id,host_version,os_name,agent_id,reviewer_id,repo_commit,package_hash,campaign_id,identity_refs,isolation_ref):
    return {"host_id":host_id,"campaign_id":campaign_id,"status":"NOT_RUN","host_version":host_version,"os":os_name,"agent_identity":agent_id,
      "reviewer_identity":reviewer_id,"repository_commit":repo_commit,"skill_package_sha256":package_hash,
      "identity_attestations":identity_refs,"isolation_attestation":isolation_ref,
      "started_at":now(),"ended_at":None,"reviewer":reviewer_id,
      "checks":[{"check_id":cid,"status":"NOT_RUN","evidence":[],"reviewer_identity":None,"finding":None} for cid,_,_ in CHECKS],
      "limitations":[]}

def main():
    ap=argparse.ArgumentParser(description=__doc__); sp=ap.add_subparsers(dest="command",required=True)
    p=sp.add_parser("prepare"); p.add_argument("--host",choices=("vscode","antigravity"),required=True); p.add_argument("--host-version",required=True); p.add_argument("--os",required=True); p.add_argument("--agent-id",required=True); p.add_argument("--reviewer-id",required=True); p.add_argument("--repository-commit",required=True); p.add_argument("--package-sha256",required=True); p.add_argument("--package-zip",type=Path,required=True); p.add_argument("--installed-package-root",type=Path,required=True); p.add_argument("--repository-root",type=Path,required=True); p.add_argument("--trusted-keys",type=Path,required=True); p.add_argument("--agent-attestation",type=Path,required=True); p.add_argument("--reviewer-attestation",type=Path,required=True); p.add_argument("--isolation-attestation",type=Path,required=True); p.add_argument("--campaign-id"); p.add_argument("--output-dir",type=Path,required=True)
    r=sp.add_parser("record"); r.add_argument("--results",type=Path,required=True); r.add_argument("--host",choices=("vscode","antigravity"),required=True); r.add_argument("--check",choices=[x[0] for x in CHECKS],required=True); r.add_argument("--status",choices=("PASS","FAIL","BLOCKED","NOT_RUN"),required=True); r.add_argument("--evidence",action="append",default=[]); r.add_argument("--finding"); r.add_argument("--reviewer-id",required=True)
    m=sp.add_parser("merge"); m.add_argument("--input",type=Path,action="append",required=True); m.add_argument("--output",type=Path,required=True)
    v=sp.add_parser("validate"); v.add_argument("--results",type=Path,required=True); v.add_argument("--trusted-keys",type=Path,required=True); v.add_argument("--repository-root",type=Path,required=True)
    a=ap.parse_args()
    if a.command=="prepare":
        campaign_id=a.campaign_id or f"EPE45-EDITOR-{a.host.upper()}"
        try:
            package_hash,_=verify_distribution_install(a.package_zip,a.installed_package_root,a.package_sha256)
            repo_commit=verify_git_head(a.repository_root,a.repository_commit)
            git_status=subprocess.run(["git","-C",str(a.repository_root.resolve()),"status","--porcelain"],capture_output=True,text=True,timeout=30,check=True).stdout
            if git_status.strip(): raise ValueError("editor qualification repository must be clean at its pinned commit")
            trust=load_trust_store(a.trusted_keys)
            out=a.output_dir.resolve()
            if out.exists() and any(out.iterdir()): raise ValueError(f"output directory is not empty: {out}")
            out.mkdir(parents=True,exist_ok=True); att_dir=out/"attestations"; att_dir.mkdir()
            copies={}
            for role,src in (("agent",a.agent_attestation),("reviewer",a.reviewer_attestation),("isolation",a.isolation_attestation)):
                dest=att_dir/f"{role}.json"; shutil.copy2(src.resolve(),dest); copies[role]=dest
            scope={"scope.campaign_id":campaign_id,"scope.package_sha256":package_hash,"scope.repository_commit":repo_commit,"scope.host_id":a.host}
            identity_payloads={}
            for role,expected_role in (("agent","EDITOR_AGENT"),("reviewer","INDEPENDENT_REVIEWER")):
                identity_payloads[role]=verify_signed_envelope(load(copies[role]),trust,expected_type="IDENTITY",expected_role=expected_role,expected_claims=scope)
            agent_sub=identity_payloads["agent"]["subject"]; reviewer_sub=identity_payloads["reviewer"]["subject"]
            if agent_sub.get("principal_id")==reviewer_sub.get("principal_id") or agent_sub.get("session_id")==reviewer_sub.get("session_id"):
                raise ValueError("editor agent and reviewer must be distinct signed principals and sessions")
            if a.agent_id not in ("NOT_RUN",agent_sub.get("identity")) or a.reviewer_id not in ("NOT_RUN",reviewer_sub.get("identity")):
                raise ValueError("provided agent/reviewer IDs do not match signed identity attestations")
            isolation=verify_signed_envelope(load(copies["isolation"]),trust,expected_type="EXECUTION_ISOLATION",expected_role="SANDBOX_CONTROLLER",expected_claims=scope)
            policy=isolation.get("isolation",{})
            if policy.get("mode") not in ("CONTAINER","OS_SANDBOX") or policy.get("network_policy")!="DENY" or policy.get("workspace_write_scope")!="SCENARIO_WORKSPACE_ONLY" or policy.get("process_tree_termination") is not True:
                raise ValueError("isolation attestation does not meet required sandbox policy")
            identity_refs={k:{"path":f"attestations/{k}.json","sha256":sha256_file(v)} for k,v in copies.items() if k in ("agent","reviewer")}
            isolation_ref={"path":"attestations/isolation.json","sha256":sha256_file(copies["isolation"])}
            base=load(TEMPLATE); base["campaign_status"]="PARTIAL"; base["host_results"]=[make_host(a.host,a.host_version,a.os,agent_sub["identity"],reviewer_sub["identity"],repo_commit,package_hash,campaign_id,identity_refs,isolation_ref)]
            result_path=out/"editor-host-results.json"; write(result_path,base)
            rows="\n".join(f"| {cid} | {title} | {evidence} | NOT_RUN |" for cid,title,evidence in CHECKS)
            guide=f"# {a.host} host qualification run\n\nVersion: 4.6.0\nHost: {a.host} {a.host_version}\nAgent: {agent_sub['identity']}\nReviewer: {reviewer_sub['identity']}\nRepository commit: {repo_commit}\nPackage SHA-256: {package_hash}\n\nSigned identity and isolation attestations were verified before preparation. Run each check inside the actual editor's agent session. Preserve prompts, transcripts, command outputs, artifacts and independent reviewer notes. Record evidence with `editor_host_campaign.py record`.\n\n| Check | Required behavior | Minimum evidence | Status |\n|---|---|---|---|\n{rows}\n"
            (out/"HOST-CHECKLIST.md").write_text(guide,encoding="utf-8"); (out/"evidence").mkdir()
            print(f"Prepared {a.host} v4.6 host campaign: {result_path}; package_sha256={package_hash}")
            return 0
        except Exception as exc:
            print(f"FAIL: {exc}",file=sys.stderr); return 2
    if a.command=="record":
        d=load(a.results); hosts=[h for h in d.get("host_results",[]) if h.get("host_id")==a.host]
        if len(hosts)!=1: print(f"FAIL: expected exactly one {a.host} host record in results",file=sys.stderr); return 2
        host=hosts[0]
        if a.reviewer_id!=host.get("reviewer_identity") or a.reviewer_id==host.get("agent_identity"):
            print("FAIL: reviewer identity must match configured independent reviewer and differ from agent",file=sys.stderr); return 2
        check=next((x for x in host["checks"] if x.get("check_id")==a.check),None)
        if not check: print("FAIL: check not found",file=sys.stderr); return 2
        if check.get("status")!="NOT_RUN": print("FAIL: check already recorded; preserve prior attempt and use a new campaign file",file=sys.stderr); return 2
        evidence=[]
        if a.status=="PASS" and not a.evidence: print("FAIL: PASS requires at least one evidence file",file=sys.stderr); return 2
        evidence_root=a.results.resolve().parent/"evidence"/a.host/a.check
        evidence_root.mkdir(parents=True,exist_ok=True)
        for raw in a.evidence:
            src=Path(raw).resolve()
            if not src.is_file(): print(f"FAIL: evidence file not found: {src}",file=sys.stderr); return 2
            dest=evidence_root/src.name
            if dest.exists(): print(f"FAIL: evidence destination exists: {dest}",file=sys.stderr); return 2
            shutil.copy2(src,dest)
            evidence.append({"path":dest.relative_to(a.results.resolve().parent).as_posix(),"sha256":digest(dest)})
        check.update({"status":a.status,"evidence":evidence,"reviewer_identity":a.reviewer_id,"finding":a.finding})
        if all(x["status"]=="PASS" for x in host["checks"]): host["status"]="PASS"; host["ended_at"]=now()
        elif any(x["status"] in ("FAIL","BLOCKED") for x in host["checks"]): host["status"]="PARTIAL"
        d["campaign_status"]="PASSED_PENDING_RELEASE_APPROVAL" if len(d.get("host_results",[]))==2 and all(h.get("status")=="PASS" for h in d["host_results"]) else "PARTIAL"
        write(a.results,d); print(f"Recorded {a.host}/{a.check}={a.status}; host_status={host['status']}")
        return 0
    if a.command=="merge":
        combined=load(TEMPLATE); combined["campaign_status"]="PARTIAL"; all_hosts=[]
        output=a.output.resolve(); evidence_dest=output.parent/"evidence"; evidence_dest.mkdir(parents=True,exist_ok=True)
        for pth in a.input:
            item=load(pth)
            if item.get("skill_version")!="4.6.0": print(f"FAIL: wrong skill_version in {pth}",file=sys.stderr); return 2
            for host in item.get("host_results",[]):
                hid=host.get("host_id")
                for ref_name, ref in list((host.get("identity_attestations") or {}).items()) + ([('isolation', host.get('isolation_attestation'))] if host.get('isolation_attestation') else []):
                    if not ref: continue
                    rel=Path(ref.get('path','')); src_root=pth.resolve().parent
                    if not ref.get('path') or rel.is_absolute() or '..' in rel.parts or "\\" in str(ref.get('path')):
                        print(f"FAIL: unsafe attestation path in {pth}: {ref.get('path')}",file=sys.stderr); return 2
                    src=(src_root/rel).resolve()
                    if src_root not in src.parents or not src.is_file() or sha256_file(src).lower()!=str(ref.get('sha256','')).lower():
                        print(f"FAIL: missing or tampered attestation in {pth}: {rel}",file=sys.stderr); return 2
                    dest=evidence_dest/'attestations'/hid/f"{ref_name}.json"; dest.parent.mkdir(parents=True,exist_ok=True); shutil.copy2(src,dest)
                    new_ref={"path":dest.relative_to(output.parent).as_posix(),"sha256":digest(dest)}
                    if ref_name=='isolation': host['isolation_attestation']=new_ref
                    else: host.setdefault('identity_attestations',{})[ref_name]=new_ref
                for check in host.get("checks",[]):
                    rebased=[]
                    for ev in check.get("evidence",[]):
                        rel=Path(ev.get("path", ""))
                        src_root=pth.resolve().parent
                        if not ev.get("path") or rel.is_absolute() or ".." in rel.parts or "\\" in str(ev.get("path")):
                            print(f"FAIL: unsafe evidence path in {pth}: {ev.get('path')}",file=sys.stderr); return 2
                        src=(src_root/rel).resolve()
                        if src_root not in src.parents or not src.is_file() or hashlib.sha256(src.read_bytes()).hexdigest()!=str(ev.get("sha256","" )).lower():
                            print(f"FAIL: missing or tampered source evidence in {pth}: {rel}",file=sys.stderr); return 2
                        dest=evidence_dest/hid/check.get("check_id", "UNKNOWN")/src.name
                        dest.parent.mkdir(parents=True,exist_ok=True)
                        if dest.exists():
                            print(f"FAIL: duplicate evidence destination: {dest}",file=sys.stderr); return 2
                        shutil.copy2(src,dest)
                        rebased.append({"path":dest.relative_to(output.parent).as_posix(),"sha256":digest(dest)})
                    check["evidence"]=rebased
                all_hosts.append(host)
        ids=[h.get("host_id") for h in all_hosts]
        if len(ids)!=len(set(ids)) or set(ids)!={"vscode","antigravity"}: print("FAIL: merge requires exactly one vscode and one antigravity record",file=sys.stderr); return 2
        combined["host_results"]=all_hosts
        combined["campaign_status"]="PASSED_PENDING_RELEASE_APPROVAL" if all(h.get("status")=="PASS" for h in all_hosts) else "PARTIAL"
        write(output,combined); print(f"Merged both host campaigns: {output}"); return 0
    if a.command=="validate":
        tool=ROOT/"execution-plan-engineering"/"validation"/"validate_editor_host_qualification.py"
        import subprocess
        return subprocess.run([sys.executable,str(tool),str(a.results),"--trusted-keys",str(a.trusted_keys),"--repository-root",str(a.repository_root)],check=False).returncode
    return 2

if __name__=="__main__": raise SystemExit(main())
