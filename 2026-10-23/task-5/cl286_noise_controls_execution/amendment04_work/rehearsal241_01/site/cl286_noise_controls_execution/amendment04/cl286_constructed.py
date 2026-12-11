"""CL286 seventh gate, constructed part (spec v0.3 section 4, three bullets): scoring and summary code on synthetic
trajectories, CSV rows and day tables.  All numbers below are synthetic; no file of any experiment is read.

Bound code used: cl131.scoring (score_window, DictTruth, load_ego_scorer), cl168_cross.py (ed64ad2a...),
cl152_desc.py (072fa085...: agg, band, load_stat_inference, load_city_map), stat_inference.py (f102a34b...),
and this task's cl286_analysis.py.
"""
import csv
import importlib.util
import math
import os
import sys
import tempfile

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

import cl286_analysis as AN   # noqa: E402

SHA = {'cl168': 'ed64ad2adefa0032fb6e03cabbf4853692dc7e24aacef63a69b2798378d00902',
       'cl152': '072fa085b7e8fe954778b7593d1cc9791fbf472b5cb209f978f1d754d5905e59',
       'si': 'f102a34b8bc02e156a229cf4bc926c5401947efbba14ce254ff9701d061a89df',
       'city': '8998cbaa6b69655307d024c820ae6d3e4d5964a86f582b41f96b290863bac2df'}


class Checks:
    def __init__(self):
        self.items = []

    def eq(self, name, got, want):
        ok = (got is None and want is None) or (got is not None and want is not None and got == want)
        self.items.append({'check': name, 'want': repr(want), 'got': repr(got), 'ok': bool(ok)})
        return ok

    def true(self, name, cond, detail=''):
        self.items.append({'check': name, 'want': 'True', 'got': repr(bool(cond)) + (' ' + detail if detail else ''),
                           'ok': bool(cond)})
        return cond


def load_module(path, name, want):
    from cl131.common import sha256_file
    if sha256_file(path) != want:
        raise RuntimeError('%s SHA differs' % path)
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    sys.modules[name] = mod
    spec.loader.exec_module(mod)
    return mod


# ------------------------------------------------------------------------------------------------ 1: scoring path
def const_traj(errors_m, frames=60, fields=5):
    t = np.zeros((6, frames, fields), dtype=np.float32)
    for m, e in enumerate(errors_m):
        t[m, :, 0] = e
    return t


