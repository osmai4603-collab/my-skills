#!/usr/bin/env python3
"""Validate ADR semantics and, for approved decisions, their plan-evidence links."""
from __future__ import annotations
import argparse, hashlib, json, sys
from pathlib import Path
try:
    from jsonschema import Draft202012Validator, FormatChecker
except ImportError:
    print("ERROR: install jsonschema>=4.18,<5", file=sys.stderr)
    raise SystemExit(2)
ROOT=Path(__file__).resolve().parents[1]
SCHEMA=ROOT/'contracts'/'schemas'/'architecture-decision-record.schema.json'
def read(path): return json.loads(Path(path).read_text(encoding='utf-8'))
def main():
    ap=argparse.ArgumentParser(description=__doc__); ap.add_argument('adr',type=Path); ap.add_argument('--plan-manifest',type=Path); a=ap.parse_args()
    try: doc=read(a.adr); schema=read(SCHEMA)
    except Exception as exc: print(f'FAIL: cannot load ADR/schema: {exc}'); return 2
    errors=[f'{list(e.absolute_path)} {e.message}' for e in Draft202012Validator(schema,format_checker=FormatChecker()).iter_errors(doc)]
    alternative_ids=[x.get('alternative_id') for x in doc.get('alternatives',[])]
    if len(alternative_ids)!=len(set(alternative_ids)): errors.append('alternative_id values must be unique')
    alt_set=set(alternative_ids)
    selected=doc.get('selected_alternative_id')
    if selected is not None and selected not in alt_set: errors.append('selected_alternative_id must identify a declared alternative')
    criterion_ids=[]
    weight_total=0.0
    for criterion in doc.get('evaluation',{}).get('criteria',[]):
        cid=criterion.get('criterion_id'); criterion_ids.append(cid); scores=criterion.get('scores',{})
        if set(scores)!=alt_set: errors.append(f'evaluation criterion {cid} must score every alternative exactly once')
        weight_total += float(criterion.get('weight',0))
    if len(criterion_ids)!=len(set(criterion_ids)): errors.append('evaluation criterion_id values must be unique')
    if doc.get('evaluation',{}).get('method')=='WEIGHTED_DECISION_MATRIX':
        if abs(weight_total-100.0)>0.01:
            errors.append(f'weighted decision matrix criterion weights must sum to 100; found {weight_total}')
        totals={aid:0.0 for aid in alt_set}
        for criterion in doc.get('evaluation',{}).get('criteria',[]):
            for aid,score in criterion.get('scores',{}).items(): totals[aid]+=float(score)*float(criterion.get('weight',0))
        if selected in totals and totals and totals[selected] < max(totals.values()) and len(str(doc.get('selection_override_rationale','')).strip()) < 20:
            errors.append('selected alternative is not the highest weighted score; selection_override_rationale (>=20 chars) is required')
    if doc.get('status')=='APPROVED':
        if selected is None: errors.append('APPROVED ADR requires a selected alternative')
        for alt in doc.get('alternatives',[]):
            if not alt.get('evidence_refs'): errors.append(f"APPROVED ADR alternative {alt.get('alternative_id')} requires project evidence_refs")
        for ref in sorted(set(doc.get('evidence_refs',[]) + [ref for alt in doc.get('alternatives',[]) for ref in alt.get('evidence_refs',[])])):
            if any(token in ref.upper() for token in ('TO-BE-ADDED','PLACEHOLDER','TODO','NOT_SPECIFIED')):
                errors.append(f'APPROVED ADR contains placeholder evidence reference {ref}')
        if not a.plan_manifest: errors.append('APPROVED ADR requires --plan-manifest to verify source evidence')
        else:
            try:
                plan=read(a.plan_manifest); registry={e.get('evidence_id'):e for e in plan.get('evidence_registry',[])}
                plan_root=a.plan_manifest.resolve().parent
                for ref in sorted(set(doc.get('evidence_refs',[]) + [ref for alt in doc.get('alternatives',[]) for ref in alt.get('evidence_refs',[])])):
                    ev=registry.get(ref)
                    if not ev or ev.get('status')!='CURRENT' or ev.get('result')!='PASS':
                        errors.append(f'ADR evidence {ref} is not registered CURRENT/PASS in the plan'); continue
                    locator=ev.get('locator',''); rel=Path(locator)
                    if rel.is_absolute() or '..' in rel.parts or '\\' in locator:
                        errors.append(f'ADR evidence {ref} has unsafe locator {locator}'); continue
                    artifact=(plan_root/rel).resolve()
                    if plan_root not in artifact.parents or not artifact.is_file():
                        errors.append(f'ADR evidence {ref} file is missing or outside the plan root'); continue
                    expected=ev.get('sha256')
                    if not expected or hashlib.sha256(artifact.read_bytes()).hexdigest().lower()!=str(expected).lower():
                        errors.append(f'ADR evidence {ref} is missing a valid current SHA-256 digest')
            except Exception as exc: errors.append(f'cannot validate ADR plan evidence: {exc}')
    elif selected is not None and doc.get('status')!='PROPOSED':
        errors.append('a non-approved ADR must not retain selected_alternative_id unless status is PROPOSED')
    if errors:
        print(f'FAIL: {len(errors)} ADR issue(s)'); [print('ERROR:',e) for e in errors]; return 1
    print(f"PASS: ADR {doc.get('decision_id')} has {len(alt_set)} alternatives and {len(criterion_ids)} evaluated criteria; status={doc.get('status')}.")
    return 0
if __name__=='__main__': raise SystemExit(main())
