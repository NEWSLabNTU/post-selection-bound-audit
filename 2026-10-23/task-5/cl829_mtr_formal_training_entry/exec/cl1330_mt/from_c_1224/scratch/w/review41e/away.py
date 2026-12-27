"""away.py <run folder> <arm>... : the person's way out: the damaged records and every STATE (and HANDED) moved out of the run; then the line and an order."""
import sys
from lib import *
x = Case('new', at=sys.argv[1])
fs = [f for f in x.root.glob('records_%s/*' % S)]
gone = [f / a for f in fs for a in sys.argv[2:] if (f / a).exists()]
print('moved', [p.name for p in gone])
x.aside(*gone, *x.states(), *([x.handed] if x.handed.exists() else []))
for again in range(2):
    if x.handed.exists():
        break
    rc, _, said = x.entry(S)
    out = [json.loads(l) for l in sorted(x.admin.glob(S + '_*.out'))[-1].read_bytes().splitlines()]
    print('close exit', rc, [{k: v for k, v in o.items() if k in ('state', 'category', 'rc', 'open', 'unlogged')} for o in out], 'HANDED', x.handed.exists())
    x.order()
h = J(x.handed)
print('acceptance', h['acceptance'], 'open', h['open'], 'failure', h['handed']['failure'], sorted(h['handed']['receipts']))
