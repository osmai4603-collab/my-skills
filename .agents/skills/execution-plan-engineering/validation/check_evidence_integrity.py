#!/usr/bin/env python3
"""Check evidence content hashes and optionally mark changed evidence SUPERSEDED."""
from __future__ import annotations
import argparse, hashlib, json, shutil, sys
from datetime import datetime, timezone
from pathlib import Path

def main():
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('manifest',type=Path)
    ap.add_argument('--apply',action='store_true',help='Back up the manifest and mark mismatched/missing CURRENT file evidence SUPERSEDED')
    args=ap.parse_args(); path=args.manifest.resolve(); root=path.parent
    try: plan=json.loads(path.read_text(encoding='utf-8'))
    except Exception as e: print(f'ERROR: cannot read manifest: {e}'); return 2
    findings=[]; changed=False
    for ev in plan.get('evidence_registry',[]):
        if ev.get('status')!='CURRENT' or ev.get('evidence_type') not in ('FILE','COMMAND_OUTPUT','TEST_REPORT'): continue
        rel=ev.get('locator',''); candidate=Path(rel)
        if candidate.is_absolute() or '..' in candidate.parts or '\\' in rel:
            findings.append({'evidence_id':ev.get('evidence_id'),'status':'UNSAFE_LOCATOR','expected':ev.get('sha256'),'actual':None}); continue
        full=(root/candidate).resolve()
        if root not in full.parents and full!=root:
            findings.append({'evidence_id':ev.get('evidence_id'),'status':'PATH_ESCAPE','expected':ev.get('sha256'),'actual':None}); continue
        if not full.is_file():
            findings.append({'evidence_id':ev.get('evidence_id'),'status':'MISSING','expected':ev.get('sha256'),'actual':None})
            if args.apply: ev['status']='SUPERSEDED'; ev.setdefault('limitations',[]).append('Automatically superseded: evidence file missing during integrity check.'); changed=True
            continue
        actual=hashlib.sha256(full.read_bytes()).hexdigest(); expected=ev.get('sha256')
        if not expected or actual.lower()!=expected.lower():
            findings.append({'evidence_id':ev.get('evidence_id'),'status':'HASH_MISMATCH' if expected else 'HASH_MISSING','expected':expected,'actual':actual})
            if args.apply: ev['status']='SUPERSEDED'; ev.setdefault('limitations',[]).append(f'Automatically superseded on integrity check at {datetime.now(timezone.utc).isoformat()}; recapture and re-register required.'); changed=True
        else:
            findings.append({'evidence_id':ev.get('evidence_id'),'status':'VERIFIED','expected':expected,'actual':actual})
    if changed:
        backup=path.with_suffix(path.suffix+'.bak')
        if backup.exists(): print(f'ERROR: refusing to overwrite existing backup {backup}'); return 2
        shutil.copy2(path,backup)
        plan['updated_at']=datetime.now(timezone.utc).isoformat()
        path.write_text(json.dumps(plan,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
        print(f'UPDATED: {path}; backup={backup}')
    print(json.dumps({'manifest':str(path),'findings':findings,'apply':args.apply,'changed':changed},ensure_ascii=False,indent=2))
    bad=[x for x in findings if x['status']!='VERIFIED']
    print(f"{'FAIL' if bad else 'PASS'}: {len(findings)-len(bad)} verified, {len(bad)} stale/invalid")
    return 1 if bad else 0
if __name__=='__main__': raise SystemExit(main())