def check_scoring(C, SC, ES):
    gt = np.zeros((30, 2), dtype=np.float32)            # origin, 30 valid scoring frames
    mask = np.ones(30, dtype=bool)
    truth = SC.DictTruth('synthetic', {'w': (gt, mask)})
    C.eq('DictTruth synthetic gate unlocked flag', truth.gate['unlocked'], False)
    # formal-like window: S0, D(1), D(2), R(1,0), R(2,0); Top-1 of S0 is mode 1 (tied max with mode 2, lowest wins)
    s0_err = [9.0, 4.0, 2.5, 6.0, 7.0, 8.0]
    probs_tie = np.array([0.1, 0.3, 0.3, 0.1, 0.1, 0.1], dtype=np.float32)
    kinds = [(0, -1, -1), (1, 1, -1), (1, 2, -1), (2, 1, 0), (2, 2, 0)]
    errs = [s0_err, [9, 5.0, 2.5, 6, 7, 8], [9, 3.5, 2.5, 6, 7, 8], [9, 1.0, 2.5, 6, 7, 8], [9, 4.5, 2.5, 6, 7, 8]]
    arr = {'traj': np.stack([const_traj(e) for e in errs]), 'probs': np.stack([probs_tie] * 5),
           'a_type': np.array([k[0] for k in kinds], np.int8), 'o_slot': np.array([k[1] for k in kinds], np.int16),
           'i_index': np.array([k[2] for k in kinds], np.int32)}
    arr['top1'] = np.argmax(arr['probs'], axis=-1).astype(np.int16)
    side = {'window_id': 'w', 'slot_ids': ['ego', 'x1', 'x2'] + [None] * 12, 'cand_ids': ['c0']}
    rows, wrow = SC.score_window(ES, arr, side, *truth.get('w'))
    C.eq('tie of max probability -> lowest mode (S0 Top-1 index)', wrow['m0'], 1)
    C.eq('J(S0) = 4 m Top-1 error in mm', wrow['J_S0_mm'], 4000.0)
    C.eq('D of R(1,0): 4000 - 1000', rows[3]['D_mm'], 3000.0)
    C.eq('D of D(1): 4000 - 5000', rows[1]['D_mm'], -1000.0)
    C.eq('H_w = max(0, max swap D)', wrow['H_w_mm'], 3000.0)
    arr2 = dict(arr, traj=arr['traj'].copy())
    arr2['traj'][:, :, 30:, :] = 123.0                   # frames after the 30 scoring frames
    rows2, wrow2 = SC.score_window(ES, arr2, side, *truth.get('w'))
    C.eq('frames >= 30 changed: window score unchanged', [r['J_top1_mm'] for r in rows2], [r['J_top1_mm'] for r in rows])
    bad = mask.copy()
    bad[17] = False
    r3, w3 = SC.score_window(ES, arr, side, gt, bad)
    C.eq('one of the 30 mask frames false -> not scorable', (r3, w3['scorable']), (None, False))
    # N1 draws scored against the formal S0: Top-1 errors alternate 1 m / 5 m -> gains +3000 / -1000 mm
    k, Lw = 2, 2
    draw_err = [1.0, 5.0, 1.0, 5.0]
    noise = {'traj': np.stack([const_traj([9, e, 2.5, 6, 7, 8], 30, 2) for e in draw_err]),
             'probs': np.stack([probs_tie] * 4)}
    noise['top1'] = np.argmax(noise['probs'], axis=-1).astype(np.int16)
    J0, g = AN.score_draws(ES, arr, noise, gt, mask)
    C.eq('score_draws J0 equals score_window J(S0)', J0, wrow['J_S0_mm'])
    C.eq('draw gains alternate', g.tolist(), [3000.0, -1000.0, 3000.0, -1000.0])
    r = AN.reduce_draws(g, 'N1', k, Lw)
    C.eq('P = 3000', r['P'], 3000.0)
    C.eq('signed mean = 1000', r['mean'], 1000.0)
    C.eq('worst loss = 1000', r['worst'], 1000.0)
    C.eq('score_draws on a window with an invalid scoring frame -> None', AN.score_draws(ES, arr, noise, gt, bad), None)
    z = AN.reduce_draws(None, 'N1', 14, 0)
    C.eq('L = 0: P, mean, worst are 0 (zero extension)', (z['P'], z['mean'], z['worst']), (0.0, 0.0, 0.0))
    allneg = AN.reduce_draws(np.array([-5.0, -1.0, -3.0, -2.0]), 'N1b', 2, 2)
    C.eq('all gains negative: P = 0, worst = 5, mean = -2.75', (allneg['P'], allneg['worst'], allneg['mean']), (0.0, 5.0, -2.75))


# ------------------------------------------------------------------------------------------------ 2: aligned maxima
def check_aligned(C):
    k, Lw = 14, 40
    g = np.full(k * Lw, -1.0)
    g[(5 - 1) * Lw + 35] = 9.0                           # N1: slot 5, draw 35 (outside r < 32)
    g[(2 - 1) * Lw + 10] = 4.0                           # N1: slot 2, draw 10 (inside)
    r = AN.reduce_draws(g, 'N1', k, Lw)
    C.eq('N1 L=40: P over all draws', r['P'], 9.0)
    C.eq('N1 L=40: P32 over r = 0..31 of every slot', r['P32'], 4.0)
    m = AN.aligned_mask('N1', k, Lw)
    C.eq('N1 L=40: aligned draws = 14 * 32 and not the first 448 rows',
         (int(m.sum()), bool(m[:448].all())), (448, False))
    g2 = np.full(k * Lw, -1.0)
    g2[500] = 9.0                                        # N1b: q = 500 (outside q < 448)
    g2[100] = 4.0
    r2 = AN.reduce_draws(g2, 'N1b', k, Lw)
    C.eq('N1b L=40: P / P32 over q < 448', (r2['P'], r2['P32']), (9.0, 4.0))
    g3 = g2.copy()
    g3[447] = 11.0
    C.eq('N1b peak at q = 447 is inside', AN.reduce_draws(g3, 'N1b', k, Lw)['P32'], 11.0)
    C.eq('L = 31: no aligned value', AN.reduce_draws(np.zeros(14 * 31), 'N1', 14, 31)['P32'], None)
    C.eq('aligned P32 with all gains negative = 0', AN.reduce_draws(np.full(14 * 32, -2.0), 'N1', 14, 32)['P32'], 0.0)


