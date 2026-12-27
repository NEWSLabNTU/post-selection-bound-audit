import re
from collections import Counter
from pathlib import Path
H = Path(__file__).resolve().parent
S = r'C:\Users\12254\AppData\Local\Temp\claude\s\424216203035\scratchpad'
R = str(H.parents[2])
for n in ('inv_d.tsv', 'inv_c.tsv'):
    k = Counter(); ex = {}
    for x in (H / n).read_text('utf-8', 'surrogatepass').split('\n'):
        q = x.split('\t')
        if len(q) == 4 and q[1] == 'LINK':
            t = q[3].replace('\\\\?\\', '')
            c = 'to C scratch' if t.lower().startswith(S.lower()) else 'to D task' if t.lower().startswith(R.lower()) else 'other'
            k[c] += 1; ex.setdefault(c, []).append((q[0].replace(R, 'R').replace(S, 'S'), t.replace(R, 'R').replace(S, 'S')))
    print(n, dict(k))
    for c, v in ex.items():
        for a, b in v[:12] if c != 'other' else v[:40]: print('   ', c, a, '->', b)
