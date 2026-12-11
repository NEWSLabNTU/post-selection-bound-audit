"""CL999G supplement 04, group U: synthetic unit cases for branches rehearsal A cannot reach.
v02 supersedes v01 5e3e2f08 (run at #6525/#6531, 12/12): U12 uses 1-based ledger slots and adds a slot shift.

usage: python -I -B selftest_g4.py CODE_G4 CODE_R3 BOUND_DIR INPUTS_DIR
Synthetic arrays only.  Prints case names, PASS/FAIL and small synthetic numbers.  exit 0 when all pass.
"""

import importlib
import importlib.util
import math
import sys
import traceback
from pathlib import Path

CODE, R3, BOUND, INPUTS = (Path(a) for a in sys.argv[1:5])
sys.path[:0] = [str(CODE), str(BOUND), str(R3)]

import numpy as np  # noqa: E402

import join_stats as st  # noqa: E402
import join_labels as jl  # noqa: E402
import day_bands as DB  # noqa: E402

spec = importlib.util.spec_from_file_location('cl162reg', INPUTS / 'cl162' / '__init__.py',
                                              submodule_search_locations=[str(INPUTS / 'cl162')])
pkg = importlib.util.module_from_spec(spec)
sys.modules['cl162reg'] = pkg
spec.loader.exec_module(pkg)
PC = importlib.import_module('cl162reg.core')
RP = importlib.import_module('cl162reg.report')
SI = RP.load_stat_inference(str(INPUTS / 'stat_inference.py'))
RESULTS = []


def case(name):
    def wrap(fn):
        try:
            d = fn()
            RESULTS.append(True)
            print('CASE %-30s PASS %s' % (name, d or ''))
        except Exception as exc:                                          # noqa: BLE001
            RESULTS.append(False)
            print('CASE %-30s FAIL %s: %s' % (name, type(exc).__name__, exc))
            traceback.print_exc(file=sys.stdout)
        return fn
    return wrap


def check(c, why):
    if not c:
        raise AssertionError(why)


class Dev:
    """Tiny population: days d0..d(D-1), recordings per day, windows per recording."""

    def __init__(self, layout):
        self.day, self.rec, self.rec_members, self.day_recs = [], [], [], []
        e = 0
        for d, recs in enumerate(layout):
            self.day_recs.append([])
            for w in recs:
                r = len(self.rec_members)
                self.day_recs[d].append(r)
                self.rec_members.append(list(range(e, e + w)))
                self.day += [d] * w
                self.rec += [r] * w
                e += w
        self.day, self.rec, self.n = np.array(self.day), np.array(self.rec), e