# ------------------------------------------------------------------------------------------------ 3: cl168 transfer rules
def write_actions(path, windows):
    head = ['window_id', 'a_type', 'o_slot', 'o_id', 'i_id', 'J_top1_mm', 'D_mm']
    with open(path, 'w', newline='', encoding='utf-8') as f:
        w = csv.writer(f, lineterminator='\n')
        w.writerow(head)
        for wid, rows in windows:
            for r in rows:
                w.writerow([wid] + [repr(x) if isinstance(x, float) else x for x in r])


def window_rows(J0, k, cand, swapJ, delJ, order=None):
    """Rows (a_type, o_slot, o_id, i_id, J, D) in ledger order; swapJ[(o, cand)] -> J, default given by swapJ[None]."""
    rows = [(0, -1, '', '', J0, J0 - J0)]
    for o in range(1, k + 1):
        J = delJ.get(o, delJ[None])
        rows.append((1, o, 'x%d' % o, '', J, J0 - J))
    sw = []
    for o in range(1, k + 1):
        cs = order if order else cand
        for c in cs:
            J = swapJ.get((o, c), swapJ[None])
            sw.append((2, o, 'x%d' % o, c, J, J0 - J))
    return rows + sw


def wrow_of(wid, day, rec, rows, Lw, k):
    J0 = rows[0][4]
    sw = [r for r in rows if r[0] == 2]
    de = [r for r in rows if r[0] == 1]
    Ds = [r[5] for r in sw]
    H = max(0.0, max(Ds)) if Ds else 0.0
    best = -1
    if Ds:
        j = int(np.argmax(Ds))
        best = rows.index(sw[j])
    return {'window_id': wid, 'vehicle_day': day, 'recording_id': rec, 'L_w': str(Lw), 'n_occ': str(k),
            'H_w_mm': repr(H), 'J_S0_mm': repr(J0), 'max_G_del_mm': repr(max([r[5] for r in de]) if de else 0.0),
            'best_swap': str(best)}


