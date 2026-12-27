"""Files of the list that were not hashed: npz, big ones. Kinds by name, and whether a file of the same name and size lies on D:."""
import os, re
from collections import defaultdict, Counter
import common_lost as K
d = {(os.path.basename(x[0]), x[1]) for x in K.rows('inv_d.tsv')}
h = {l.split('\t', 1)[1] for l in (K.H / 'digests.tsv').read_text('utf-8', 'surrogatepass').split('\n') if l}
pat = lambda n: re.sub(r'[0-9a-f]{12,}', '<h>', re.sub(r'\d+', '#', n)) if not re.match(r'[0-9a-f]{24}\.npz$', n) else '<24 hex>.npz'
g = defaultdict(lambda: [0, 0, 0, '', set()])
for p, b, m, _ in K.rows('inv_c.tsv'):
    if p in h or not K.ent(p) or not b: continue
    n = os.path.basename(p); x = g[pat(n)]
    x[0] += 1; x[1] += b; x[2] += (n, b) not in d; x[3] = p[len(K.S) + 1:]; x[4].add(K.ent(p))
print('kinds', len(g))
for k, x in sorted(g.items(), key=lambda z: -z[1][1]): print('%6d %9.1f MB, name+size not on D %6d, entries %3d  %-44s %s' % (x[0], x[1] / 1e6, x[2], len(x[4]), k[:44], x[3][-140:]))
