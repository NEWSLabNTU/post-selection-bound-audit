"""Names only: what kinds of files lie in the folders of the list."""
import os, re
from collections import defaultdict
from pathlib import Path
H = Path(__file__).resolve().parent
S = r'C:\Users\12254\AppData\Local\Temp\claude\s\424216203035\scratchpad'
listed = [eval(l.strip().rstrip(','))[0] for l in (H.parent / 'real_list.txt').read_text('utf-8').splitlines() if l.strip()]
print(len(listed))
low = {x.lower() for x in listed}
def ent(p):
    q = p[len(S) + 1:].split('\\')
    for i in range(1, len(q) + 1):
        if (S + '\\' + '\\'.join(q[:i])).lower() in low: return '\\'.join(q[:i])
g = defaultdict(lambda: [0, 0, set()]); inn = out = 0
for x in (H / 'inv_c.tsv').read_text('utf-8', 'surrogatepass').split('\n'):
    q = x.split('\t')
    if len(q) != 4 or q[1] == 'LINK': continue
    e = ent(q[0])
    if not e: out += 1; continue
    inn += 1
    y = g[os.path.splitext(q[0])[1].lower()]; y[0] += 1; y[1] += int(q[1]); y[2].add(os.path.basename(q[0]) if len(y[2]) < 14 else '')
print('in the list', inn, 'outside', out)
for k, v in sorted(g.items(), key=lambda z: -z[1][0]): print('%-14s %7d %10.2f MB  %s' % (k or '(none)', v[0], v[1] / 1e6, sorted(v[2])[1:9]))
