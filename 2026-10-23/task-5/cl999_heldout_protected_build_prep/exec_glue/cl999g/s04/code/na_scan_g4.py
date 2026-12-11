"""CL999G supplement 04: list every nested NA / unavailable / skipped / suppressed entry of a stand-in run's registered and
supplementary outputs (synthetic labels).  Prints the JSON path and the reason/status text only - no numeric value -
plus, per file, counts of numeric leaves, None leaves and non-finite markers.

usage: python -I -B na_scan_g4.py PRIVATE_ROOT
"""

import json
import sys
from collections import Counter
from pathlib import Path

P = Path(sys.argv[1])
FLAG_KEYS = ('status', 'reason', 'reasons', 'skipped', 'usable')


def walk(node, path, out, counts):
    if isinstance(node, dict):
        st = node.get('status')
        if (isinstance(st, str) and st not in ('ok',)) or node.get('skipped') or node.get('usable') is False:
            out.append((path, {k: node[k] for k in FLAG_KEYS if k in node}))
        for k, v in node.items():
            walk(v, path + '/' + str(k), out, counts)
    elif isinstance(node, list):
        for i, v in enumerate(node):
            walk(v, path + '[%d]' % i, out, counts)
    elif node is None:
        counts['none'] += 1
    elif isinstance(node, bool):
        counts['bool'] += 1
    elif isinstance(node, (int, float)):
        counts['number'] += 1
    elif isinstance(node, str):
        counts['string'] += 1
        if node in ('NaN', 'Infinity', '-Infinity', 'nan', 'inf'):
            counts['nonfinite_text'] += 1


for sub in ('registered', 'supplementary'):
    d = P / sub
    if not d.exists():
        print(sub, 'absent')
        continue
    for f in sorted(d.glob('*.json')):
        out, counts = [], Counter()
        walk(json.loads(f.read_bytes()), '', out, counts)
        print('== %s/%s  leaves %s  flagged %d' % (sub, f.name, dict(sorted(counts.items())), len(out)))
        grouped = Counter()
        for path, flags in out:
            key = json.dumps(flags, ensure_ascii=False, sort_keys=True)[:260]
            grouped[key] += 1
            if grouped[key] <= 2:
                print('   %s  %s' % (path[:140], key))
        for key, c in grouped.items():
            if c > 2:
                print('   (+%d more with %s)' % (c - 2, key[:120]))
