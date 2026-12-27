"""Digests (64 hex, or 8 to 16 hex as a word of its own) that the delivery folders state, and that belong to a small file of the list whose content is not on D:."""
import os, re
from collections import defaultdict
from pathlib import Path
import common_lost as K
R = Path(K.R); only = {}
for l in (K.H / 'only.tsv').read_text('utf-8', 'surrogatepass').split('\n'):
    if l: h, b, n, p = l.split('\t'); only[h] = p
short = defaultdict(list)
for h in only: short[h[:8]].append(h)
hit = defaultdict(set)
for d in ('first_read_fields', 'first_read_parent', 'first_read_final', 'from_c_1224/session', 'from_c_1224/scratch'):
    for a, _, fs in os.walk(R / d):
        for x in fs:
            p = os.path.join(a, x)
            if os.path.getsize(K.L(p)) > 5e6 or x.endswith(('.npz', '.pkl', '.npy', '.pyc')) or x == 'MANIFEST.tsv': continue
            t = open(K.L(p), 'rb').read().decode('utf-8', 'replace')
            for m in re.findall(r'(?<![0-9a-zA-Z_])[0-9a-f]{8,64}(?![0-9a-zA-Z_])', t):
                if not re.search('[a-f]', m) or not re.search('[0-9]', m): continue
                for h in short.get(m[:8], ()):
                    if h.startswith(m): hit[h].add(p[len(K.R) + 1:])
print('digests stated of files that are only on C:', len(hit))
g = defaultdict(list)
for h, s in hit.items():
    for p in s: g[p].append(only[h])
for p, v in sorted(g.items()): print('%-110s %4d  %s' % (p[-110:], len(v), sorted(v)[:2]))
