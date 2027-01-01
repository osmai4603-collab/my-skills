#!/usr/bin/env python3
"""Fail-closed validator for v4.9 Security Assurance Records."""
from __future__ import annotations
import argparse, hashlib, json, subprocess, sys
from pathlib import Path
from typing import Any
try:
    from jsonschema import Draft202012Validator, FormatChecker
except ImportError:
    print("ERROR: install jsonschema>=4.18,<5", file=sys.stderr); raise SystemExit(2)
ROOT = Path(__file__).resolve().parents[1]
EPE_VALIDATION = ROOT.parent / "execution-plan-engineering" / "validation"
if str(EPE_VALIDATION) not in sys.path: sys.path.insert(0, str(EPE_VALIDATION))
if str(Path(__file__).resolve().parent) not in sys.path: sys.path.insert(0, str(Path(__file__).resolve().parent))
from path_policy import normalize_relative, validate_pattern, policy_check, reject_symlink_components
from attestation_security import load_trust_store, verify_signed_envelope, sha256_file, parse_time
SCHEMA = ROOT / "contracts" / "security-assurance-record.schema.json"
AUDIT_SCHEMA = ROOT / "contracts" / "schemas" / "filesystem-write-audit.schema.json"
APPROVAL_SCHEMA = ROOT / "contracts" / "schemas" / "execution-approval-attestation.schema.json"
WORKSPACE_SCHEMA = ROOT / "contracts" / "schemas" / "execution-workspace-attestation.schema.json"

def read(path: Path) -> Any:
    return json.loads(path.read_text(encoding="utf-8"))
