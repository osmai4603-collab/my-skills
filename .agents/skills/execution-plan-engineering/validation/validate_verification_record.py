#!/usr/bin/env python3
"""Validate Verification Record schema, exact contract pins, criterion coverage and evidence files."""
from __future__ import annotations
import argparse, hashlib, json, sys
from pathlib import Path
from jsonschema import Draft202012Validator, FormatChecker

ROOT = Path(__file__).resolve().parents[2]
SCHEMA = ROOT / "execution-plan-engineering" / "contracts" / "schemas" / "verification-record.schema.json"
INDEX_SCHEMA = ROOT / "qualification" / "v4.6.0" / "verification-evidence-index.schema.json"

def read(path: Path): return json.loads(path.read_text(encoding="utf-8"))
def digest(path: Path): return hashlib.sha256(path.read_bytes()).hexdigest()
def safe(root: Path, rel: str) -> Path:
    p = Path(rel)
    if not rel or p.is_absolute() or ".." in p.parts or "\\" in rel: raise ValueError(f"unsafe evidence path: {rel!r}")
    out = (root.resolve() / p).resolve()
    if root.resolve() not in out.parents or not out.is_file(): raise ValueError(f"missing/out-of-root evidence file: {rel}")
    return out

def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--verification-record", type=Path, required=True)
    ap.add_argument("--execution-record", type=Path, required=True)
    ap.add_argument("--bundle-root", type=Path, required=True)
    ap.add_argument("--manifest", type=Path, required=True)
    ap.add_argument("--evidence-root", type=Path, required=True)
    ap.add_argument("--evidence-index", type=Path, required=True)
    ap.add_argument("--expected-verifier", required=True)
    a = ap.parse_args(); errors=[]
    try:
        vr=read(a.verification_record); er=read(a.execution_record); plan=read(a.manifest)
        schema=read(SCHEMA); index_schema=read(INDEX_SCHEMA); index=read(safe(a.evidence_root, a.evidence_index.as_posix()))
    except Exception as exc:
        print(f"FAIL: cannot load Verification Record inputs: {exc}"); return 2
    for err in Draft202012Validator(schema, format_checker=FormatChecker()).iter_errors(vr):
        errors.append(f"Verification Record schema {list(err.absolute_path)}: {err.message}")
    for err in Draft202012Validator(index_schema, format_checker=FormatChecker()).iter_errors(index):
        errors.append(f"Verification Evidence Index schema {list(err.absolute_path)}: {err.message}")
    wp_ref=vr.get("work_package_ref",{}); vc_ref=vr.get("verification_contract_ref",{})
    wp_entries=[x for x in plan.get("work_packages",[]) if x.get("work_package_id")==wp_ref.get("id")]
    vc_entries=[x for x in plan.get("verification_contracts",[]) if x.get("verification_contract_id")==vc_ref.get("id")]
    if len(wp_entries)!=1: errors.append("Verification Record WorkPackage must resolve to exactly one active manifest entry")
    if len(vc_entries)!=1: errors.append("Verification Record Verification Contract must resolve to exactly one active manifest entry")
    wp_doc=vc_doc=None
    try:
        if wp_entries:
            wref=wp_entries[0]["contract_ref"]
            if (wp_ref.get("contract_revision"),wp_ref.get("schema_version"))!=(wref.get("revision"),wref.get("schema_version")):
                errors.append("Verification Record WorkPackage revision/schema pin does not match manifest")
            wp_doc=read(a.bundle_root/wref["path"])
        if vc_entries:
            vref=vc_entries[0]["contract_ref"]
            if (vc_ref.get("contract_revision"),vc_ref.get("schema_version"))!=(vref.get("revision"),vref.get("schema_version")):
                errors.append("Verification Record Verification Contract revision/schema pin does not match manifest")
            vc_doc=read(a.bundle_root/vref["path"])
    except Exception as exc: errors.append(f"cannot resolve frozen contracts: {exc}")
    if wp_doc and vc_doc:
        if vc_doc.get("work_package_ref") != wp_ref: errors.append("Verification Contract WorkPackage ref differs from Verification Record")
        if er.get("work_package_ref") != wp_ref: errors.append("Execution Record and Verification Record WorkPackage pins differ")
        if vr.get("verifier_ref") != a.expected_verifier: errors.append("Verification Record verifier_ref does not match the independently attested reviewer")
        referenced={(x.get("record_type"),x.get("id"),x.get("schema_version")) for x in vr.get("execution_record_refs",[])}
        exact_er=(er.get("record_type"),er.get("execution_record_id"),er.get("schema_version"))
        if exact_er not in referenced: errors.append("Verification Record does not reference supplied Execution Record with its exact type/id/schema pin")
        if er.get("execution_status")!="SUCCEEDED": errors.append("Verification Record cannot pass because Execution Record is not SUCCEEDED")
        declared={x.get("criterion_id"):x for x in vc_doc.get("criterion_coverage",[])}
        actual_rows=vr.get("criterion_results",[]); actual=[x.get("criterion_id") for x in actual_rows]
        if len(actual)!=len(set(actual)): errors.append("duplicate criterion_result criterion_id")
        if set(actual)!=set(declared): errors.append(f"Verification Record must cover exactly its Verification Contract criteria; missing={sorted(set(declared)-set(actual))}, extra={sorted(set(actual)-set(declared))}")
        evidence_ids={x.get("evidence_id") for x in vc_doc.get("evidence_requirements",[])}
        index_rows=index.get("evidence",[]) if isinstance(index,dict) else []
        indexed={x.get("evidence_id"):x for x in index_rows}
        if index.get("verification_record_id") != vr.get("verification_record_id"):
            errors.append("verification evidence index is not bound to this Verification Record")
        if len(indexed)!=len(index_rows): errors.append("duplicate evidence_id in verification evidence index")
        for item in index_rows:
            try:
                path=safe(a.evidence_root,item.get("path",""))
                if digest(path).lower()!=str(item.get("sha256","")).lower(): errors.append(f"verification evidence hash mismatch: {item.get('path')}")
            except Exception as exc: errors.append(str(exc))
            if item.get("evidence_id") not in evidence_ids: errors.append(f"undeclared evidence_id in index: {item.get('evidence_id')}")
        referenced_evidence=set(vr.get("evidence_refs",[]))
        criterion_evidence=set()
        for row in actual_rows:
            cid=row.get("criterion_id"); rule=declared.get(cid,{}); required=set(rule.get("required_evidence_refs",[]))
            refs=set(row.get("evidence_refs",[]))
            if row.get("result")=="PASSED" and not required.issubset(refs):
                errors.append(f"criterion {cid}: PASSED result omits required evidence refs {sorted(required-refs)}")
            criterion_evidence.update(refs)
            for evidence_id in refs:
                if evidence_id not in evidence_ids or evidence_id not in indexed:
                    errors.append(f"criterion {cid}: evidence ref {evidence_id} is not declared and hash-indexed")
                elif cid not in indexed[evidence_id].get("criterion_ids",[]):
                    errors.append(f"criterion {cid}: evidence index does not map {evidence_id} to this criterion")
        if len(vr.get("evidence_refs",[])) != len(referenced_evidence): errors.append("Verification Record evidence_refs contains duplicates")
        if referenced_evidence != criterion_evidence: errors.append("Verification Record top-level evidence_refs must equal the union of criterion-level evidence_refs")
        if set(indexed) != referenced_evidence: errors.append("verification evidence index must contain exactly the evidence referenced by this Verification Record")
        results=[x.get("result") for x in actual_rows]
        if vr.get("verification_status")=="PASSED" and any(x!="PASSED" for x in results):
            errors.append("verification_status PASSED requires every covered criterion PASSED")
        if vr.get("verification_status")!="PASSED" and all(x=="PASSED" for x in results):
            errors.append("all criteria PASS but verification_status is not PASSED; resolve inconsistent status")
        if vr.get("reviewer_approval",{}).get("reviewer_ref") not in (None,a.expected_verifier):
            errors.append("reviewer_approval reviewer_ref differs from independently attested reviewer")
    if errors:
        print(f"FAIL: {len(errors)} Verification Record issue(s)")
        for error in errors: print("ERROR:",error)
        return 1
    print(f"PASS: Verification Record {vr.get('verification_record_id')} is schema-valid, pinned to exact contracts/execution, covers its criteria and resolves hash-indexed evidence.")
    return 0
if __name__=="__main__": raise SystemExit(main())
