"""At the real size: a made-up seed of n windows with menus like the real ones, through staged_r10.seed_stage with everything as
registered but the fit of item 9: corrections, acts and choices are made up (three.one is replaced in memory), so its numbers mean
nothing. The projection fails once and is finished from a second pass; then the acceptance runs. From big.py of the second
reviewer of version 8 (records/evidence_r8/acceptance). Made-up data only. Usage:
  run_big40.py seed <new folder> <seed> <n> <a complete seed folder, for the form of the choices> <real|few>
  run_big40.py joint <new folder> <06> <07> <08>          the joint step on three such folders, and its acceptance"""
import sys, json, time, math, ctypes
from pathlib import Path
from types import SimpleNamespace as NS
import made35 as d
import numpy as np
import staged_r10 as staged
import check_records40 as K
import check_extra40 as X
import projection39
import fields31
from fit29 import native, main, features, dual


def peak():
    """Peak working set of this process in MB (Windows)."""
    class C(ctypes.Structure):
        _fields_ = [('cb', ctypes.c_ulong), ('faults', ctypes.c_ulong)] + [(k, ctypes.c_size_t) for k in ('peak', 'now', 'a', 'b', 'c', 'd', 'e', 'f')]
    c = C()
    c.cb = ctypes.sizeof(c)
    ctypes.windll.kernel32.GetCurrentProcess.restype = ctypes.c_void_p
    ctypes.windll.psapi.GetProcessMemoryInfo(ctypes.c_void_p(ctypes.windll.kernel32.GetCurrentProcess()), ctypes.byref(c), c.cb)
    return round(c.peak / 1e6)


if sys.argv[1] == 'joint':
    import mtr_parent29, paper29
    import mtr_sink40 as sink
    import run_sink_r1 as base
    t0, out, folders = time.time(), Path(sys.argv[2]), [Path(x) for x in sys.argv[3:6]]
    out.mkdir(parents=True)
    rec = [json.loads((f / 'receipts.json').read_bytes()) for f in folders]
    n = rec[0]['n']
    ids = tuple('%016x' % (7919 * i + 13) for i in range(n))
    index = d.H(json.dumps(ids).encode())
    draws = np.random.Generator(np.random.PCG64(20261115)).integers(0, n, (20000, n)).astype(np.int16)
    find = lambda f, arm: next(p for p in (f / 'later' / arm, f / arm) if p.exists())
    parts = {x['handed']['seed']: staged.restore(x['handed'], lambda arm, f=f: find(f, arm).read_bytes(), index) for x, f in zip(rec, folders)}
    r = staged.combined(parts, ids, draws, index)
    staged.beside(r, parts, ids)
    p = staged.paired(r, parts, draws)
    ticks = iter(range(1000, 2000))
    origin = base.Origin(out / 'aggregate')
    rc, note, _ = sink.finish(r, dual.COLUMNS, paper29, mtr_parent29, origin, base.Store(), lambda: next(ticks), offered=d.SEEDS, paired=p)
    d.check('%d windows, three seeds: written' % n, (rc, note), (0, 'main and supplement received'))
    d.check('projection, endpoints, and item 12b of three seeds on both sides complete',
            [x['status'] for x in (r.projection, r.endpoint, *r.profile['seeds'].values(), *r.profile['certificate'].values())], ['complete'] * 8)
    print('       joint step %.0f s, peak %d MB' % (time.time() - t0, peak()), flush=True)
    (out / 'folders.json').write_text(json.dumps([str(f) for f in folders]), 'utf-8')
    sys.exit(d.done())
folder, seed, n, scale, good, act_mode = Path(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4]), 1., True, 'few'
t0 = time.time()
ids = tuple('%016x' % (7919 * i + 13) for i in range(n))
draws = np.random.Generator(np.random.PCG64(20261115)).integers(0, n, (20000, n)).astype(np.int16)
index = d.H(json.dumps(ids).encode())
T = .1 * np.arange(1, 31)
OUT = ['x%03d' % j for j in range(240)]
SL = ['id%02d' % i for i in range(32)]
def shape_of(i):
    r = np.random.default_rng([seed * 0 + 5, i, 1])             # the same menus for the three seeds
    m = 31 if r.random() < .6 else int(r.integers(0, 31))
    if sys.argv[6] == 'few':
        L = 0 if m < 31 else int(r.choice([0, 1, 2, 3, 5], p=[.4, .3, .2, .08, .02]))
        return m, 33 if m == 31 and i % 500 == 7 else L
    # as counted on the real windows (report CL667): 3,247 of 5,858 have agents outside the 32 places, 1,084 more than 32; 96,660 agents outside in all
    m, u = (31, r.random()) if r.random() < 3247 / 5858 else (int(r.integers(0, 32)), None)
    L = 0 if u is None else 32 + min(200, 1 + int(r.exponential(29))) if u < 1084 / 3247 else 1 + int(r.binomial(31, r.beta(1.1, 1.5)))
    return m, L
