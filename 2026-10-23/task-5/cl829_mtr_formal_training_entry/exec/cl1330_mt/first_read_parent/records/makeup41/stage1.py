"""stage1.py <parts.json> <seed> <new folder> <gates> [kinds ...]: the seed's whole stage (staged_r10.seed_stage) on the files, read by ledger41.Source and
order_view, and once more on Made.rows() in memory. Both must seal the same records; the gate must be the one asked for."""
import json, sys, time
from pathlib import Path
from types import SimpleNamespace as NS
Q = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(Q / 'rehearsal'))
import makeup41 as M
import numpy as np
import ledger41, staged_r10 as staged
from fit29 import main, items18_k31
from primary_local import order_view
d = M.d
parts, seed, out, gates = json.loads(Path(sys.argv[1]).read_bytes())['parts'], int(sys.argv[2]), Path(sys.argv[3]).resolve(), sys.argv[4]
LOG = []


def check(name, observed, expected):
    LOG.append(observed == expected)
    print(('ok   ' if LOG[-1] else 'FAIL ') + name + '\n       observed ' + repr(observed)[:600] + '\n       expected ' + repr(expected)[:600], flush=True)


print('ledger41.py', M.H((Q / 'code/ledger41.py').read_bytes()))
src = ledger41.Source(ledger41.Files(), parts['inputs'], parts['ledgers'], parts['counts'], 'latest_consecutive_pair')
src.roster(); src.histories(); src.open(seed)
made = M.Made(tuple(sys.argv[5:]), gates)
check('roster', (src.ids, src.origin, src.lexical), (d.ids, tuple(f.superset_index for f in made.fixed), tuple(f.lexical for f in made.fixed)))
cuts = tuple(items18_k31.history_tertile_cuts([f.stage for f in made.fixed]))
check('history cuts', src.cuts, cuts)
check('windows whose two constant velocities differ', src.cv_rules_differ, 2)
check('fixed parts and histories equal those in memory', sum(json.dumps(src.meta(i).stage, sort_keys=True) == json.dumps(f.stage, sort_keys=True) and list(src.meta(i).slots) == f.slots
      and list(src.meta(i).physical) == f.menu and all(np.array_equal(v, f.arrays[k]) for k, v in src.meta(i).history.items()) for i, f in enumerate(made.fixed)), d.n)
e = parts['labels']['seeds'][str(seed)]
with np.load(e['truth']['path']) as z:
    truth = dict(zip([str(x) for x in z['ids']], z['y']))
ann = {k: frozenset(v['selected']) for k, v in json.loads(Path(e['annotations']['path']).read_bytes()).items()}


def files():
    sel = lambda m: m.selected_ids if m.selected_ids is not None else ann.get(m.sid, frozenset())
    def pick(m):
        m.selected_ids = ann.get(m.sid, frozenset())
        return m
    def F():
        for i, (m, raw, side, oside, ar) in enumerate(src.formal(seed)):
            yield pick(m), raw, truth[m.sid], src.cv[i], order_view.project('F', seed, m, side, oside, ar)
    pending = []
    def C():
        for m, raw, side, oside, ar in src.certificate(seed):
            pending.append(order_view.project('C', seed, m, side, oside, ar))
            yield m, raw
    def O():
        while True:
            if not pending: return
            yield pending.pop(0)
    return F, C, O, ledger41.table(src.files, parts['tables'][str(seed)], seed)


def memory():
    pending = []
    def F():
        for r in made.rows(seed):
            yield r.m, r.F, r.y, r.cv, r.order
    def C():
        for r in made.rows(seed):
            pending.append((r.m.sid, tuple(s for s in r.m.slots[1:] if s), r.order))
            yield r.m, r.C
    def O():
        while pending:
            yield pending.pop(0)
    return F, C, O, (np.arange(1, 10) * .5, np.full((10, 30, 2), .007))


def run(name, F, C, O, table):
    def second():
        for m, a, y, cv, o in F():
            L = len(m.outs)
            common, ctx = main.features.history_columns(m.history, d.occupied(m) + L, L)
            yield m, a, [0.] * 18 if ctx is None else ctx, common[4], y
    view = NS(seed=seed, model='MTR', table=table, tolerance=(1e-8, 1e-9), cuts=cuts, stream=F(), independent=second())
    pins = parts['ledgers'][str(seed)]
    binding = NS(seed=seed, counts=tuple(parts['counts']), index=src.index, F=pins['F']['receipt'], C=pins['C']['receipt'], O=pins['O']['closed'], O_CERT=pins['O_CERT']['closed'])
    t = time.time()
    z = staged.seed_stage(seed, d.ids, src.origin, view, d.draws, NS(seed=seed, ordered=d.ids, stream=C()), O(), d.Folder(out / name), binding)
    print('       %s: gate %s, C %s, open %s, unrecorded %s, %.0f s' % (name, z.product.gate, z.failure, staged.unfinished(z), z.unrecorded, time.time() - t))
    return z


a, b = run('files', *files()), run('memory', *memory())
want = gates[M.SEEDS.index(seed)] == 'p'
due = {'F', 'F_product', 'F_statistics', 'F_acted', 'F_projection', 'F_profile', 'F_endpoint'} | ({'C', 'C_product', 'C_profile'} if want else set())
check('gate', a.product.gate['pass'], want)
check('records sealed, nothing open, C without a fault', (set(a.receipts), staged.unfinished(a), a.unrecorded, a.failure), (due, [], {}, None))
check('files and memory seal the same records', a.receipts, b.receipts)
if 'still' not in sys.argv:
    check('states of the supplements', [x and x['status'] for x in (a.projection, a.profile, a.endpoint, a.profile_C)],
          ['complete'] * 4 if want else [b.projection['status'], b.profile['status'], b.endpoint['status'], None])
print('checks=%d failed=%d' % (len(LOG), LOG.count(False)))
sys.exit(1 if LOG.count(False) else 0)
