#!/usr/bin/env python3
"""Reviewer tool: find requirement/prohibition conflicts in a dispatch, and list where bound scripts write.

Why (2026-12-01): two executor stops in one hour came from my own dispatches requiring an action on a path that the
same dispatch forbade (CL829 r2: run a script that writes inside a read-only root; CL833 r2: check a line of a file the
session may not open). The commit gate checks what I cite; it cannot see a requirement that collides with a
prohibition. This script makes that collision visible before the dispatch is handed over.

usage: python3 dispatch_conflict_check.py <dispatch.md> [<more dispatches or supplements read together> ...]

Output:
  CONFLICT  a path or file name appears on a prohibition line and on a requirement line (all files read together).
  WRITES    for every .py/.sh named in the files and present under T5, the literal paths and file names it writes to.
The reviewer reads every CONFLICT and WRITES row before committing; the reply names the count of each.
"""
import re
import sys
from pathlib import Path

T5 = Path.home() / 'mnt' / 'task-5'
PROHIBIT = ('不得', '禁止', '不读', '不碰', '不要打开', '不打开', '不列出', '只读', '不写', '不改', '不在任何', '不可', 'must not', 'do not open')
REQUIRE = ('核', '读', '运行', '跑', '写', '用', '照', '取回', '确认', '打开', '检查', 'run', 'read', 'check', 'verify')
TOKEN = re.compile(r'`([^`]+)`|(T5\\[^\s`|\]]+)|([A-Za-z0-9_\-]+\.(?:md|py|sh|json|jsonl|pkl|h5|txt))')


def tokens(line):
    out = set()
    for m in TOKEN.finditer(line):
        t = next(g for g in m.groups() if g)
        t = t.strip().rstrip('，。；,;)）')
        if '/' in t or '\\' in t or '.' in t:
            out.add(t)
            out.add(re.split(r'[\\/]', t.rstrip('/\\'))[-1])
    return {t for t in out if t}


def classify(line):
    p = any(w in line for w in PROHIBIT)
    r = any(w in line for w in REQUIRE)
    return p, r


def writes(script):
    text = script.read_text(encoding='utf-8', errors='replace')
    hits = []
    for n, line in enumerate(text.splitlines(), 1):
        if re.search(r"open\([^)]*['\"](?:x|w|a)b?['\"]|\.mkdir\(|write_bytes\(|write_text\(|os\.makedirs\(|shutil\.(?:copy|move)|>\s*[\"'$A-Za-z/]", line):
            hits.append((n, line.strip()[:160]))
    return hits


def main(paths):
    seen = {}
    for p in paths:
        lines = Path(p).read_text(encoding='utf-8').splitlines()
        in_claims = False
        for n, line in enumerate(lines, 1):
            if line.startswith('```'):
                in_claims = not in_claims
                continue
            if in_claims:
                continue
            p_, r_ = classify(line)
            for t in tokens(line):
                d = seen.setdefault(t, {'prohibit': [], 'require': []})
                if p_:
                    d['prohibit'].append(f'{Path(p).name}:{n}')
                if r_ and not p_:
                    d['require'].append(f'{Path(p).name}:{n}')
    conflicts = [(t, d) for t, d in sorted(seen.items()) if d['prohibit'] and d['require']]
    for t, d in conflicts:
        print(f'CONFLICT {t}\n  prohibit: {", ".join(d["prohibit"])}\n  require:  {", ".join(d["require"])}')
    scripts = sorted({t for t in seen if t.endswith(('.py', '.sh'))})
    nwrites = 0
    for name in scripts:
        found = [q for q in T5.glob('cl[0-9]*/**/' + name) if q.is_file()][:3]
        for q in found:
            for n, line in writes(q):
                nwrites += 1
                print(f'WRITES {q.relative_to(T5)}:{n}: {line}')
    print(f'SUMMARY conflicts={len(conflicts)} write_lines={nwrites} files={len(paths)}')


if __name__ == '__main__':
    main(sys.argv[1:])
