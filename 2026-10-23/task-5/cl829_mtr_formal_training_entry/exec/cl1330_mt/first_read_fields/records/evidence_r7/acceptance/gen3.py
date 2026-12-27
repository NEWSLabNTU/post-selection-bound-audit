"""One seed through staged_r7 with changes the sealed made-up seeds never had. Usage: gen3.py <seed> <new folder> <mode ...>
menus   windows with no outside candidate have fewer neighbours, as in the real set: 0, 1, 2, 5, 12; the last window has none
top1    the most probable path is the same for every input except in three windows (small cells 'top1 ... ')
flat    in all windows but three every deletion leaves the trajectories of S0 (few windows with |D|>1 mm)
six     as flat, but six windows keep their deletions (more than four, some draws without one)
nocert  no C arm offered
F_projection etc.: names whose write fails"""
from common3 import *
from types import SimpleNamespace as NS
seed, folder, modes = int(sys.argv[1]), HERE / sys.argv[2], sys.argv[3:]
FEW = {d.n - 1: 0, d.n - 2: 1, d.n - 3: 2, 10: 5, 12: 12}
def cut(row, m2):
    m, raw, y, cv, o = row
    slots = d.SLOTS[:1 + m2] + [None] * (31 - m2)
    menu = native.menu(slots, [])
    k = np.arange(1 + m2)
    raw = {a: (np.asarray(b)[k] if not isinstance(b, list) else b[:1 + m2]) for a, b in raw.items()}
    stage = dict(context=m.stage['context'][:m2], outside=[])
    h = dict(m.history)
    m = NS(sid=m.sid, ego=m.ego, superset_index=m.superset_index, lexical=m.lexical, slots=slots, outs=[], physical=menu, stage=stage, objects=stage,
           selected_ids=m.selected_ids, history=h)
    return m, raw, y, cv, o[:m2]
def window(i):
    row = d.window(seed, i, 6, True, 'raw')
    m, raw, y, cv, o = row
    if 'top1' in modes and i not in (7, 8, 11):
        raw['probs'][:] = raw['probs'][0]; raw['top1'] = raw['probs'].argmax(1).astype(np.int16)
    if ('flat' in modes and i not in (7, 8, 11)) or ('six' in modes and i not in (7, 8, 11, 13, 14, 15)):
        raw['traj'][1:32] = raw['traj'][0]; raw['kept_ids'][1:32] = raw['kept_ids'][0]
        raw['probs'][1:32] = raw['probs'][0]; raw['top1'] = raw['probs'].argmax(1).astype(np.int16)
        raw['kept_traj'] = raw['traj'][np.arange(len(raw['traj']))[:, None], raw['kept_ids']]
    if 'menus' in modes and i in FEW: row = cut((m, raw, y, cv, o), FEW[i])
    return row
rows = [window(i) for i in range(d.n)]
occ = lambda m: sum(s is not None for s in m.slots) - 1
def side():
    for m, a, y, cv, o in rows:
        L = len(m.outs); common, ctx = main.features.history_columns(m.history, occ(m) + L, L)
        yield m, a, [0.] * 18 if ctx is None else ctx, common[4], y
view = NS(seed=seed, model='MTR', table=(np.arange(1, 10) * .5, np.full((10, 30, 2), .007)), tolerance=(1e-8, 1e-9), cuts=(8., 15.), stream=iter(rows), independent=side())
counts = (d.n, sum(len(m.physical) for m, *_ in rows), sum(occ(m) for m, *_ in rows))
binding = NS(seed=seed, counts=counts, index=d.index, **{k: d.H(('%d %s' % (seed, k)).encode()) for k in ('F', 'C', 'O', 'O_CERT')})
def certificate(m, a):
    if 'menus' in modes and m.superset_index in FEW:
        full = d.window(seed, m.superset_index, 6, True, 'raw')[1]
        c = d.certificate(seed, m.superset_index, full)
        k = len(m.physical)
        return {q: (v[:k] if isinstance(v, list) else np.asarray(v)[:k]) for q, v in c.items()}
    return d.certificate(seed, m.superset_index, a)
cert = NS(seed=seed, ordered=d.ids, stream=((m, certificate(m, a)) for m, a, *_ in rows))
order = ((m.sid, [s for s in m.slots[1:] if s is not None], o) for m, a, y, cv, o in rows)
box = d.Folder(folder, [x for x in modes if x[:2] in ('F_', 'C_')])
z = staged.seed_stage(seed, d.ids, range(d.n), view, d.draws, None if 'nocert' in modes else cert, order, box, binding)
(folder / 'receipts.json').write_text(json.dumps(dict(handed=staged.handed(z), passed=bool(z.product.gate['pass']))), 'utf-8')
print('gate', z.product.gate['pass'], '| projection', z.projection['status'], z.projection['failure'], '| 12b', z.profile['status'], '| C', z.failure, z.profile_C and z.profile_C['status'], '| ends', z.endpoint['status'],
      '| unrecorded', z.unrecorded, '| unfinished', staged.unfinished(z))
if z.projection['status'] == 'complete':
    print('suppressed', z.projection['suppressed'])
    print('intervals', {k: (v['valid'], v['na'], v['interval'] is not None) for k, v in z.projection['intervals'].items()})
code, bad = K.verdict(folder)
print('check_records36:', code, bad)