def gen(i):
    m, L = shape_of(i)
    r = np.random.default_rng([seed, i, 2]); w = np.random.default_rng([5, i, 3])
    slots = SL[:m + 1] + [None] * (31 - m); outs = OUT[:L]
    menu = native.menu(slots, outs); na = len(menu)
    v = float(w.choice([0., w.uniform(0, .5), w.uniform(.5, 5), w.uniform(5, 33)], p=[.1, .15, .25, .5])); a = float(w.normal(scale=1.))
    tau = .1 * (np.arange(21) - 20)
    h, seen = np.zeros((32, 21, 39)), np.ones((32, 21), bool)
    h[0, :, 0] = v * tau + .5 * a * tau ** 2; h[0, :, 1] = .01 * w.normal(size=21); h[0, :, 35] = v
    if w.random() < .05: seen[0, :20] = w.random(20) < .4
    if w.random() < .002: seen[0, :20] = False
    stage = dict(context=[d.obj(k, j, w) for j, k in enumerate(SL[1:m + 1])], outside=[d.obj(k, 31 + j, w) for j, k in enumerate(outs)])
    if w.random() < .97:                                        # cyclists are rare
        for o in stage['context'] + stage['outside']:
            if o['object_type'] == 'CYCLIST': o['object_type'] = 'VEHICLE'
    chosen = {o['track_id'] for o in stage['context'][::3] + stage['outside'][::2]}
    s = T / 3
    cv = d.gate_cv(h[0, :, :2], seen[0])
    y = np.column_stack([v * T + .5 * a * T ** 2, .3 * w.normal() * s ** 2]) + scale * np.column_stack([w.normal() * s, 2 * w.normal() * s ** 2])
    y = y.astype(np.float32).astype(np.float64)
    tail = math.exp(r.normal() * .8)                            # heavy-tailed errors
    end = scale * tail * r.normal(size=(64, 1, 2))
    base = y + end * s[None, :, None]
    slot, col = np.array([[t[1], t[2]] for t in menu]).T
    size = .3 * r.normal(size=33)[slot] * (slot > 0) + .3 * r.normal(size=241)[col] * (col >= 0)
    if r.random() < .3: size *= 0                               # nothing moves: exact ties
    move = scale * size[:, None, None] * r.normal(size=(na, 1, 2)) * s[None, :, None]
    q = (base[None] + move[:, None]).astype(np.float32)
    lead = int(r.integers(64)); p = r.uniform(.001, .02, (na, 64)); leads = np.where(r.random(na) < .1, r.integers(64, size=na), lead); leads[0] = lead
    p[np.arange(na), leads] = .3 + r.random(na); p /= p.sum(1)[:, None]
    six = np.r_[lead, r.choice([k for k in range(64) if k != lead], 5, replace=False)]
    keep = np.tile(six, (na, 1))
    for j in np.flatnonzero(r.random(na) < .2):
        if j and not (keep[j] == (z := int(r.integers(64)))).any(): keep[j, 3] = z
    keep = np.array([k[r.permutation(6)] for k in keep])
    raw = dict(probs=p, traj=q, kept_ids=keep, kept_traj=q[np.arange(na)[:, None], keep], top1=p.argmax(1).astype(np.int16),
               a_type=[t[0] for t in menu], o_slot=[t[1] for t in menu], i_index=[t[2] for t in menu])
    M = NS(sid=ids[i], ego=SL[0], superset_index=i, lexical=i, slots=slots, outs=outs, physical=menu, stage=stage, objects=stage,
           selected_ids=chosen, history=dict(s0_obj_trajs=h, s0_obj_trajs_mask=seen))
    return M, raw, y, (None if cv is None else cv + scale * 12 * s[:, None] if good else y.copy()), (q[1:m + 1, 0] if m else np.zeros((0, 30, 2)))
