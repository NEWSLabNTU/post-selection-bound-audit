"""Contents of the small files in the list that no file of the D: task folder has. Grouped by entry and by a pattern of the name."""
import os, re, sys
from collections import Counter, defaultdict
import common_lost as K
D = set(); C = {}
for l in (K.H / 'digests.tsv').read_text('utf-8', 'surrogatepass').split('\n'):
    if not l: continue
    h, p = l.split('\t', 1)
    if h.startswith('ERR'): print(h, p); continue
    if p.startswith(K.R): D.add(h)
    else: C[p] = h
size = {x[0]: x[1] for x in K.rows('inv_c.tsv')}
only = defaultdict(list)
for p, h in C.items():
    if h not in D and K.ent(p): only[h].append(p)
with open(K.H / 'only.tsv', 'w', encoding='utf-8', errors='surrogatepass', newline='\n') as f:
    for h, v in only.items():
        v.sort(key=lambda p: (p.count('\\'), p)); f.write('%s\t%d\t%d\t%s\n' % (h, size[v[0]], len(v), v[0][len(K.S) + 1:]))
print('small contents of the list not on D', len(only), 'MB %.0f' % (sum(size[v[0]] for v in only.values()) / 1e6))
print(Counter(os.path.splitext(v[0])[1] for v in only.values()).most_common(30))
def pat(n): return re.sub(r'[0-9a-f]{12,}', '<h>', re.sub(r'\d+', '#', n))
g = defaultdict(lambda: [0, 0, '', set()])
for v in only.values():
    x = g[pat(os.path.basename(v[0]))]; x[0] += 1; x[1] += size[v[0]]; x[2] = v[0][len(K.S) + 1:]; x[3].add(K.ent(v[0]))
for k, x in sorted(g.items(), key=lambda z: -z[1][0]): print('%6d %8.2f MB %3d entries  %-46s %s' % (x[0], x[1] / 1e6, len(x[3]), k[:46], x[2][-150:]))
