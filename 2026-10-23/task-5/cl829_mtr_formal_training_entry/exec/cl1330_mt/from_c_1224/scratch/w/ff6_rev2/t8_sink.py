"""mtr_sink34: a fault or an interrupt at every new member and at two together; order; exit record."""
from common2 import *
import copy
import mtr_sink34 as sink, mtr_parent29, paper29, run_sink_r1 as base
from fit29 import dual
N = sink.NAMES
J = lambda p: json.loads(Path(p).read_bytes())
parts = {}
for x in ('s06', 's07', 's08'):
    z = staged.restore(J(SEALED / x / 'receipts.json')['handed'], lambda arm: (SEALED / x / arm).read_bytes(), d.index); parts[z.seed] = z
r = staged.combined(parts, d.ids, d.draws, d.index); staged.beside(r, parts, d.ids); p = staged.paired(r, parts, d.draws)
top = HERE / 't8'; top.mkdir()
class Store(base.Store):
    def __init__(s, boom): super().__init__(); s.boom = boom
    def put(s, path, data):
        if s.boom.get(path.name): raise s.boom[path.name]
        return super().put(path, data)
def go(name, res=r, boom={}, interrupt=(), refuse=()):
    o = base.Origin(top / name, interrupt=[N[k] for k in interrupt], refuse=[N[k] for k in refuse]); t = iter(range(10 ** 6))
    try: rc = sink.finish(res, dual.COLUMNS, paper29, mtr_parent29, o, Store({N[k]: v for k, v in boom.items()}), lambda: next(t), offered=d.SEEDS, paired=p)[0]
    except BaseException as e: rc = 'raised ' + type(e).__name__
    e = J(o.root / N['exit']) if (o.root / N['exit']).exists() else None
    same4 = [(o.root / N[k]).read_bytes() == (SEALED / 'jointA/aggregate' / N[k]).read_bytes() if (o.root / N[k]).exists() else None for k in ('primary', 'supplement', 'certificate', 'statistics', 'projection', 'profile', 'endpoint')]
    print(name, '|', rc, '| bound', [k for n, _ in o.bound for k in N if N[k] == n], '| same bytes', same4, '| status', e and e['status'], '| notes', e and {k: e[k + '_note'] for k in ('certificate', 'statistics', 'projection', 'profile', 'endpoint')}, '| second', e and e['second_read_requested'])
go('good')
for k in ('statistics', 'projection', 'profile', 'endpoint'):
    go('interrupt bind ' + k, interrupt=[k]); go('interrupt put ' + k, boom={k: SystemExit(3)}); go('memory put ' + k, boom={k: MemoryError()})
go('three interrupts', interrupt=['statistics', 'profile', 'endpoint'])
go('interrupt main', interrupt=['primary'])
q = copy.copy(r); q.endpoint = dict(r.endpoint, x=float('nan')); go('nan in endpoint', res=q)
q = copy.copy(r); q.projection = None; go('projection None', res=q)
