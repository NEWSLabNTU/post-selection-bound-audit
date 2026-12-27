"""closeit.py <new|old> <run folder> [order] : give the line again; say what happens."""
import sys
from lib import *
x = Case(sys.argv[1], at=sys.argv[2])
for again in range(2 if 'order' in sys.argv[3:] else 1):
    rc, _, said = x.entry(S)
    out = [json.loads(l) for l in sorted(x.admin.glob(S + '_*.out'))[-1].read_bytes().splitlines()]
    print('close exit', rc, [{k: v for k, v in o.items() if k in ('state', 'category', 'rc', 'open', 'unlogged')} for o in out], 'HANDED', x.handed.exists())
    if x.handed.exists() or 'order' not in sys.argv[3:]:
        break
    if x.states():
        x.order()
if x.handed.exists():
    h = J(x.handed)
    print({k: v for k, v in h.items() if k not in ('handed', 'release')}, {k: (sorted(v) if k == 'receipts' else v) for k, v in h['handed'].items()})
