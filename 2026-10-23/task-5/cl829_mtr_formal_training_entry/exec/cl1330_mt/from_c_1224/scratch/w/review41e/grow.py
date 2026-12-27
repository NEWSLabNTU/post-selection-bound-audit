"""grow.py <run folder> : C died with the process. One record is away at the first close and back at the second."""
import sys
from lib import *
x = Case('new', at=sys.argv[1])
p = x.root / ('records_%s/stage_01/F_endpoint' % S)
def go():
    rc, _, said = x.entry(S)
    out = [json.loads(l) for l in sorted(x.admin.glob(S + '_*.out'))[-1].read_bytes().splitlines()]
    print('close exit', rc, [{k: v for k, v in o.items() if k in ('state', 'category', 'rc', 'open', 'unlogged')} for o in out], 'HANDED', x.handed.exists())
to = x.aside(p); go()
os.rename(to / p.name, p); go()
if x.handed.exists():
    h = J(x.handed); print('open', h['open'], 'judged', h['judged'], 'failure', h['handed']['failure'], 'acceptance', h['acceptance'])
