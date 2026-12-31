#!/usr/bin/env python3
"""Build a deterministic-ish source ZIP and SHA-256 manifest for the release package."""
from __future__ import annotations
import argparse, hashlib, zipfile
from pathlib import Path
IGNORE={'.git','.venv','venv','node_modules','__pycache__','.pytest_cache','dist','build'}
def digest(p): return hashlib.sha256(p.read_bytes()).hexdigest()
def main():
    ap=argparse.ArgumentParser(description=__doc__); ap.add_argument('--output',type=Path,required=True); a=ap.parse_args()
    root=Path(__file__).resolve().parents[2]; out=a.output.resolve()
    if out==root or root in out.parents:
        print('FAIL: output ZIP must be outside the package root'); return 2
    files=[]
    for p in sorted(x for x in root.rglob('*') if x.is_file()):
        rel=p.relative_to(root)
        if any(part in IGNORE for part in rel.parts) or rel.as_posix() in {'MANIFEST.sha256'}: continue
        if p.resolve()==out: continue
        files.append((rel.as_posix(),digest(p)))
    manifest=''.join(f'{h}  {name}\n' for name,h in files)
    (root/'MANIFEST.sha256').write_text(manifest,encoding='utf-8')
    out.parent.mkdir(parents=True,exist_ok=True)
    with zipfile.ZipFile(out,'w',compression=zipfile.ZIP_DEFLATED,compresslevel=9) as z:
        for rel,_ in files: z.write(root/rel,root.name+'/'+rel)
        z.write(root/'MANIFEST.sha256',Path(root.name)/'MANIFEST.sha256')
    h=digest(out); sidecar=out.with_suffix(out.suffix+'.sha256'); sidecar.write_text(f'{h}  {out.name}\n',encoding='utf-8')
    print(f'PACKAGE: {out}\nFILES: {len(files)}\nSHA256: {h}\nMANIFEST: {root/"MANIFEST.sha256"}')
    return 0
if __name__=='__main__': raise SystemExit(main())