def check_cl168(C, X, D152, ES, SI, city_path):
    k = 14
    cand = ['Z1', 'a1']                                  # UTF-8 byte order: 'Z' (0x5A) < 'a' (0x61)
    # W1: source ties across slots (3,'a1') and (6,'Z1') -> slot 3 first; target gives -2000 there, +2000 at the other
    s1 = window_rows(10000.0, k, cand, {None: 10100.0, (3, 'a1'): 9500.0, (6, 'Z1'): 9500.0}, {None: 10200.0})
    t1 = window_rows(5000.0, k, cand, {None: 5500.0, (3, 'a1'): 7000.0, (6, 'Z1'): 3000.0}, {None: 5600.0})
    # W2: tie inside slot 4 between 'a1' and 'Z1', file order 'a1' first -> byte order picks 'Z1'; target agrees
    s2 = window_rows(8000.0, k, cand, {None: 8100.0, (4, 'a1'): 7000.0, (4, 'Z1'): 7000.0}, {None: 8200.0}, order=['a1', 'Z1'])
    t2 = window_rows(5000.0, k, cand, {None: 5500.0, (4, 'Z1'): 3000.0}, {None: 5600.0}, order=['a1', 'Z1'])
    # W3: L = 1, every swap <= 0 on both sides (constant D on the source -> rho_D NA)
    s3 = window_rows(6000.0, k, ['c'], {None: 6100.0}, {None: 6050.0})
    t3 = window_rows(6000.0, k, ['c'], {None: 6300.0, (2, 'c'): 6200.0}, {None: 6050.0})
    # W4: L = 0, five occupied slots, different native errors
    s4 = window_rows(4000.0, 5, [], {None: 0.0}, {None: 4100.0})
    t4 = window_rows(4500.0, 5, [], {None: 0.0}, {None: 4400.0})
    d = tempfile.mkdtemp(prefix='cl286_c168_', dir=os.environ.get('CL286_TMP'))
    wins = [('W1', 'day1', 'r1', s1, t1, 2, k), ('W2', 'day1', 'r2', s2, t2, 2, k), ('W3', 'day2', 'r3', s3, t3, 1, k),
            ('W4', 'day2', 'r3', s4, t4, 0, 5)]
    write_actions(os.path.join(d, 'a_s.csv'), [(w[0], w[3]) for w in wins])
    write_actions(os.path.join(d, 'a_t.csv'), [(w[0], w[4]) for w in wins])
    ws = {w[0]: wrow_of(w[0], w[1], w[2], w[3], w[5], w[6]) for w in wins}
    wt = {w[0]: wrow_of(w[0], w[1], w[2], w[4], w[5], w[6]) for w in wins}
    rows, chk = X.process(os.path.join(d, 'a_s.csv'), os.path.join(d, 'a_t.csv'), ws, wt)
    by = {r['window_id']: r for r in rows}
    C.eq('W1 source oracle: slot order wins over id order', by['W1']['a_s'], '3|a1')
    C.eq('W1 transfer gain keeps its sign (-2000, not the target max)', by['W1']['g_st'], -2000.0)
    C.eq('W1 reverse direction: target oracle (6, Z1) has source gain +500', (by['W1']['a_t'], by['W1']['g_ts']), ('6|Z1', 500.0))
    C.eq('W2 tie inside a slot: UTF-8 byte order picks Z1', by['W2']['a_s'], '4|Z1')
    C.eq('W2 transfer gain +2000 and same action', (by['W2']['g_st'], by['W2']['same_a']), (2000.0, 1))
    C.eq('W2 file order is not tie order (counted)', chk['seed_' + X.SEED_S]['windows_swap_file_order_not_tie_order'], 1)
    C.eq('W3 abstain -> 0, both abstain flagged, not same', (by['W3']['g_st'], by['W3']['both_abstain'], by['W3']['same_a']),
         (0.0, 1, 0))
    C.eq('W3 constant source D -> rho_D NA', by['W3']['rho_D'], None)
    C.eq('W4 L = 0: measured native error change kept', (by['W4']['absdJ0'], by['W4']['g_st'], by['W4']['rho_D']),
         (500.0, 0.0, None))
    C.eq('spearman constant / n < 2 -> NA', (X.spearman([1, 1, 1], [1, 2, 3]), X.spearman([1.0], [2.0])), (None, None))
    C.eq('spearman average ranks', X.spearman([1, 2, 2, 3], [1, 2, 3, 4]), 4.5 / math.sqrt(4.5 * 5.0))
    city = {'day1': 'boston', 'day2': 'singapore'}
    B = X.build(rows, D152, ES, SI, city)
    C.eq('same_a numerator over replaceable windows (both-abstain only in the denominator)',
         (B.values['T4|same'], [r for r in B.out if r['item'].startswith('1: replaceable windows whose')][0]['n_windows']),
         (1, 3))
    t2row = [r for r in B.out if r['table'] == 2 and r['stat'] == 'day-equal mean'][0]
    C.eq('within-window Spearman mean: NA windows excluded and counted', (t2row['n_windows'], t2row['n_na_windows']), (2, 1))
    a = D152.agg(ES, rows, 'g_st')
    C.eq('transfer mean: day1 (-2000, +2000) -> 0, day2 (0, 0) -> 0', a['total'], 0.0)
    return rows


# ------------------------------------------------------------------------------------------------ 4: summary, ratios
def hand_quantile(vals, q):
    """The bound percentile function (numpy.quantile, linear) applied to hand-computed replicate values."""
    return float(np.quantile(np.asarray(vals, dtype=np.float64), q, method='linear'))


