"""Windows with fewer than 31 neighbours (0, 1, 12), which the made-up data never have. Compared with the original staged.py."""
from common2 import *
from fit29 import native, main
from types import SimpleNamespace as NS
import copy
KEEP = {d.n - 3: 0, d.n - 2: 1, d.n - 1: 12, 20: None}
base_window = d.window
def window(seed, i, large, good, kind='raw'):
    m, raw, y, cv, o = base_window(seed, i, large, good, kind)
    k = KEEP.get(i)
    if k is None: return m, raw, y, cv, o
    assert not m.outs
    slots = d.SLOTS[:k + 1] + [None] * (31 - k)
    menu = native.menu(slots, [])
    stage = dict(context=m.stage['context'][:k], outside=[])
    m = NS(**dict(vars(m), slots=slots, physical=menu, stage=stage, objects=stage, selected_ids={x['track_id'] for x in stage['context'][::3]}))
    raw = {a: b[:k + 1] for a, b in raw.items()}
    return m, raw, y, cv, o[:k]
d.window = window
count = lambda m: sum(s is not None for s in m.slots) - 1
def seed_inputs(seed, large, good, reads, kind='raw'):
    hold = []
    def source():
        for i in range(d.n):
            row = window(seed, i, large, good, kind); reads['F'] += 1; hold.append(row); yield row
    def side():
        for m, a, y, cv, o in hold:
            reads['second view'] += 1
            L = len(m.outs); common, ctx = main.features.history_columns(m.history, count(m) + L, L)
            yield m, a, [0.] * 18 if ctx is None else ctx, common[4], y
    def cert():
        for m, a, y, cv, o in hold:
            reads['C'] += 1
            yield m, d.certificate(seed, m.superset_index, a)
    def order():
        for m, a, y, cv, o in hold:
            reads['O_CERT'] += 1
            yield m.sid, [s for s in m.slots[1:] if s is not None], o
    view = NS(seed=seed, model='MTR', table=(np.arange(1, 10) * .5, np.full((10, 30, 2), .007)),
              tolerance=(1e-8, 1e-9), cuts=(8., 15.), stream=source(), independent=side())
    ms = [window(seed, i, large, good, kind)[0] for i in range(d.n)]
    binding = NS(seed=seed, counts=(d.n, sum(len(m.physical) for m in ms), sum(map(count, ms))), index=d.index,
                 **{k: d.H(('%d %s' % (seed, k)).encode()) for k in ('F', 'C', 'O', 'O_CERT')})
    return view, NS(seed=seed, ordered=d.ids, stream=cert()), order(), binding
d.seed_inputs = seed_inputs
z, box, _ = run('t3_new')
import check_records34
print('check_records34:', check_records34.verdict(HERE / 't3_new'))
import staged as old
reads = dict.fromkeys(('F', 'second view', 'C', 'O_CERT'), 0)
view, cert, order, binding = d.seed_inputs(20261006, 6, True, reads)
o = old.seed_stage(20261006, d.ids, range(d.n), view, d.draws, cert, order, d.Folder(HERE / 't3_old'), binding)
print('W1..W4, errors, duals equal to the original program:', all(np.array_equal(getattr(z.product, k), getattr(o.product, k)) for k in ('W1','W2','W3','W4')), np.array_equal(z.errors, o.errors), np.array_equal(z.C.locked, o.C.locked))
from old_journal35 import without_fde
f = HERE
print('journals without FDE columns equal:', (f/'t3_new'/'F').read_bytes() == without_fde((f/'t3_old'/'F').read_bytes()))
# independent numbers for the five aggregates
E = json.loads((f/'t3_new'/'F_endpoint').read_bytes().split(b'\n',1)[0])['document']['cells']
rows = []
for i in range(d.n):
    m, raw, y, cv, _ = window(20261006, i, 6, True)
    e = [1000*np.hypot(*(raw['traj'][j, raw['probs'][j].argmax(), 29].astype(float) - y[29])) for j in range(len(m.physical))]
    kind = [t[0] for t in m.physical]
    best = lambda g: max([0.] + [e[0]-e[j] for j in range(len(e)) if kind[j] == g])
    rows.append((e[0], best(2), best(1) if m.outs else 0.))
print('E, H, Hdel deviation from plain loops:', np.abs(np.mean(rows, 0) - [E[k]['point'] for k in ('E_FDE','H_FDE','Hdel_FDE')]))