@case('U1_connected_blocks')
def _():
    pairs = {}
    for i in range(150):                       # block of 150 vehicle-days: 15 vehicles x 10 dates, complete bipartite
        pairs['b1_%03d' % i] = ('v%d' % (i // 10), 'D%d' % (i % 10))
    for i in range(92):
        pairs['b2_%03d' % i] = ('w%d' % (i % 4), 'E%d' % (i % 23))
    pairs['b3_000'] = ('x0', 'F0')
    sizes, block = st.connected_blocks(pairs)
    check(sizes == [150, 92, 1] and block['b3_000'] == 3 and block['b2_005'] == 2, 'sizes %s' % sizes)
    pairs['b3_001'] = ('x0', 'D0')                 # one extra edge joins block 3 into block 1
    sizes2, _ = st.connected_blocks(pairs)
    check(sizes2 != [150, 92, 1], 'mutated graph still (150, 92, 1)')
    return 'sizes %s; one extra edge -> %s (NA branch)' % (sizes, sizes2)


@case('U2_display_threshold')
def _():
    check(st.shown({'windows': 30, 'days': 5}) and not st.shown({'windows': 29, 'days': 5})
          and not st.shown({'windows': 30, 'days': 4}), 'threshold')
    g = st.gated({'value': 1.0, 'windows': 29, 'recordings': 3, 'days': 5})
    check('value' not in g and g['windows'] == 29, 'suppressed cell shows a value')
    return '30w/5d shown; 29w or 4d counts only'


@case('U3_o18_single_unit_side')
def _():
    from types import SimpleNamespace
    import join_registered as JR
    dev = Dev([[6]] * 12)                                     # 12 vehicle-days, one recording of 6 windows each
    vehicles = ['A', 'A'] + ['V%d' % d for d in range(2, 12)]
    dates = ['x%d' % (d // 2) for d in range(12)]
    dev.city = np.array(['boston'] * dev.n, dtype=object)
    dev.vday = np.array(['vd%02d' % d for d in dev.day], dtype=object)
    dev.vehicle = np.array([vehicles[d] for d in dev.day], dtype=object)
    dev.date = np.array([dates[d] for d in dev.day], dtype=object)
    dev.day_city = ['boston'] * 12
    daily = [{'day': ['boston', 'vd%02d' % d], 'vehicle_seen_dev': vehicles[d] == 'A', 'date_seen_dev': d < 6,
              'vehicle_seen_training': d < 6, 'same_city_date_seen_training': None} for d in range(12)]
    s0 = 10.0 + dev.day
    cmed = s0 - 1.0
    n6 = cmed - np.where(dev.day < 6, 0.5, 0.2)
    arms = [{'S0': s0, 'C-med': cmed, 'N6': n6, 'S': n6 - 0.1} for _ in range(3)]
    ctx = SimpleNamespace(pop=dev, common={'exposure': {'daily_flags': daily}}, sids=[1, 2, 3], arms=arms, PC=PC,
                          reporter=SimpleNamespace(H=np.zeros((3, 1, dev.n))))
    out = JR.o18_marginal(ctx)['indicators']
    single = out['vehicle_seen_dev']['unseen_minus_seen']['average']['N6 - C-med']
    check(isinstance(single, str), 'one-vehicle side shows %r' % single)
    d = out['date_seen_dev']['unseen_minus_seen']
    check(abs(d['1']['N6 - C-med'] - (-0.3)) < 1e-12 and abs(d['average']['N6 - C-med'] - (-0.3)) < 1e-12, d['1'])
    check(out['same_city_date_seen_training'].get('status') == 'NA', 'all-None training flag not NA')
    return 'one vehicle on the seen side -> not shown; 3 vs 3 dates -> %.3f; all-None flag -> NA' % d['1']['N6 - C-med']


@case('U4_quintiles_type7')
def _():
    x = np.arange(1, 11, dtype=float)
    cuts = st.quintile_cuts(PC, x)
    check(np.allclose(cuts, [2.8, 4.6, 6.4, 8.2], rtol=0, atol=1e-12), 'cuts %s' % cuts)
    probe = np.array([cuts[0], np.nextafter(cuts[0], np.inf), cuts[3], np.nextafter(cuts[3], np.inf)])
    q = st.quintile_of(cuts, probe)
    check(q.tolist() == [1, 2, 4, 5], 'classes %s' % q.tolist())
    const = st.quintile_cuts(PC, np.full(7, 3.0))
    check(st.quintile_of(const, np.full(7, 3.0)).tolist() == [1] * 7, 'constants not all in Q1')
    return 'cuts %s; Q1 is x <= c1; constants all Q1' % cuts


@case('U5_rank_regression')
def _():
    rng = np.random.default_rng(1)
    n = 40
    Ja = rng.normal(size=n)
    Hb = rng.normal(size=n)
    Ha = Hb + 0.1 * rng.normal(size=n)
    r = st.rank_residual_corr(Ha, Hb, [Ja, Ja.copy(), np.ones(n), rng.normal(size=n)], ['Ja', 'Jb', 'L', 'v0'])
    check(('L', 'constant') in r['dropped_columns'] and ('Jb', 'collinear') in r['dropped_columns'], r['dropped_columns'])
    check(r['p'] == 3 and r['value'] is not None and r['value'] > 0.5, 'p %s value %s' % (r['p'], r['value']))
    small = st.rank_residual_corr(Ha[:3], Hb[:3], [Ja[:3]], ['Ja'])
    check(small['value'] is None and small['reason'] == 'n < p + 2', small)
    return 'constant and collinear columns dropped (p=3), r=%.3f; n<p+2 -> NA' % r['value']


@case('U6_weighted_auc')
def _():
    s = np.array([1.0, 2.0, 2.0, 3.0])
    lab = np.array([False, True, False, True])
    w = np.array([1.0, 1.0, 1.0, 1.0])
    auc = st.weighted_auc(s, lab, w)
    check(abs(auc - 0.875) < 1e-15, 'auc %s' % auc)          # pairs: (2,1)=1, (2,2)=.5, (3,1)=1, (3,2)=1 -> 3.5/4
    check(st.weighted_auc(s, np.zeros(4, dtype=bool), w) is None, 'one class zero weight not NA')
    return 'ties count half (0.875); zero-weight class -> NA'


@case('U7_spearman_average_ranks')
def _():
    check(st.spearman([1, 2, 2, 3], [1, 2, 2, 3]) == 1.0, 'identical')
    check(st.spearman([1, 1, 1], [1, 2, 3]) is None and st.spearman([1], [2]) is None, 'constant / short')
    return 'ties averaged; constant or n<2 -> NA'


@case('U8_q9_reweighting')
def _():
    dev = Dev([[2, 3], [1], [4]])
    vals = np.arange(dev.n, dtype=float)
    keep = np.ones(dev.n, dtype=bool)
    keep[[2, 3, 4, 5]] = False          # removes the second recording of day 0 and the whole day 1
    a = PC.agg3(dev, vals, keep)
    manual = (np.mean([0, 1]) + np.mean([6, 7, 8, 9])) / 2
    check(abs(a['mean'] - manual) < 1e-15 and a['n_days'] == 2, 'agg3 %s manual %s' % (a['mean'], manual))
    return 'empty recording leaves, day without windows NA; weights recomputed (%.2f)' % manual


@case('U9_ratio_cluster_band')
def _():
    from scipy.stats import t
    rows = [('v%d' % (i % 3), 'd%d' % (i % 4), 'day%d' % i, 1.0 + 0.1 * i, 0.5 + 0.07 * i * (i % 2)) for i in range(12)]
    r = st.ratio_cluster_band(rows, lambda df: float(t.ppf(.99375, df)))
    B = np.array([x[3] for x in rows])
    D = np.array([x[4] for x in rows])
    theta = D.sum() / B.sum()
    z = (D - theta * B) / B.mean()

    def comp(idx):
        g = {}
        for k, v in zip([x[idx] for x in rows], z):
            g[k] = g.get(k, 0.0) + v
        return len(g) / (len(g) - 1) * sum((s / len(rows)) ** 2 for s in g.values())
    v = comp(0) + comp(1) - comp(2)
    v = v if v > 0 else max(comp(0), comp(1), comp(2))
    half = float(t.ppf(.99375, 2)) * math.sqrt(v)
    check(abs(r['low'] - (theta - half)) < 1e-12 and abs(r['high'] - (theta + half)) < 1e-12, (r, theta, half))
    return 'linearised ratio band equals the direct formula (theta %.4f)' % theta


@case('U10_supp_batch_keeps_registered_bundles')
def _():
    mk = lambda c, i, v: DB.Day(c, 'vd%02d' % i, 'veh%d' % (i % 3), 'dt%d' % (i % 4), v)  # noqa: E731
    series = [[mk('boston', i, 0.1 * i) for i in range(8)], [mk('boston', i, 0.2) for i in range(6)]]
    before = {sig: b.bundle.sha256 for sig, b in DB.allocate(series, SI).items()}
    DB.allocate([[mk('pittsburgh', i, 1.0) for i in range(9)]], SI)      # a separate supplementary batch
    after = {sig: b.bundle.sha256 for sig, b in DB.allocate(series, SI).items()}
    check(before == after, 'registered bundles changed')
    return '%d registered signatures, bundles unchanged after a separate batch' % len(before)


@case('U11_metrics_small_example')
def _():
    y = np.zeros((30, 2))
    traj = np.zeros((1, 6, 60, 5), dtype=np.float32)
    for k in range(6):
        traj[0, k, :30, 0] = 0.001 * (k + 1)          # mode k is (k+1) mm off
    probs = np.array([[0.1, 0.5, 0.1, 0.1, 0.1, 0.1]], dtype=np.float32)
    m = jl.metrics({'traj': traj, 'probs': probs}, y)
    pw = float((np.arange(1, 7) * probs[0].astype(np.float64)).sum() / probs[0].astype(np.float64).sum())
    check(abs(m[0, 0] - 2.0) < 1e-5 and abs(m[2, 0] - 1.0) < 1e-5 and abs(m[1, 0] - pw) < 1e-5, m[:, 0])
    return 'top1 2 mm, min6 1 mm, pw %.3f mm' % pw


@case('U12_swap_reference_off_by_one')
def _():
    class P:
        widx = np.array([0])
        row_off = np.array([0])
    o = np.array([1, 1, 1, 2, 2, 2])          # v02: ledger o_slot is the slot number (1..14), as in load_heldout.py
    i = np.array([0, 1, 2, 0, 1, 2])
    swaps = np.arange(6)
    ref = {'feature_row': np.array([4]), 'slot': np.array([2]), 'candidate_index': np.array([1])}
    j = jl.swap_of(P, 0, ref, swaps, o, i)
    check(j == 4, 'mapped %s' % j)
    for bad in (dict(ref, feature_row=np.array([5])), dict(ref, slot=np.array([1]))):
        try:
            jl.swap_of(P, 0, bad, swaps, o, i)
            raise AssertionError('shifted reference accepted: %s' % bad)
        except jl.Refused:
            pass
    return 'row 4 -> (slot 2, candidate 1); row off by one and slot off by one refused'


print('SUMMARY %d/%d PASS' % (sum(RESULTS), len(RESULTS)))
sys.exit(0 if all(RESULTS) else 1)
