"""CL436 supplement 12 section 4 (review A3): bytes written by one run, S1 files apart from the host's products.

  python -B m_sizes.py RUN_ROOT OUT_FILE      reads file sizes only; writes OUT_FILE (new)

A seed's host products are all files below seed/<seed>/ except the S1 files. The manifest lines that S1 adds are inside
the host's manifests. Files outside the seed directories (run, shared, pair, joint) are listed by top directory.
"""
import json
import os
import sys

import tlib as L

root, dst = sys.argv[1:3]
out = {'seeds': {str(s): {'s1': 0, 's1_files': 0, 'host': 0, 'host_files': 0} for s in L.SEEDS},
       'joint': {'s1': 0, 's1_files': 0, 'host': 0, 'host_files': 0}, 'other': {}, 'total': 0, 'files': 0}
for d, _, names in os.walk(root):
    for n in names:
        p = os.path.join(d, n)
        rel = os.path.relpath(p, root).replace(os.sep, '/')
        size = os.path.getsize(p)
        out['total'] += size
        out['files'] += 1
        parts = rel.split('/')
        if parts[0] == 'seed':
            cell = out['seeds'][parts[1]]
        elif parts[0] == 'joint':
            cell = out['joint']
        else:
            out['other'][parts[0]] = out['other'].get(parts[0], 0) + size
            continue
        kind = 's1' if L.is_s1(rel) else 'host'
        cell[kind] += size
        cell[kind + '_files'] += 1
cells = list(out['seeds'].values()) + [out['joint']]
out['s1_total'] = sum(c['s1'] for c in cells)
out['host_total'] = out['total'] - out['s1_total']
if any(c['s1_files'] != 1 for c in cells) or sum(c['host'] for c in cells) + sum(out['other'].values()) != out['host_total']:
    print('FAIL four S1 files and a reconciled total are required', json.dumps(out, sort_keys=True))
    sys.exit(1)
text = json.dumps(out, sort_keys=True, indent=1)
with open(dst, 'x', encoding='utf-8') as f:
    f.write(text)
print(json.dumps(out, sort_keys=True))
