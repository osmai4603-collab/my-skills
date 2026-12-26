#!/usr/bin/env python3
"""Create/verify a SHA-256 tree snapshot and emit auditable preservation proof."""
from __future__ import annotations
import argparse, hashlib, json, os, sys
from datetime import datetime, timezone
from pathlib import Path


def digest(p: Path) -> str:
    h=hashlib.sha256()
    with p.open('rb') as f:
        for chunk in iter(lambda:f.read(1024*1024),b''): h.update(chunk)
    return h.hexdigest()


def inventory(root: Path) -> dict:
    result={}
    for base,dirs,files in os.walk(root,followlinks=False):
        kept=[]
        for d in dirs:
            dp=Path(base)/d
            if dp.is_symlink(): result[dp.relative_to(root).as_posix()]={'type':'symlink','target':os.readlink(dp)}
            else: kept.append(d)
        dirs[:]=kept
        for name in files:
            p=Path(base)/name; rel=p.relative_to(root).as_posix()
            if p.is_symlink(): result[rel]={'type':'symlink','target':os.readlink(p)}
            elif p.is_file(): result[rel]={'type':'file','sha256':digest(p),'size':p.stat().st_size}
    return result


def tree_sha256(entries: dict) -> str:
    payload=json.dumps(entries,ensure_ascii=False,sort_keys=True,separators=(',',':')).encode('utf-8')
    return hashlib.sha256(payload).hexdigest()


def main()->int:
    ap=argparse.ArgumentParser(description=__doc__); sub=ap.add_subparsers(dest='cmd',required=True)
    s=sub.add_parser('snapshot'); s.add_argument('--root',type=Path,required=True); s.add_argument('--output',type=Path,required=True)
    v=sub.add_parser('verify'); v.add_argument('--root',type=Path,required=True); v.add_argument('--baseline',type=Path,required=True); v.add_argument('--output',type=Path,help='Write a machine-readable READ_ONLY_VERIFICATION JSON record outside the source root.')
    a=ap.parse_args(); root=a.root.resolve()
    if not root.is_dir(): print('ERROR: root is not a directory'); return 2
    if a.cmd=='snapshot':
        out=a.output.resolve()
        try: out.relative_to(root); print('ERROR: snapshot output must be outside the source root'); return 2
        except ValueError: pass
        entries=inventory(root)
        data={'snapshot_version':'1.0.0','root_name':root.name,'tree_sha256':tree_sha256(entries),'entries':entries}
        out.parent.mkdir(parents=True,exist_ok=True); out.write_text(json.dumps(data,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
        print(f'PASS: recorded {len(data["entries"])} source entries to {out}'); return 0
    baseline_bytes=a.baseline.read_bytes()
    baseline=json.loads(baseline_bytes.decode('utf-8'))
    if not isinstance(baseline,dict) or baseline.get('snapshot_version')!='1.0.0' or not isinstance(baseline.get('entries'),dict):
        print('ERROR: invalid or unsupported snapshot record'); return 2
    before=baseline['entries']
    if baseline.get('root_name')!=root.name:
        print('ERROR: snapshot root_name does not match the supplied source root'); return 2
    baseline_tree=tree_sha256(before)
    if baseline.get('tree_sha256')!=baseline_tree:
        print('ERROR: snapshot tree_sha256 does not match the recorded inventory'); return 2
    after=inventory(root); current_tree=tree_sha256(after)
    added=sorted(set(after)-set(before)); removed=sorted(set(before)-set(after)); changed=sorted(k for k in set(after)&set(before) if after[k]!=before[k])
    unchanged=not (added or removed or changed)
    proof={'verification_schema_version':'1.0.0','status':'UNCHANGED' if unchanged else 'CHANGED',
           'root_name':root.name,'verified_at':datetime.now(timezone.utc).isoformat(),
           'baseline_snapshot_sha256':hashlib.sha256(baseline_bytes).hexdigest(),
           'baseline_tree_sha256':baseline_tree,'current_tree_sha256':current_tree,
           'added':added,'removed':removed,'changed':changed}
    if a.output:
        out=a.output.resolve()
        try: out.relative_to(root); print('ERROR: verification output must be outside the source root'); return 2
        except ValueError: pass
        out.parent.mkdir(parents=True,exist_ok=True); out.write_text(json.dumps(proof,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
    if not unchanged:
        print(f'FAIL: input tree changed; added={added}, removed={removed}, changed={changed}')
        if a.output: print(f'INFO: machine-readable verification record written to {out}')
        return 1
    print(f'PASS: source tree unchanged ({len(after)} entries)')
    if a.output: print(f'INFO: machine-readable verification record written to {out}')
    return 0
if __name__=='__main__': raise SystemExit(main())
