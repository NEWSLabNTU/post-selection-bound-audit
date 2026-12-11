#!/usr/bin/env python3
"""Reviewer tool: check a dispatch's ACCESS block against itself and against the scripts it runs.

Why (2026-12-01): executors stopped three times in one hour on contradictions inside my own dispatches (a bound
script writing under a root the dispatch made read-only; a required check of a file the session was forbidden to
open; inputs nobody had located). The commit gate verifies what I cite; it cannot see what I left out. A text
heuristic over the prose missed both known cases, so access is now declared explicitly and checked mechanically.

Each dispatch or supplement carries, before its claims block, a fenced block:

```access
READ   | <host> | <absolute path or T5\\path>      # data/code the executor may read
WRITE  | <host> | <absolute path or T5\\path>      # roots the executor may create or write under
RUN    | <host> | T5\\<script path>                # every script the executor runs as bound (not its own tools)
FORBID | <host> | <path or glob>                   # may not open, list or write
CHECK  | <host> | <path>                           # a file the executor must open to check something
NOWRITE| <host> | <absolute path>                  # reviewer traced the RUN script's writes and none land here (cite file:line in a comment)
```
host is pc, 118, 142, 241 or 243.

usage: python3 access_block_check.py --t5 <T5 root> <file.md> [<file.md> ...]   (all files read together)
Refuses (exit 1) on:
  - CHECK or READ entry under a FORBID entry of the same host;
  - WRITE entry under a FORBID entry of the same host;
  - RUN script missing under --t5;
  - RUN script with write operations naming an absolute path (string literal) that is not under a WRITE entry of
    that host and not under a READ entry (a read-only path the script writes to is the CL829 case). Paths under a
    READ entry are listed for the reviewer to decide whether the script writes there.
"""
import argparse
import fnmatch
import re
from pathlib import Path

WRITE_OPS = re.compile(r"\.open\(['\"](?:x|w|a)b?['\"]|open\([^)]*['\"](?:x|w|a)b?['\"]|\.mkdir\(|write_bytes\(|write_text\(|os\.makedirs\(|shutil\.(?:copy|move)|>\s*\"?\$|\btee\b|\bcp\b|\bmv\b")
ABS = re.compile(r"['\"](/(?:home|mnt|tmp3?)/[^'\"\s]+)['\"]")


def norm(p):
    return p.replace('\\', '/').rstrip('/')


def under(child, parent):
    c, p = norm(child), norm(parent)
    return c == p or c.startswith(p + '/') or fnmatch.fnmatch(c, p) or fnmatch.fnmatch(c.split('/')[-1], p.split('/')[-1]) and '*' in p and c.rsplit('/', 1)[0] == p.rsplit('/', 1)[0]


def entries(files):
    out = []
    for f in files:
        fence = None
        for n, line in enumerate(Path(f).read_text(encoding='utf-8').splitlines(), 1):
            if line.startswith('```'):
                fence = line[3:].strip() if fence is None else None
                continue
            if fence == 'access' and line.strip():
                kind, host, path = [x.strip() for x in line.split('#')[0].split('|')][:3]
                out.append((kind, host, path, f'{Path(f).name}:{n}'))
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--t5', required=True)
    ap.add_argument('files', nargs='+')
    a = ap.parse_args()
    es = entries(a.files)
    if not es:
        print('REFUSE no access block found')
        raise SystemExit(1)
    bad = 0
    by = lambda k: [e for e in es if e[0] == k]
    for kind in ('CHECK', 'READ', 'WRITE'):
        for k, h, p, w in by(kind):
            for _, h2, f, w2 in by('FORBID'):
                if h == h2 and under(p, f):
                    bad += 1
                    print(f'REFUSE {kind} {p} ({w}) is under FORBID {f} ({w2}) on {h}')
    for _, h, s, w in by('RUN'):
        rel = s[3:] if s.startswith('T5\\') else s
        q = Path(a.t5) / norm(rel)
        if not q.is_file():
            bad += 1
            print(f'REFUSE RUN script not found: {s} ({w})')
            continue
        text = q.read_text(encoding='utf-8', errors='replace')
        if not WRITE_OPS.search(text):
            print(f'OK RUN {s}: no write operations found')
            continue
        for lit in sorted(set(ABS.findall(text))):
            if any(h2 == h and under(lit, p) for _, h2, p, _ in by('WRITE')):
                continue
            if any(h2 == h and under(lit, p) for _, h2, p, _ in by('READ')):
                if any(h2 == h and norm(p) == norm(lit) for _, h2, p, _ in by('NOWRITE')):
                    print(f'OK RUN {s} names READ path {lit}; NOWRITE entry says the reviewer traced its writes elsewhere')
                    continue
                bad += 1
                print(f'REFUSE RUN {s} has write operations and names READ-only {lit} on {h}: trace where it writes, then add WRITE or NOWRITE')
                continue
            bad += 1
            print(f'REFUSE RUN {s} writes somewhere and names {lit}, which is under no WRITE or READ entry on {h}')
    print(f'SUMMARY entries={len(es)} refusals={bad}')
    raise SystemExit(1 if bad else 0)


if __name__ == '__main__':
    main()
