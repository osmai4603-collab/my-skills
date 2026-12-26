#!/usr/bin/env python3
"""Verify exact package file inventory and SHA-256 values in MANIFEST.sha256."""
from __future__ import annotations
import argparse, hashlib, sys
from pathlib import Path, PurePosixPath

ROOT=Path(__file__).resolve().parents[1]
MANIFEST=ROOT/'MANIFEST.sha256'

def sha(path:Path)->str:
    h=hashlib.sha256()
    with path.open('rb') as stream:
        for chunk in iter(lambda:stream.read(1024*1024),b''):
            h.update(chunk)
    return h.hexdigest()

def verify(root:Path=ROOT)->list[str]:
    manifest=root/'MANIFEST.sha256'
    if not manifest.is_file(): return ['MANIFEST.sha256 is missing']
    entries={}; errors=[]
    for number,line in enumerate(manifest.read_text(encoding='utf-8').splitlines(),1):
        if not line.strip(): continue
        try: digest,raw_path=line.split('  ',1)
        except ValueError:
            errors.append(f'line {number}: invalid manifest syntax'); continue
        rel=raw_path.removeprefix('./')
        posix=PurePosixPath(rel)
        if posix.is_absolute() or '..' in posix.parts or '\\' in rel:
            errors.append(f'line {number}: unsafe manifest path {raw_path}'); continue
        if rel in entries: errors.append(f'line {number}: duplicate path {rel}')
        entries[rel]=digest
        path=(root/rel).resolve()
        try: path.relative_to(root.resolve())
        except ValueError:
            errors.append(f'line {number}: path escapes package root {rel}'); continue
        if not path.is_file(): errors.append(f'missing file: {rel}'); continue
        if sha(path).lower()!=digest.lower(): errors.append(f'SHA-256 mismatch: {rel}')
    actual={p.relative_to(root).as_posix() for p in root.rglob('*') if p.is_file() and p.name!='MANIFEST.sha256' and '__pycache__' not in p.parts}
    for rel in sorted(actual-set(entries)): errors.append(f'unmanifested file: {rel}')
    for rel in sorted(set(entries)-actual):
        if not any(rel in e for e in errors): errors.append(f'manifest entry has no package file: {rel}')
    return errors

def main()->int:
    ap=argparse.ArgumentParser(description=__doc__); ap.add_argument('--root',type=Path,default=ROOT)
    args=ap.parse_args(); errors=verify(args.root.resolve())
    if errors:
        for e in errors: print('ERROR: '+e)
        print(f'FAIL: {len(errors)} manifest issue(s)'); return 1
    print('PASS: MANIFEST.sha256 covers every package file; all hashes match')
    return 0
if __name__=='__main__': raise SystemExit(main())