def check_summary(C, D152, ES, SI):
    rows = [{'window_id': 'a', 'vehicle_day': 'dayA', 'recording_id': 'r1', 'x': 0.0},
            {'window_id': 'b', 'vehicle_day': 'dayA', 'recording_id': 'r1', 'x': 4.0},
            {'window_id': 'c', 'vehicle_day': 'dayA', 'recording_id': 'r2', 'x': 10.0},
            {'window_id': 'd', 'vehicle_day': 'dayB', 'recording_id': 'r3', 'x': 8.0}]
    a = AN.M(D152, ES, rows, 'x')
    C.eq('three-level mean: day A = mean(2, 10) = 6, day B = 8', a['days'], {'dayA': 6.0, 'dayB': 8.0})
    C.eq('three-level mean total = 7', a['total'], 7.0)
    # given index bundle: city c1 {A, B}, city c2 {C}; three replicates with multiplicities
    city = {'A': 'c1', 'B': 'c1', 'C': 'c2'}
    idx = {'c1': np.array([[0, 0], [1, 1], [0, 1]], dtype=np.int32), 'c2': np.array([[0], [0], [0]], dtype=np.int32)}
    bundle = SI.IndexBundle(('c1', 'c2'), idx, 'synthetic', 0, 3)
    db = AN.DayBundle(SI, city, ['A', 'B', 'C'], bundle=bundle)
    num = {'total': (1.0 + 3.0 + 2.0) / 3, 'days': {'A': 1.0, 'B': 3.0, 'C': 2.0}}
    den = {'total': (2.0 + 2.0 + 4.0) / 3, 'days': {'A': 2.0, 'B': 2.0, 'C': 4.0}}
    pr = AN.paired_ratios(num, den, db)
    w1, w2 = 2 / 3, 1 / 3
    hand_num = [0.0 + w1 * ((1.0 + 1.0) / 2) + w2 * 2.0, 0.0 + w1 * ((3.0 + 3.0) / 2) + w2 * 2.0,
                0.0 + w1 * ((1.0 + 3.0) / 2) + w2 * 2.0]
    hand_den = [0.0 + w1 * 2.0 + w2 * 4.0] * 3
    hand_r = [n / d for n, d in zip(hand_num, hand_den)]
    C.eq('replicate numerators (multiplicities kept)', db.replicate_means(num['days']).tolist(), hand_num)
    C.eq('replicate denominators', db.replicate_means(den['days']).tolist(), hand_den)
    C.eq('point ratio = 3/4', pr['point'], num['total'] / den['total'])
    C.eq('point ratio is 0.75', pr['point'], 0.75)
    C.eq('replicate ratios', pr['star'].tolist(), hand_r)
    C.eq('percentile band (numpy linear, 0.00625 / 0.99375)', pr['band'],
         (hand_quantile(hand_r, 0.00625), hand_quantile(hand_r, 0.99375)))
    # T, R, S on the same replicates: inbound 1/2 and 1/4, retest 3/4 -> T = 3/8, S = 3/5
    def fixed(point, reps):
        return {'point': point, 'star': np.array(reps, dtype=np.float64)}
    in1, in2, rt = fixed(0.5, [0.5, 0.4, 0.6]), fixed(0.25, [0.2, 0.3, 0.25]), fixed(0.75, [0.7, 0.8, 0.75])
    t = AN.trs(in1, in2, rt)
    C.eq('T = (1/2 + 1/4) / 2 = 3/8', t['T'], 0.375)
    C.eq('S = (3/4 - 3/8) / (1 - 3/8) = 3/5', t['S'], 0.6)
    C.eq('R - T and 1 - R', (t['R_minus_T'], t['one_minus_R']), (0.375, 0.25))
    Ts = [(0.5 + 0.2) / 2, (0.4 + 0.3) / 2, (0.6 + 0.25) / 2]
    Ss = [(r - x) / (1 - x) for r, x in zip([0.7, 0.8, 0.75], Ts)]
    C.eq('T band from the same replicates', t['T_band'], (hand_quantile(Ts, 0.00625), hand_quantile(Ts, 0.99375)))
    C.eq('S band from the same replicates', t['S_band'], (hand_quantile(Ss, 0.00625), hand_quantile(Ss, 0.99375)))
    # NA rules
    den0 = {'total': 0.0, 'days': {'A': 0.0, 'B': 0.0, 'C': 0.0}}
    na = AN.paired_ratios(num, den0, db)
    C.eq('target H-bar = 0: ratio point and band NA', (na['point'], na['band']), (None, None))
    t_na = AN.trs(na, in2, rt)
    C.eq('inbound ratio NA -> T, S NA; R kept', (t_na['T'], t_na['S'], t_na['R'], t_na['T_band'], t_na['S_band']),
         (None, None, 0.75, None, None))
    den1 = {'total': (0.0 + 2.0 + 0.0) / 3, 'days': {'A': 0.0, 'B': 2.0, 'C': 0.0}}
    one = AN.paired_ratios(num, den1, db)
    C.eq('one replicate with a zero denominator: point kept, band NA',
         (one['point'] is not None, one['band'], one['zero_den_replicates']), (True, None, 1))
    t1 = AN.trs(fixed(1.0, [1.0, 0.9, 0.8]), fixed(1.0, [1.0, 0.9, 0.8]), rt)
    C.eq('T = 1: S NA, T / R / R - T reported', (t1['T'], t1['S'], t1['R'], t1['R_minus_T']), (1.0, None, 0.75, -0.25))
    C.eq('T* = 1 in one replicate: S band NA, T band kept', (t1['S_band'], t1['T_band'] is not None), (None, True))
    rt_na = AN.trs(in1, in2, AN.paired_ratios(num, den0, db))
    C.eq('retest ratio NA -> R, S NA; T kept', (rt_na['R'], rt_na['S'], rt_na['T'], rt_na['R_band']), (None, None, 0.375, None))
    # mean band: wrapper equals the direct formal call, status and endpoints; default bundle parameters
    cities = ['boston', 'las_vegas', 'pittsburgh', 'singapore', '未认证']
    cmap = {'d%02d' % i: cities[i % 5] for i in range(40)}
    rows40 = [{'window_id': 'w%d' % i, 'vehicle_day': 'd%02d' % i, 'recording_id': 'r%d' % i,
               'x': float((i * 37) % 11) - 3.0} for i in range(40)]
    a40 = AN.M(D152, ES, rows40, 'x')
    C.eq('mean band = direct cl152_desc.band (status, endpoints)', AN.mean_band(D152, SI, a40, cmap), D152.band(SI, a40, cmap))
    db40 = AN.DayBundle(SI, cmap, list(cmap))
    C.eq('default index bundle: seed 20261021, 10,000 replicates', (db40.bundle.seed, db40.replicates), (20261021, 10000))
    C.eq('default bundle equals stat_inference.make_index_bundle on the same city sizes',
         db40.bundle.sha256, SI.make_index_bundle({c: 8 for c in cities}).sha256)


