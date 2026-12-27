"""Names only: the review folders of the list, two levels deep, with counts of files by kind."""
import os, re
from collections import Counter, defaultdict
import common_lost as K
g = defaultdict(Counter)
for p, b, m, _ in K.rows('inv_c.tsv'):
    e = K.ent(p)
    if not e or not re.search(r'review|_rev\d', e): continue
    q = p[len(K.S) + 1:].split('\\'); n = len(e.split('\\'))
    k = '\\'.join(q[:n + 2]) if len(q) > n + 2 else '\\'.join(q[:n + 1]) if len(q) == n + 2 else e
    g[(e, k)][os.path.splitext(p)[1] or '(none)'] += 1
last = None
for (e, k), c in sorted(g.items()):
    if e != last: print('##', e); last = e
    print('   %-60s %5d %s' % (k[len(e):], sum(c.values()), dict(c.most_common(6))))