lib = main.library()
loss = lambda z, y: 1000 * np.linalg.norm(z - y, axis=1).mean()
template = json.loads((Path(sys.argv[5]) / 'F_statistics').read_bytes().split(b'\n', 1)[0])['choices']
FOLD = np.array([features.scenario_fold(x) for x in ids])
TAU = {k: {r['outer_fold']: fields31.back(r['chosen'])['tau'] for r in x} for k, x in template.items() if k != 'C|F0'}
def one(core, model, sd, idl, origin, cuts, table, M, stream, side, tol):
    r = np.random.default_rng([seed, 9]); base, err = [], []
    c = scale * .01 * r.normal(size=(n, 1, 2)) * T[None, :, None]; q6 = scale * .02 * r.normal(size=(n, 1, 2)) * T[None, :, None]
    chance = r.random(n); quiet = {k: np.isin(FOLD, [a for a, y in x.items() if y == np.inf]) for k, x in TAU.items()}
    act6 = (chance < .4) & ~quiet['N6|F0']; actS = np.zeros(n, bool); jS = np.full(n, -1)
    tot = {k: np.zeros(n) for k in ('b', 'n6', 's')}; pairs = []; kinds = []; menus = []; lens = []; external = np.zeros(n)
    train = main.analysis_core.CorrectionTable(*table)
    sp, stream_sizes = [], []
    for i, (m, raw, y, cv, o) in enumerate(stream):
        row = native.reduce_window(lib, model, m, raw, y, cv, o, cuts, i)
        base.append(row.base); err.append(float(row.loss.J[0]))
        x, sw = row.Y[0], np.flatnonzero(row.kind == 2)
        act6[i] = act6[i] and len(sw) > 0
        if not act6[i]: q6[i] = 0
        J0 = row.loss.J[0]
        tot['b'][i] = J0 - loss(x - c[i], y); tot['n6'][i] = J0 - loss(x - c[i] - q6[i], y) if act6[i] else tot['b'][i]
        on = len(sw) and (act_mode == 'all' or act_mode == 'few' and r.random() < .3 and not quiet['S|F0'][i])
        k = 0
        if on:
            actS[i] = True; jS[i] = int(r.integers(len(sw))); k = int(sw[jS[i]])
            tot['s'][i] = J0 - loss(row.Y[k] - c[i], y)
        else: tot['s'][i] = tot['b'][i]
        pairs.append(tuple(float(z[g]) for g in (0, k) for z in (row.loss.J, row.loss.last)))
        menus.append((m.sid, tuple(m.slots), tuple(m.outs), row.y)); lens.append(row.L); sp.append(row.v); stream_sizes.append(range(len(m.physical)))
        external[i] = float(staged.cl244_core.corr_gain(x - y, train(np.array([row.v]))[0]))
    print('       stream of F %.0f s, %d inputs, %d windows with an input to replace, %d with more than 32' % (time.time() - t0, sum(len(x) for x in stream_sizes), sum(L > 0 for L in lens), sum(L > 32 for L in lens)), flush=True)
    stats = lib.items.cl197_bootstrap(base, M[:2000]); gate = lib.items.usability_gate(stats)
    if not gate['pass']: return NS(gate=gate, archive=stats), np.array(err)
    b, n6, s = tot['b'], tot['n6'], tot['s']
    can = np.array([L > 0 for L in lens])
    same = np.array([TAU['N6-1se'][a] == TAU['N6|F0'][a] for a in FOLD])           # one threshold: the same acts; else a part of them
    acts = {'C|F0': can.copy(), 'S|F0': actS, 'N6|F0': act6, 'M1': act6.copy(), 'N6-1se': act6 & (same | (chance < .2)) & ~quiet['N6-1se']}
    totals = {'baseline': b, 'S|F0': s, 'N6|F0': n6}
    for k in ('C|F0', 'CG|F0', 'S|F0', 'Sdonor|F0', 'N1|F0', 'N2|F0', 'N3|F0', 'N4|F0', 'N5|F0', 'N6|F0', 'N6-1se', 'M1', 'M2'):
        acts.setdefault(k, can & (r.random(n) < .5) & ~quiet.get(k, np.zeros(n, bool)))
        totals.setdefault(k, np.where(acts[k], b + scale * r.normal(size=n), b))
    first = np.flatnonzero(act6)[0]
    totals['N1|F0'][first], acts['N1|F0'][first] = b[first], can[first]            # an act with a gain of exactly nothing
    fit = NS(baseline=b, external=external, totals={k: totals[k] for k in ('baseline', *acts)}, acted=acts, per_fold=template, s_choice=jS, calibration=c, n6_fixed=q6)
    cells = {(a, z): np.abs(r.normal(size=n)) * scale * 100 for a in ('swap', 'native') for z in ('true', 'sign', 'rot', 'donor')}
    don = [tuple(int(x) for x in r.integers(0, n, 20)) if r.random() < .999 else () for _ in range(n)]
    for a in ('swap', 'native'): cells[a, 'donor'][[len(x) == 0 for x in don]] = np.nan
    z = NS(gate=gate, stats=stats, fit=fit, W4=n6 - b, W2=s - n6, W1=s - b, W3=external, placebo=(cells, don), fixed_menu=tuple(menus))
    e = lambda x: x + 1e-10 * r.normal(size=n)
    z.independent = dict(C=e(b), W3=e(external), W4=e(z.W4), W1=e(z.W1), W2=e(z.W2))
    acted = int(actS.sum()); empty = sum(L == 0 for L in lens)
    z.native27 = dict(zip(('S0_ADE30_mm', 'S0_FDE30_mm', 'S_native_ADE30_mm', 'S_native_FDE30_mm'), (math.fsum(x) / n for x in zip(*pairs))))
    z.native27.update(windows=n, empty_swap=empty, abstain_nonempty=n - acted - empty, acted=acted)
    z.executed29 = main.executed_share(z, [NS(L=L) for L in lens], acted, tol[0])
    return z, np.array(err)
