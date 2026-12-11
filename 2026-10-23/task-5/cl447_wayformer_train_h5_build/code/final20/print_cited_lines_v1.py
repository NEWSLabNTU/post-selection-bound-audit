#!/usr/bin/env python3
"""CL447 final report: print the text of every report-line reference in a saved index (the read-only agent's table),
so that each row of the stops-and-fixes index can be checked against the report line it cites.  No judgement beyond
"line exists".
References: `NAME.md:N`, ranges `N-M` (first and last line printed), lists `N, M` or `N, :M`.  NAME is a full
`REPORT_….md` name or a short `SUPPLEMENT_….md` / `WATCH_….md` / `CL556…`-style name; short names `SUPPLEMENT_*` and
`WATCH_*` are read as `REPORT_CL447_` + name.  Names shortened with an ellipsis (`0016_PASS…:149`) are not resolved;
they are counted and listed as UNRESOLVED.  Only files lying directly in <cl447 dir> are opened.
argv: <cl447 dir> <index file>
last line: CITED lines=<n> missing=<m> unresolved=<u>; exit 1 if a resolved reference names a missing file or line
"""
import hashlib
import os
import re
import sys

sys.dont_write_bytecode = True
B, IDX = sys.argv[1:3]
text = open(IDX, encoding='utf-8').read()
print('INDEX %s %s' % (IDX, hashlib.sha256(text.encode('utf-8')).hexdigest()))
NUMS = r'(\d+(?:\s*[-–]\s*\d+)?(?:\s*,\s*:?\d+(?:\s*[-–]\s*\d+)?)*)'
refs = []
for m in re.finditer(r'\b((?:REPORT_CL447|SUPPLEMENT|WATCH)[A-Za-z0-9_]*\.md):' + NUMS, text):
    name = m.group(1) if m.group(1).startswith('REPORT_') else 'REPORT_CL447_' + m.group(1)
    for part in m.group(2).split(','):
        nums = [int(x) for x in re.split(r'\s*[-–]\s*', part.strip().lstrip(':'))]
        for n in sorted(set((nums[0], nums[-1]))):
            refs.append((name, n))
unresolved = re.findall(r'[A-Za-z0-9_]+…:\d+(?:-\d+)?', text)
cache, missing, seen = {}, 0, set()
for name, n in refs:
    if (name, n) in seen:
        continue
    seen.add((name, n))
    p = os.path.join(B, name)
    if name not in cache:
        cache[name] = open(p, encoding='utf-8').read().splitlines() if os.path.isfile(p) else None
    lines = cache[name]
    if lines is None or not 1 <= n <= len(lines):
        missing += 1
        print('MISSING %s:%d' % (name, n))
        continue
    print('%s:%d | %s' % (name, n, lines[n - 1][:300]))
for u in unresolved:
    print('UNRESOLVED %s' % u)
print('CITED lines=%d missing=%d unresolved=%d' % (len(seen), missing, len(unresolved)))
sys.exit(1 if missing else 0)
