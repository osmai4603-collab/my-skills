#!/usr/bin/env python3
"""Validate frontend-skill package references.
Checks markdown links and backticked relative paths under each skill directory.
Exit 1 on broken references.
"""
from pathlib import Path
import re, sys

ROOT = Path(__file__).resolve().parent
LINK_RE = re.compile(r'\[[^\]]+\]\(([^)]+)\)')
PATH_RE = re.compile(r'`((?:references|templates|tests|scripts|workflows|assets|docs|qa|examples)/[^`\s)]+)`')

broken = []
for md in ROOT.rglob('*.md'):
    text = md.read_text(encoding='utf-8', errors='ignore')
    candidates = set()
    for m in LINK_RE.finditer(text):
        p = m.group(1).strip().split('#')[0]
        if not p or p.startswith(('http', 'mailto:', '#')):
            continue
        candidates.add(p)
    for m in PATH_RE.finditer(text):
        candidates.add(m.group(1).strip())
    for c in candidates:
        # ignore placeholders
        if '<' in c or '>' in c or '{' in c:
            continue
        target = (md.parent / c)
        skill_dir = ROOT / md.relative_to(ROOT).parts[0]
        t2 = skill_dir / c
        if not target.exists() and not t2.exists():
            broken.append((str(md.relative_to(ROOT.parent)), c))

seen=set(); out=[]
for b in broken:
    if b not in seen:
        seen.add(b); out.append(b)
for md,c in out:
    print(f'BROKEN\t{md}\t=>\t{c}')
print(f'TOTAL_BROKEN={len(out)}')
sys.exit(1 if out else 0)