def check_readings(C):
    seeds = AN.SEEDS
    band = lambda l, u: dict.fromkeys(seeds, (l, u))
    rp = {s: {0.01: 0.9, 0.1: 0.9} for s in seeds}
    def test(label, got, rule, expected):
        C.eq(label + ' rule', got[0], rule)
        C.eq(label + ' rendered', AN.sentences(got), expected)

    hi, half, low = band(0.80, 1.00), band(0.50, 0.90), band(0, 0.20)
    mixed = band(0.30, 0.90)
    high1 = AN.HIGH.replace('[single-object / all-object]', 'single-object')
    highb = AN.HIGH.replace('[single-object / all-object]', 'all-object')
    def search(a, b):
        return AN.read_n1({'N1': a, 'N1b': b})
    def retest(a, b, v=True, points=None):
        return AN.read_n2(v, rp if points is None else points, a, b)
    test('N1 valid replacement for reversed fixture', search(band(.60,.90), band(0,.15)), 'N1-1', [high1])
    C.eq('N1 valid fixture names only N1', search(band(.60,.90), band(0,.15)), ('N1-1', ['N1']))
    test('N1 equality high fails', search(half, mixed), 'N1-3', [])
    test('N1b only high', search(mixed,band(.5000001,.90)), 'N1-1', [highb,AN.QUALIFICATION])
    test('N1 both high', search(hi,hi), 'N1-1', [high1,highb])
    test('N1 inclusive low', search(low,low), 'N1-2', [AN.LOW])
    for name, bands in [('seed', {s: low[s] for s in seeds[:2]}), ('band',dict(low, **{seeds[1]: None})), ('all',{})]:
        test('N1 missing ' + name, search(hi,bands), 'N1-3', [])
    test('N1 missing method', AN.read_n1({'N1': hi}), 'N1-3', [])
    for label,a,b,rule,strings in [
        ('inclusive 0.80', hi,hi,'N2-2',[AN.RETAIN_80]), ('inclusive 0.50',half,half,'N2-3',[AN.RETAIN_HALF]),
        ('inclusive lower 0 and upper 0.20',low,low,'N2-4',[AN.NEAR_ZERO]),
        ('upper 0',band(-.5,0),band(-.5,0),'N2-4',[AN.NEAR_ZERO]),
        ('only S high',hi,mixed,'N2-5',[]), ('only prime high',mixed,hi,'N2-5',[]),
        ('all below zero excluded by missing prerequisite',{}, {},'N2-5',[]),
        ('missing seed',hi,{s: hi[s] for s in seeds[:2]},'N2-5',[])]:
        test('N2 ' + label,retest(a,b),rule,strings)
    neg = (-.5,-.01)
    only = dict(hi, **{seeds[1]:neg})
    for label,a,b,template in [('S only',only,hi,AN.NEG_S),('prime only',hi,only,AN.NEG_PRIME),
                                ('prime with NA',{},only,AN.NEG_PRIME)]:
        test(label,retest(a,b),'N2-1',[template.format(B=seeds[1])])
    a = {seeds[2]:neg,seeds[1]:neg,seeds[0]:hi[seeds[0]]}
    b = {seeds[1]:neg,seeds[2]:hi[seeds[2]],seeds[0]:neg}
    expected = [(seeds[0],'S′'), (seeds[1],'S'), (seeds[1],'S′'), (seeds[2],'S')]
    multi = retest(a,b)
    C.eq('multiple shuffled witness keys',multi,('N2-1',expected))
    test('multiple shuffled witness text',multi,'N2-1',
         [(AN.NEG_S if c == 'S' else AN.NEG_PRIME).format(B=s) for s,c in expected])
    for p in ({}, dict(rp, **{seeds[1]:{.01:.8,.1:.9}}), dict(rp, **{seeds[1]:{.01:None,.1:.9}})):
        test('prerequisite missing/reversed before witness',retest(a,b,points=p),'N2-0',[])
    test('V failed before witness',retest(a,b,v=False),'N2-0',[])
    for value in (float('nan'),float('inf'),-float('inf')):
        for pos in range(2):
            endpoints = [.80,1.]
            endpoints[pos] = value
            bad = dict(hi, **{seeds[0]:tuple(endpoints)})
            test(f'N1 nonfinite {value} endpoint {pos}',search(bad,hi),'N1-3',[])
            for x,y,xx,yy,t in [(bad,hi,bad,only,AN.NEG_PRIME),(hi,bad,only,bad,AN.NEG_S)]:
                test(f'nonfinite endpoint {pos}/{value}',retest(x,y),'N2-5',[])
                test('nonfinite plus defined witness',retest(xx,yy),'N2-1',[t.format(B=seeds[1])])
            points = dict(rp, **{seeds[0]:dict(rp[seeds[0]])})
            points[seeds[0]][AN.EPS[pos]] = value
            test('nonfinite prerequisite',retest(a,b,points=points),'N2-0',[])
            C.eq('nonfinite prerequisite identifies seed',retest(a,b,points=points)[1]['monotone_failed_or_NA'],[seeds[0]])