def digest(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()
def safe_file(root: Path, relative: str) -> Path:
    p = reject_symlink_components(root, relative)
    if not p.is_file(): raise ValueError(f"file does not exist: {relative}")
    return p
def git_inventory(root: Path) -> tuple[str, set[str]]:
    head = subprocess.run(["git", "-C", str(root), "rev-parse", "HEAD"], capture_output=True, text=True, check=True, timeout=15).stdout.strip()
    raw = subprocess.run(["git", "-C", str(root), "status", "--porcelain=v1", "-z", "--untracked-files=all", "--no-renames"], capture_output=True, check=True, timeout=15).stdout
    paths=set()
    for item in raw.split(b"\x00"):
        if not item: continue
        if len(item)<4 or item[2:3]!=b" ": raise ValueError("unrecognized Git porcelain status")
        paths.add(normalize_relative(item[3:].decode("utf-8")))
    return head, paths

def validate(doc: dict[str, Any], evidence_root: Path, workspace_root: Path, trusted_keys: Path | None, execution_record_path: Path | None) -> list[str]:
    errors=[]
    for e in Draft202012Validator(read(SCHEMA), format_checker=FormatChecker()).iter_errors(doc):
        loc=".".join(map(str,e.absolute_path)) or "$"; errors.append(f"schema {loc}: {e.message}")
    if errors: return errors
    # Pin the supplemental record to the byte-exact base Execution Record.
    rec_ref=doc["execution_record_ref"]
    record_path=execution_record_path or safe_file(evidence_root, rec_ref["path"])
    if digest(record_path).lower()!=rec_ref["sha256"].lower(): errors.append("Execution Record SHA-256 mismatch")
    try:
        base=read(record_path)
        if base.get("record_id") != rec_ref["record_id"]: errors.append("Execution Record ID mismatch")
        if base.get("plan_id") != doc["plan_ref"]["plan_id"] or base.get("plan_version") != doc["plan_ref"]["plan_version"]: errors.append("plan pin differs from Execution Record")
        if base.get("work_package_id") != doc["work_package_ref"]["id"]: errors.append("WorkPackage pin differs from Execution Record")
    except Exception as exc: errors.append(f"cannot resolve base Execution Record: {exc}")
    # Validate patterns before applying any path policy.
    scope=doc["write_scope"]
    for pat in scope.get("allow",[])+scope.get("deny",[]):
        try: validate_pattern(pat)
        except Exception as exc: errors.append(f"invalid write-scope pattern {pat!r}: {exc}")
    for item in doc["protected_resources"]:
        for pat in item.get("path_patterns",[]):
            try: validate_pattern(pat)
            except Exception as exc: errors.append(f"invalid protected-resource pattern {pat!r}: {exc}")
    allowed=doc["allowed_actions"]; allowed_ids=[x["action_id"] for x in allowed]
    prohibited_ids=[x["action_id"] for x in doc["prohibited_actions"]]
    gates={x["action_id"]:x for x in doc["approval_gates"]}
    if len(allowed_ids)!=len(set(allowed_ids)): errors.append("duplicate allowed action_id")
    if len(prohibited_ids)!=len(set(prohibited_ids)): errors.append("duplicate prohibited action_id")
    if set(allowed_ids)&set(prohibited_ids): errors.append("action cannot be both allowed and prohibited")
    if len(gates)!=len(doc["approval_gates"]): errors.append("duplicate approval gate for action_id")
    amap={x["action_id"]:x for x in allowed}
    for aid,gate in gates.items():
        if aid not in amap or amap[aid].get("approval_required") is not True: errors.append(f"approval gate {gate['gate_id']} must bind an allowed approval-required action")
    for x in allowed:
        if x.get("approval_required") and x["action_id"] not in gates: errors.append(f"approval-required action has no gate: {x['action_id']}")
    events=doc["action_events"]; event_ids=[x["action_execution_id"] for x in events]
    if len(event_ids)!=len(set(event_ids)): errors.append("duplicate action_execution_id")
    event_map={x["action_execution_id"]:x for x in events}
    for event in events:
        aid=event["action_id"]
        if aid not in amap: errors.append(f"performed action is not allowed: {aid}")
        if aid in prohibited_ids: errors.append(f"performed action is prohibited: {aid}")
    # Verify approvals from an external trust store; no path-based or textual approval can expand scope.
    attestations={x["approval_id"]:x for x in doc["approval_attestations"]}
    if len(attestations)!=len(doc["approval_attestations"]): errors.append("duplicate approval_id")
    refs={ref for event in events for ref in event["approval_refs"]}
    if refs-set(attestations): errors.append("action event references missing approval attestation")
    trust=None
    if refs or doc["assurance_level"]=="HIGH":
        if not trusted_keys: errors.append("trusted keys are required for signed approvals or HIGH assurance")
        else:
            try: trust=load_trust_store(trusted_keys)
            except Exception as exc: errors.append(f"cannot load trusted keys: {exc}")
    payloads={}
    if trust:
        for aid,row in attestations.items():
            try:
                f=safe_file(evidence_root,row["path"])
                if digest(f).lower()!=row["sha256"].lower(): raise ValueError("approval SHA-256 mismatch")
                envelope=read(f)
                approval_schema=read(APPROVAL_SCHEMA)
                schema_errors=list(Draft202012Validator(approval_schema,format_checker=FormatChecker()).iter_errors(envelope))
                if schema_errors: raise ValueError("approval schema invalid: "+"; ".join(x.message for x in schema_errors))
                payload=verify_signed_envelope(envelope,trust,expected_type="EXECUTION_APPROVAL",expected_role="EXECUTION_APPROVER")
                scope_claim=payload.get("scope",{})
                if scope_claim.get("approval_id")!=aid or scope_claim.get("decision")!="APPROVE": raise ValueError("approval ID/decision mismatch")
                if scope_claim.get("work_package_ref")!=doc["work_package_ref"]: raise ValueError("approval WorkPackage pin mismatch")
                if scope_claim.get("execution_contract_ref")!=doc["execution_contract_ref"]: raise ValueError("approval Execution Contract pin mismatch")
                subject=payload.get("subject",{})
                if subject.get("identity")==doc["executor"].get("identity") or (doc["executor"].get("principal_id") and subject.get("principal_id")==doc["executor"].get("principal_id")) or (doc["executor"].get("session_id") and subject.get("session_id")==doc["executor"].get("session_id")):
                    raise ValueError("approver must be independent from executor")
                key_record=trust.get(envelope.get("signature",{}).get("key_id"),{})
                approved_policies=set(key_record.get("approval_policy_refs",[]))
                if scope_claim.get("approval_policy_ref") not in approved_policies and "*" not in approved_policies:
                    raise ValueError("signing key is not trusted for this approval policy")
                payloads[aid]=payload
            except Exception as exc: errors.append(f"approval {aid}: {exc}")
    # Bind every change to a performed action and apply path policy to source + destination.
    changes=doc["changes"]; change_ids=[x["change_id"] for x in changes]
    if len(change_ids)!=len(set(change_ids)): errors.append("duplicate change_id")
    change_map={x["change_id"]:x for x in changes}
    output_by_change={}
    for output in doc["outputs"]:
        if output["change_id"] not in change_map: errors.append(f"output references unknown change_id: {output['change_id']}")
        output_by_change.setdefault(output["change_id"],[]).append(output)
    for ch in changes:
        event=event_map.get(ch["action_execution_id"])
        if event is None: errors.append(f"change {ch['change_id']} references unknown action_execution_id")
        elif event["action_id"]!=ch["action_id"]: errors.append(f"change {ch['change_id']} action_id differs from linked event")
        if ch["action_id"] not in amap: errors.append(f"change {ch['change_id']} action_id is not allowed")
        refs_ch=set(ch["approval_refs"])
        if event and refs_ch!=set(event["approval_refs"]): errors.append(f"change {ch['change_id']} approval refs differ from action event")
        signed_grant=False
        for approval_id in refs_ch:
            payload=payloads.get(approval_id,{}); sc=payload.get("scope",{})
            gate=gates.get(ch["action_id"])
            if not gate or sc.get("approval_policy_ref")!=gate["approval_policy_ref"] or ch["action_id"] not in sc.get("action_ids",[]):
                errors.append(f"approval {approval_id} does not authorize exact action/policy")
            for grant in sc.get("scope_grants",[]):
                if grant.get("action_id")==ch["action_id"]:
                    try:
                        if grant.get("operations") and ch["operation"] in grant["operations"] and __import__('path_policy').matches(ch["resource"],[grant.get("path_pattern","")]): signed_grant=True
                    except Exception: pass
        if amap.get(ch["action_id"],{}).get("approval_required") and not refs_ch: errors.append(f"approval-required action has no signed reference: {ch['action_id']}")
        for path in [ch["resource"]]+([ch["source_resource"]] if ch.get("source_resource") else []):
            try:
                errors.extend(policy_check(path,ch["operation"],scope,doc["protected_resources"],allow_scope_expansion=signed_grant))
                reject_symlink_components(workspace_root,path)
            except Exception as exc: errors.append(f"change {ch['change_id']} path {path}: {exc}")
        if ch["operation"] in ("MOVE","RENAME") and not ch.get("source_resource"): errors.append(f"{ch['operation']} requires source_resource")
        if ch["operation"] in ("CREATE","MODIFY","MOVE","RENAME") and not output_by_change.get(ch["change_id"]): errors.append(f"file-producing change has no output record: {ch['change_id']}")
    # Verify output paths and exact file content hashes.
    output_ids=[x["output_id"] for x in doc["outputs"]]
    if len(output_ids)!=len(set(output_ids)): errors.append("duplicate output_id")
    for out in doc["outputs"]:
        ch=change_map.get(out["change_id"])
        if not ch: continue
        try:
            if normalize_relative(out["artifact_ref"])!=normalize_relative(ch["resource"]): errors.append(f"output {out['output_id']} path differs from linked change")
            f=safe_file(workspace_root,out["artifact_ref"])
            if digest(f).lower()!=out["sha256"].lower(): errors.append(f"output {out['output_id']} SHA-256 mismatch")
        except Exception as exc: errors.append(f"output {out['output_id']} file: {exc}")
    # HIGH assurance requires independently signed workspace + OS write audit.
    if doc["assurance_level"]=="HIGH":
        if not trust: pass
        else:
            try:
                wr=doc["workspace_attestation"]; wf=safe_file(evidence_root,wr["path"])
                if digest(wf).lower()!=wr["sha256"].lower(): raise ValueError("workspace attestation SHA-256 mismatch")
                env=read(wf); payload=verify_signed_envelope(env,trust,expected_type="EXECUTION_WORKSPACE",expected_role="SANDBOX_ATTESTOR")
                workspace_schema=read(WORKSPACE_SCHEMA)
                workspace_errors=list(Draft202012Validator(workspace_schema,format_checker=FormatChecker()).iter_errors(env))
                if workspace_errors: raise ValueError("workspace attestation schema invalid: "+"; ".join(x.message for x in workspace_errors))
                sc=payload.get("scope",{})
                if sc.get("execution_record_id")!=rec_ref["record_id"]: errors.append("workspace attestation execution_record_id mismatch")
                if sc.get("repository_commit")!=doc["repository_commit"]: errors.append("workspace attestation commit mismatch")
                if sc.get("baseline_worktree_clean") is not True: errors.append("attestor did not confirm clean baseline")
                subject=payload.get("subject",{})
                if subject.get("identity")==doc["executor"].get("identity") or (doc["executor"].get("principal_id") and subject.get("principal_id")==doc["executor"].get("principal_id")) or (doc["executor"].get("session_id") and subject.get("session_id")==doc["executor"].get("session_id")):
                    errors.append("workspace attestor is not independent from executor")
                signed_paths={normalize_relative(x) for x in sc.get("changed_paths",[])}
                expected_paths={normalize_relative(x) for ch in changes for x in ([ch["resource"]]+([ch["source_resource"]] if ch.get("source_resource") else []))}
                if signed_paths!=expected_paths: errors.append("workspace attestation changed_paths differ from recorded changes")
                expected_actions={x["action_id"] for x in events}
                if set(sc.get("action_ids",[]))!=expected_actions: errors.append("workspace attestation action_ids differ from action events")
                fs_ref=doc["filesystem_write_audit"]
                if sc.get("filesystem_write_event_log_path")!=fs_ref["path"] or sc.get("filesystem_write_event_log_sha256","").lower()!=fs_ref["sha256"].lower():
                    errors.append("workspace attestation does not bind exact filesystem write audit path/hash")
                if sc.get("filesystem_write_events_complete") is not True or sc.get("filesystem_write_events_source")!="OS_AUDIT":
                    errors.append("workspace attestation does not attest complete OS-level write events")
            except Exception as exc: errors.append(f"workspace attestation: {exc}")
            try:
                fr=doc["filesystem_write_audit"]; ff=safe_file(evidence_root,fr["path"])
                if digest(ff).lower()!=fr["sha256"].lower(): raise ValueError("filesystem audit SHA-256 mismatch")
                audit=read(ff); aschema=read(AUDIT_SCHEMA)
                a_errors=list(Draft202012Validator(aschema,format_checker=FormatChecker()).iter_errors(audit))
                if a_errors: raise ValueError("filesystem audit schema invalid: "+"; ".join(x.message for x in a_errors))
                if audit.get("execution_record_id")!=rec_ref["record_id"] or audit.get("repository_commit")!=doc["repository_commit"]: errors.append("filesystem audit record/commit pin mismatch")
                observed={(x.get("path"),x.get("operation"),x.get("action_id")) for x in audit.get("events",[]) if x.get("result")=="APPLIED"}
                expected={(x["resource"],x["operation"],x["action_id"]) for x in changes}
                if observed!=expected: errors.append("filesystem APPLIED events differ from declared change set")
                head,actual_paths=git_inventory(workspace_root)
                if head!=doc["repository_commit"]: errors.append("repository HEAD differs from pinned commit")
                if actual_paths!={normalize_relative(x) for x in expected_paths}: errors.append("Git changed paths differ from declared change/source paths")
            except Exception as exc: errors.append(f"filesystem write audit: {exc}")
    return errors

def main() -> int:
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument("record",type=Path); ap.add_argument("--evidence-root",type=Path,required=True); ap.add_argument("--workspace-root",type=Path,required=True)
    ap.add_argument("--trusted-keys",type=Path); ap.add_argument("--execution-record",type=Path)
    a=ap.parse_args()
    try: doc=read(a.record); evidence=a.evidence_root.resolve(strict=True); workspace=a.workspace_root.resolve(strict=True)
    except Exception as exc: print(f"BLOCKED: cannot load roots/record: {exc}"); return 2
    errors=validate(doc,evidence,workspace,a.trusted_keys,a.execution_record)
    if errors:
        print(f"BLOCKED: {len(errors)} security assurance issue(s)")
        for e in errors: print("ERROR:",e)
        return 1
    print(f"PASS: Security Assurance Record {doc['record_id']} validated at {doc['assurance_level']} assurance.")
    print("NOTE: this validates supplied records and available host evidence; it does not itself create or attest a sandbox or OS audit log.")
    return 0
if __name__=="__main__": raise SystemExit(main())