staged.three.one = one
shapes = [shape_of(i) for i in range(n)]
binding = NS(seed=seed, counts=(n, sum(1 + m + m * L for m, L in shapes), sum(m for m, _ in shapes)), index=index,
             **{k: d.H(('%d %s' % (seed, k)).encode()) for k in ('F', 'C', 'O', 'O_CERT')})
view = NS(seed=seed, model='MTR', table=(np.arange(1, 10) * 3., np.full((10, 30, 2), .007 * scale)), tolerance=(1e-8, 1e-9), cuts=(8., 15.),
          stream=(gen(i) for i in range(n)), independent=None)
def cstream():
    for i in range(n):
        M, raw, y, cv, o = gen(i); r = np.random.default_rng([seed, i, 4])
        q = raw['traj'] + (scale * .002 * r.normal(size=raw['traj'].shape)).astype(np.float32)
        yield M, dict(raw, traj=q, kept_traj=q[np.arange(len(q))[:, None], raw['kept_ids']])
def corder():
    for i in range(n):
        M, raw, y, cv, o = gen(i); yield M.sid, [s for s in M.slots[1:] if s is not None], o
box = d.Folder(folder)
right = projection39.identity


def fails(*_):
    raise MemoryError('made-up')


projection39.identity = fails
z = staged.seed_stage(seed, ids, range(n), view, draws, NS(seed=seed, ordered=ids, stream=cstream()), corder(), box, binding)
print('       label stream, statistics and records %.0f s, peak %d MB' % (time.time() - t0, peak()), flush=True)
d.check('%d windows: the projection alone is open' % n, (z.product.gate['pass'], z.failure, staged.unfinished(z)), (True, None, ['F_projection']))
projection39.identity = right
t1 = time.time()
second = lambda: ((M, raw) for M, raw, *_ in (gen(i) for i in range(n)))
left = staged.finish(z, d.Folder(folder / 'later'), draws, second(), None)
print('       finish() with a second pass of F %.0f s, peak %d MB' % (time.time() - t1, peak()), flush=True)
d.check('finished from a second pass without labels', (left, z.projection['status'], sorted(p.name for p in (folder / 'later').iterdir())), ([], 'complete', ['F_projection_2']))
handed = staged.handed(z)
(folder / 'receipts.json').write_text(json.dumps(dict(handed=handed, passed=True, n=n, menus=sys.argv[6]), indent=1), 'utf-8')
del z, view
t1 = time.time()
c, bad, st, ofc, held, line = K.verdict(folder, folder / 'later')
print('       acceptance %.0f s, peak %d MB; %s; %d values held back' % (time.time() - t1, peak(), line, len(held)), flush=True)
d.check('the records are accepted', (c, bad, st, ofc), (0, [], 'accepted', []))
sys.exit(d.done())