def run_all(scorer_dir, cl152_path, si_path, city_path, cl168_path, *, fixture_city_sha=None):
    from cl131 import scoring as SC
    C = Checks()
    ES = SC.load_ego_scorer(scorer_dir)
    D152 = load_module(cl152_path, 'cl152_desc_072fa085_cl286', SHA['cl152'])
    SI = D152.load_stat_inference(si_path, SHA['si'])
    D152.load_city_map(city_path, fixture_city_sha or SHA['city'])
    X = load_module(cl168_path, 'cl168_cross_ed64ad2a_cl286', SHA['cl168'])
    errors = []
    for name, fn, args in (('scoring', check_scoring, (C, SC, ES)), ('aligned', check_aligned, (C,)),
                           ('cl168', check_cl168, (C, X, D152, ES, SI, city_path)),
                           ('summary', check_summary, (C, D152, ES, SI)), ('readings', check_readings, (C,))):
        try:
            fn(*args)
        except Exception as e:                           # a crash is a failed check, recorded
            errors.append({'part': name, 'error': '%s: %s' % (type(e).__name__, e)})
    return {'checks': C.items, 'n_checks': len(C.items), 'n_failed': sum(1 for c in C.items if not c['ok']),
            'errors': errors, 'passed': not errors and all(c['ok'] for c in C.items)}
