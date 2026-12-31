#!/usr/bin/env python3
"""Verify ZIP path safety and every entry against the embedded SHA-256 manifest."""
from __future__ import annotations
import argparse, hashlib, zipfile
from pathlib import PurePosixPath

def main():
    ap=argparse.ArgumentParser(description=__doc__); ap.add_argument('archive'); a=ap.parse_args(); errors=[]
    try:
        with zipfile.ZipFile(a.archive) as z:
            infos=z.infolist(); names=[i.filename for i in infos]
            if len(names)!=len(set(names)): errors.append('duplicate ZIP entries')
            for name in names:
                p=PurePosixPath(name)
                if p.is_absolute() or '..' in p.parts or '\\' in name: errors.append(f'unsafe ZIP path: {name}')
            manifests=[n for n in names if n.endswith('/MANIFEST.sha256') or n=='MANIFEST.sha256']
            if len(manifests)!=1: errors.append('archive must contain exactly one MANIFEST.sha256')
            else:
                content=z.read(manifests[0]).decode('utf-8'); listed={}
                for line in content.splitlines():
                    if not line.strip(): continue
                    try: h,name=line.split('  ',1)
                    except ValueError: errors.append(f'malformed manifest line: {line}'); continue
                    if name in listed: errors.append(f'duplicate manifest path: {name}')
                    listed[name]=h.lower()
                prefix=manifests[0].rsplit('/',1)[0]+'/' if '/' in manifests[0] else ''
                actual={n[len(prefix):] for n in names if n.startswith(prefix) and n!=manifests[0]}
                if set(listed)!=actual: errors.append(f'manifest coverage mismatch missing={sorted(actual-set(listed))} extra={sorted(set(listed)-actual)}')
                for rel,expected in listed.items():
                    path=prefix+rel
                    if path in names and hashlib.sha256(z.read(path)).hexdigest()!=expected: errors.append(f'hash mismatch: {rel}')
    except Exception as e: errors.append(f'cannot read archive: {e}')
    if errors:
        print(f'FAIL: {len(errors)} distribution issue(s)'); [print('ERROR:',x) for x in errors]; return 1
    print(f'PASS: distribution archive paths and SHA-256 manifest verified ({len(listed)} files)'); return 0
if __name__=='__main__': raise SystemExit(main())
