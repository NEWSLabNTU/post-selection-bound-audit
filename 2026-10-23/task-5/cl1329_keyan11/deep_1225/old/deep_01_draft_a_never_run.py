"""Deepen batch 1 (main board note 8b58f774, section 3, 甲-戊) on the stored first-read records and the evaluation
ledgers of NDPNet, DenseTNT, AutoBot and Wayformer (WOMD) (research 11, 2026-12-25; 241 only).
Post-hoc description, not a registered result.  Reads no truth, label or annotation file: the per-action errors are the
ones the first reads stored (NDPNet/DenseTNT actions.jsonl action_ade; AutoBot store_<seed>.npz top1_ade; Wayformer
REDUCED.bin per-window J), the trajectories are the label-free ledgers.

Modes
  selftest                   synthetic checks of every reducer, the must-fail cases of the note among them
  rec <out>                  record part: 甲 4 (H, W4, W2, W1 on all windows, own replaceable windows and the four-model
                             common replaceable windows; A95 band on the common support with the registered scene matrix,
                             the same draw rows for all four models), 丁 (S minus each of ten direct corrections,
                             simultaneous max-|t| 95% band and the smallest of the ten with its A95 band), 戊 (NDPNet).
  led <model> <out> <k> <K>  ledger part for the windows z (canonical order) with z % K == k: 乙 and 丙, one TSV row
                             per window (stays on this host, mode 0600)
  merge <model> <out> <K>    reads the K chunk files, prints the 乙 / 丙 summaries and their checks
DenseTNT: every number goes to <out>/densetnt/<part>.txt (mode 0600); stdout gets that file's size and SHA-256 and the
pass/fail of its checks only.

Definitions (all distances and gains in mm; Top-1 = the stored first maximum of the six scores)
  menu        S0 ('不动'), every D and every R action (O controls are not actions of the note), ledger order
  distance    1000 * mean over the 30 stored frames of the Euclidean norm between two Top-1 trajectories; equal to the
              distance between the two displacement trajectories relative to S0
  gain        g(a) = e(S0) - e(a), e = the stored Top-1 ADE (mm) of the action; g(S0) = 0
  乙 greedy   reps start at S0; each step adds the action farthest from the current reps (first index on ties);
              radius_k = max over the menu of the distance to the nearest of the first k reps (radius_1 = the
              response table's per-window maximum displacement); k >= menu size gives 0
              zero step: the farthest distance is 0 while the menu still has actions outside the reps (duplicates)
              UB_full = max(0, max g over the menu); UB_rep(k) = max(0, max g over the first k reps);
              check 0 <= UB_full - UB_rep(k) <= radius_k + 1e-6 for every window and k, else STOP
              UB_R = max(0, max g over R) must equal the record's upper bound H (tolerance 1e-6 mm), else STOP
  丙          windows where all three seeds pass the gate and the three ledgers list the same action keys
              winner of seed s = first R action with the largest positive g_s; none -> abstain (moves 0)
              identity transport: the same key in the target seed (the registered copy); displacement transport:
              the target R action whose displacement from the target S0 is nearest to the source winner's displacement
              from the source S0; path transport: the target R action whose Top-1 is nearest to the source winner's
              Top-1; none of the three uses the target seed's errors to choose.  Reported: mean target gain of the
              chosen action and its ratio to the mean target upper bound H_t = max(0, max g_t over R)
              common optimum: max(0, max over R of the three-seed mean gain); separate: mean of the three H_s;
              check common <= separate + 1e-9 per window, else STOP
  丁          per window the mean over passing seeds of S minus each of N1-N5(F0), N6(F0), N6-1se, C(F0), CG(F0), M1;
              all windows equal weight; draws = the registered matrix (PCG64(20261115), 20,000 rows over the canonical
              window order); band_j = T_j +- q * sd_j with q the 95% quantile of max_j |T*_j - T_j| / sd_j
usage: python -I -B deep_01.py selftest | rec <out> | led <model> <out> <k> <K> | merge <model> <out> <K>"""
import csv
import hashlib
import io
import json
import math
import os
import struct
import sys
import time

import numpy as np

SEEDS = ('20261006', '20261007', '20261008')
TEN = ('N1|F0', 'N2|F0', 'N3|F0', 'N4|F0', 'N5|F0', 'N6|F0', 'N6-1se', 'C|F0', 'CG|F0', 'M1')
QTY = ('H', 'W4', 'W2', 'W1')
MODELS = ('NDPNet', 'DenseTNT', 'AutoBot', 'Wayformer')
KS = (1, 2, 4, 8, 16, 32, 64, 128, 256)
THR = (1.0, 5.0, 10.0)
MAXK = 256
TOL = 1e-6
SUPPRESS_AT = 4
MATRIX_SEED, PREFIX_ROWS, EXTRA_ROWS = 20261115, 2000, 18000
TOTAL_ROWS = PREFIX_ROWS + EXTRA_ROWS
CHUNK_ROWS = 500
LEVEL = {'A95': (0.025, 0.975)}
WF_ARMS = ('C|F0', 'CG|F0', 'S|F0', 'Sdonor|F0', 'M1', 'M2', 'N6-1se') + tuple('N%d|F0' % i for i in range(1, 7))
WF_PAIRED = ('N6-M1', 'M2-Ceval', 'N6-M2', 'N6-1se-N6', 'Ceval-Ctrain')

NDP_ROOT = '/home/thsxw/cl1330_ndp_t1_NDPNet-CL1330-T1-a01'
DT_ROOT = '/home/thsxw/womd_recv_v1/DenseTNT_CL1330_T1'
T1_CODE = NDP_ROOT + '/code/tree/cl436_womd_reader_implementation/k31_cl1027/cl1257_main'
T1_INPUTS = '/mnt/evo/thsxw/cl1137_reader_real_inputs'
T1_STREAMS = '/home/thsxw/womd_recv_v1'
AB_ROOT = '/home/thsxw/cl436_womd_reader/formal_dev35_evo20/run-root/seed'
AUTOBOT = {
    '20261006': dict(dir='/mnt/evo/thsxw/womd_eval/formal_v1/phase_b_r3/ledger_20261006',
                     header='54f2277a5b8521217dc2f8d066ecbfa7f2c8d6f6ec33746932b5260d4e841fe1',
                     index='a540ac6f084f4ca96a01b39f148b343a2d430fea234e9d567174e7492bb9dba9',
                     identities='018e82f10d4fa7db33a94952b3631d8101fe3c38fdbb68cfe3faa46d732091c5'),
    '20261007': dict(dir='/mnt/evo/thsxw/womd_eval/formal_v1/phase_b_r3/ledger_20261007',
                     header='d1a0bd25ac81db95f7bac65dc919f5a87805a1f3e3580cb7baffa8eafca1f307',
                     index='e312c05e1b2de6e4a1e1592887542d2357003989f69e6018c898ab6938b682eb',
                     identities='018e82f10d4fa7db33a94952b3631d8101fe3c38fdbb68cfe3faa46d732091c5'),
    '20261008': dict(dir='/mnt/evo/thsxw/womd_eval/formal_v1/phase_b_s3/ledger_20261008',
                     header='f9878fb40e41ceb8e990df0908bfb97f5c5599b08c2340ed969604a24d98165c',
                     index='377c0ffb857496769b7cd9d25ab4eb2c0deb10ac4451ff3859ffc6a93bdfa616',
                     identities='018e82f10d4fa7db33a94952b3631d8101fe3c38fdbb68cfe3faa46d732091c5')}
WF_ROOT = '/home/thsxw/WF-MAIN-CL1313-a01'
WF_F = '/home/thsxw/WF-O-CL1307-a01.entry/F.json'
WF_F_PIN = '02a50f672f30d8b7a92e2a2db90cf532145707a75098df613c78bb734248464e'
WF_LEDGERS = {'20261006': '/mnt/evo/thsxw/womd_eval/wf_p7_cl1020/sets/s06_full_actions/ledger',
              '20261007': '/mnt/evo/thsxw/womd_eval/wf_p7_cl1020/sets/s07_full_actions/ledger',
              '20261008': '/home/thsxw/wf_p7_cl1020/sets/s08_full_actions/ledger'}
TRUTH_WORDS = ('truth', 'converted', 'heldout', 'held_out', 'groundtruth', 'ground_truth', 'label', 'annotation')
CFG = dict(NDP_ROOT=NDP_ROOT, DT_ROOT=DT_ROOT, T1_CODE=T1_CODE, AB_ROOT=AB_ROOT, AUTOBOT=AUTOBOT, WF_ROOT=WF_ROOT,
           WF_F=WF_F, WF_F_PIN=WF_F_PIN, WF_LEDGERS=WF_LEDGERS)


class Stop(Exception):
    pass


def need(v, msg):
    if not v:
        raise Stop(msg)


def sha_bytes(b):
    return hashlib.sha256(b).hexdigest()


def read_checked(path, want, what):
    with open(path, 'rb') as f:
        b = f.read()
    need(sha_bytes(b) == want, 'digest ' + what)
    return b


def fmt(x):
    if x is None:
        return 'NA'
    if isinstance(x, (int, np.integer)) and not isinstance(x, bool):
        return str(int(x))
    x = float(x)
    return repr(x) if math.isfinite(x) else 'NA'


class Sink:
    """stdout for NDPNet, AutoBot, Wayformer; a 0600 file for DenseTNT."""

    def __init__(self, out, part):
        self.lines = {m: [] for m in MODELS}
        self.out, self.part = out, part

    def put(self, model, text):
        if model == 'DenseTNT':
            self.lines[model].append(text)
        else:
            print(text, flush=True)

    def close(self):
        if not self.lines['DenseTNT']:
            return
        d = os.path.join(self.out, 'densetnt')
        os.makedirs(d, mode=0o700, exist_ok=True)
        p = os.path.join(d, self.part + '.txt')
        b = ('\n'.join(self.lines['DenseTNT']) + '\n').encode('utf-8')
        fd = os.open(p, os.O_WRONLY | os.O_CREAT | os.O_EXCL, 0o600)
        with os.fdopen(fd, 'wb') as f:
            f.write(b)
        print('DT_FILE', self.part, len(b), sha_bytes(b), flush=True)


# ------------------------------------------------------------------------------------------------ registered draws
def build_matrix(n, seed=MATRIX_SEED):
    rng = np.random.Generator(np.random.PCG64(seed))
    first = rng.integers(0, n, size=(PREFIX_ROWS, n))
    rest = rng.integers(0, n, size=(EXTRA_ROWS, n))
    return np.ascontiguousarray(np.concatenate((first, rest), axis=0).astype('<i8', copy=False))


def matrix_digest(M):
    return sha_bytes(np.ascontiguousarray(M, dtype='<i8').tobytes())


def draw_means(M, X):
    """Per-draw means of each column of X over its finite entries, with multiplicity (womdr/draws.py Draws.sums)."""
    X = np.asarray(X, dtype=np.float64)
    if X.ndim == 1:
        X = X[:, None]
    R, n = M.shape
    fin = np.isfinite(X)
    V, F = np.where(fin, X, 0.0), fin.astype(np.float64)
    S, N = np.empty((R, X.shape[1])), np.empty((R, X.shape[1]))
    for r0 in range(0, R, CHUNK_ROWS):
        rows = M[r0:r0 + CHUNK_ROWS]
        off = (np.arange(len(rows), dtype=np.int64) * n)[:, None]
        C = np.bincount((rows + off).ravel(), minlength=len(rows) * n).reshape(len(rows), n).astype(np.float64)
        S[r0:r0 + len(rows)] = C @ V
        N[r0:r0 + len(rows)] = C @ F
    with np.errstate(divide='ignore', invalid='ignore'):
        return S / N


def strict_band(d, level='A95'):
    d = np.asarray(d, dtype=np.float64)
    if not np.isfinite(d).all():
        return None
    lo, hi = LEVEL[level]
    q = np.quantile(d, [lo, hi])
    return [float(q[0]), float(q[1])]


def maxstat(T, Tb, level=0.95):
    """Simultaneous band for the columns of T: q = quantile over draws of max_j |Tb_j - T_j| / sd_j."""
    sd = Tb.std(axis=0, ddof=1)
    use = sd > 0
    z = np.abs(Tb[:, use] - T[use]) / sd[use]
    q = float(np.quantile(z.max(axis=1), level))
    bands = [[float(t - q * s), float(t + q * s)] if u else [float(t), float(t)] for t, s, u in zip(T, sd, use)]
    return q, bands, sd


# ------------------------------------------------------------------------------------------------ records
class Rec:
    def __init__(self):
        self.ids, self.gate, self.repl, self.v, self.tot = None, None, None, {}, {}
        self.s_act = self.n6_act = self.proj = None
        self.boot = None


def t1_rows(lines):
    rec = Rec()
    ids, repl, cols, tot, s_act, n6_act, proj = [], [], {q: [] for q in QTY}, {k: [] for k in ('S|F0',) + TEN}, [], [], []
    for line in lines:
        if not line.strip():
            continue
        d = json.loads(line)
        l, n = len(d['outside']), len(d['slots']) - 1
        acts, v = d['actions'], d['action_ade']
        need(len(acts) == len(v) == 1 + n + n * l + n, 'physical order')
        need(acts[0][0] == 'S0' and all(a[0] == 'R' for a in acts[1 + n:1 + n + n * l]), 'action kinds')
        r = [float(x) for x in v[1 + n:1 + n + n * l]]
        cols['H'].append(max(0.0, float(v[0]) - min(r)) if l else 0.0)
        f = d['F0-29']
        for q in ('W4', 'W2', 'W1'):
            cols[q].append(float(f[q]))
        tot['S|F0'].append(float(f['S']))
        tot['N6|F0'].append(float(f['N6']))
        for k in TEN:
            if k != 'N6|F0':
                tot[k].append(float(f['other_totals'][k]))
        ids.append(d['id'])
        repl.append(l >= 1)
        need(type(f['S_abstain']) is bool, 'S flag')
        s_act.append(not f['S_abstain'])
        a6 = f.get('N6_abstain')
        n6_act.append(None if a6 is None else (not a6))
        p = f.get('N6_projection')
        proj.append(float(p) if isinstance(p, float) and math.isfinite(p) else None)
    rec.ids, rec.repl = ids, np.array(repl, dtype=bool)
    rec.v = {q: np.array(c) for q, c in cols.items()}
    rec.tot = {k: np.array(c) for k, c in tot.items()}
    rec.s_act = np.array(s_act, dtype=bool)
    rec.n6_act = None if any(x is None for x in n6_act) else np.array(n6_act, dtype=bool)
    rec.proj = proj
    return rec


def t1_seed(root, seed):
    d = os.path.join(root, 'restricted', seed)
    with open(os.path.join(d, 'actions.jsonl'), encoding='utf-8') as f:
        rec = t1_rows(f)
    with open(os.path.join(d, 'seed.json'), encoding='utf-8') as f:
        s = json.load(f)
    need(type(s['gate']['pass']) is bool, 'gate')
    rec.gate = s['gate']['pass']
    rec.boot = s.get('bootstrap', {}).get('sha')
    return rec


def ab_seed(root, seed):
    d = os.path.join(root, seed)
    with open(os.path.join(d, 'ARM_GAINS.csv'), encoding='utf-8', newline='') as f:
        rows = list(csv.DictReader(f))
    with open(os.path.join(d, 'window_quantities.csv'), encoding='utf-8', newline='') as f:
        wq = {r['window_id']: r for r in csv.DictReader(f)}
    with open(os.path.join(d, 'SEED_AGGREGATES.json'), encoding='utf-8') as f:
        agg = json.load(f)
    need(len(rows) == len(wq) == int(agg['n']), 'AB support')
    rec = Rec()
    rec.gate = agg['gate']['pass']
    need(type(rec.gate) is bool, 'gate')
    g = lambda col: np.array([float(r[col]) for r in rows])
    nm = lambda a: a.replace('|', '_')
    rec.ids = [r['scenario_id'] for r in rows]
    rec.repl = np.array([int(r['replaceable']) == 1 for r in rows], dtype=bool)
    Lw = np.array([int(wq[r['scenario_id']]['L_w']) for r in rows])
    need(np.array_equal(rec.repl, Lw >= 1), 'replaceable against L_w')
    c = g('C_eval_minus_S0_mm')
    rec.tot = {k: g('%s_total_mm' % nm(k)) for k in ('S|F0',) + TEN}
    rec.v = dict(H=np.array([float(wq[r['scenario_id']]['H_top1']) for r in rows]), W4=rec.tot['N6|F0'] - c,
                 W2=rec.tot['S|F0'] - rec.tot['N6|F0'], W1=rec.tot['S|F0'] - c)
    return rec


def reduced_load(data):
    size = struct.unpack('>Q', data[:8])[0]
    pos = [8 + size]

    def dec(x):
        if type(x) != list:
            return x
        if x[0] == 'a':
            _, dt, shape = x
            dtype = np.dtype(dt)
            k = math.prod(shape)
            end = pos[0] + dtype.itemsize * k
            need(end <= len(data), 'block')
            a = np.frombuffer(data, dtype=dtype, count=k, offset=pos[0]).reshape(shape).copy()
            pos[0] = end
            return a
        tag, items = x
        if tag == 'map':
            return {dec(k): dec(v) for k, v in items}
        need(tag in ('t', 'l'), 'tag')
        return (list if tag == 'l' else tuple)(map(dec, items))
    z = dec(json.loads(data[8:8 + size]))
    need(pos[0] == len(data), 'trailing bytes')
    return z


def wf_reduced(root, seed):
    p = os.path.join(root, 'WF-MAIN-CL1313-%s-a01' % seed[-2:], 'private', 'REDUCED.bin')
    with open(p, 'rb') as f:
        return reduced_load(f.read())


def wf_seed(root, seed):
    z = wf_reduced(root, seed)
    s, draw, prelog, zv, loss, pair, stats, mu, receipt, rows, arms, b7 = z
    rec = Rec()
    rec.gate = zv['gate']['pass']
    need(type(rec.gate) is bool and (rows is not None) == rec.gate and rec.gate, 'WF gate')
    n = len(b7)
    need(arms.shape == (n, 18), 'WF arms')
    col = {k: arms[:, i].astype(np.float64) for i, k in enumerate(WF_ARMS + WF_PAIRED)}
    rec.ids = [x[0] for x in b7]
    rec.repl = np.array([int(x[1]) >= 1 for x in b7], dtype=bool)
    rec.tot = {k: col[k] for k in ('S|F0',) + TEN}
    rec.v = dict(H=np.array([float(x[3]) for x in b7]), W4=col['N6|F0'], W2=col['S|F0'] - col['N6|F0'], W1=col['S|F0'])
    return rec


def load_records(cfg):
    out = {}
    for model in MODELS:
        recs = []
        for seed in SEEDS:
            if model == 'NDPNet':
                recs.append(t1_seed(cfg['NDP_ROOT'], seed))
            elif model == 'DenseTNT':
                recs.append(t1_seed(cfg['DT_ROOT'], seed))
            elif model == 'AutoBot':
                recs.append(ab_seed(cfg['AB_ROOT'], seed))
            else:
                recs.append(wf_seed(cfg['WF_ROOT'], seed))
        out[model] = recs
    return out


def seed_mean(recs, getter):
    use = [r for r in recs if r.gate]
    need(use, 'no passing seed')
    return np.mean(np.stack([getter(r) for r in use]), axis=0), len(use)


def quintiles(proj, w2, n6a, sa, n_all):
    """戊 for one seed: windows with a finite N6 projection in five equal-count bins of |projection| (rank order,
    canonical index breaks ties); per bin n, |projection| range, W2 mean, contribution sum(W2)/n_all, N6 and S rates."""
    idx = np.array([i for i, p in enumerate(proj) if p is not None], dtype=np.int64)
    a = np.array([abs(proj[i]) for i in idx])
    order = idx[np.lexsort((idx, a))]
    out = []
    for b in np.array_split(order, 5):
        ab = np.array([abs(proj[i]) for i in b])
        out.append(dict(n=len(b), lo=float(ab.min()), hi=float(ab.max()), w2_mean=float(w2[b].mean()),
                        contrib=float(w2[b].sum() / n_all),
                        n6_rate=None if n6a is None else float(n6a[b].mean()), s_rate=float(sa[b].mean())))
    rest = float(w2[np.setdiff1d(np.arange(len(w2)), idx)].sum() / n_all)
    return out, rest


def rec_part(cfg, out):
    t0 = time.perf_counter()
    R = load_records(cfg)
    canon = R['NDPNet'][0].ids
    n = len(canon)
    need(n == 5858 or cfg.get('fixture'), 'window count')
    for model, recs in R.items():
        for seed, r in zip(SEEDS, recs):
            need(r.ids == canon, 'window order %s %s' % (model, seed))
        need(all(np.array_equal(r.repl, recs[0].repl) for r in recs), 'replaceable set differs across seeds ' + model)
    print('RECORDS loaded seconds', round(time.perf_counter() - t0, 1), flush=True)
    sink = Sink(out, 'rec')
    common = np.logical_and.reduce([R[m][0].repl for m in MODELS])
    for m in MODELS:
        sink.put(m, 'A_SUPPORT %s all=%d own=%d common=%d gates=%s' % (
            m, n, int(R[m][0].repl.sum()), int(common.sum()), ''.join('1' if r.gate else '0' for r in R[m])))
    print('A_COMMON n=%d' % int(common.sum()), flush=True)
    for a in MODELS:
        for b in MODELS:
            if a < b:
                print('A_PAIR %s %s both=%d' % (a, b, int((R[a][0].repl & R[b][0].repl).sum())), flush=True)
    M = build_matrix(n)
    dig = matrix_digest(M)
    boots = [r.boot for r in R['NDPNet']]
    print('MATRIX rows=%d n=%d sha256=%s equal_to_ndpnet_record=%s' % (M.shape[0], n, dig,
          'yes' if all(b == dig for b in boots) else 'no'), flush=True)
    need(cfg.get('fixture') or all(b == dig for b in boots), 'registered matrix digest differs')
    cols, names = [], []
    vals = {}
    for m in MODELS:
        for q in QTY:
            x, k = seed_mean(R[m], lambda r: r.v[q])
            vals[m, q] = x
            cols.append(np.where(common, x, np.nan))
            names.append(('A', m, q))
        d10 = []
        for j in TEN:
            x, k = seed_mean(R[m], lambda r: r.tot['S|F0'] - r.tot[j])
            vals[m, 'D', j] = x
            cols.append(x)
            names.append(('D', m, j))
    t1 = time.perf_counter()
    Tb = draw_means(M, np.column_stack(cols))
    print('DRAWS columns=%d seconds=%s' % (len(cols), round(time.perf_counter() - t1, 1)), flush=True)
    pos = {nm: i for i, nm in enumerate(names)}
    for m in MODELS:
        own = R[m][0].repl
        for q in QTY:
            x = vals[m, q]
            band = strict_band(Tb[:, pos['A', m, q]])
            sink.put(m, 'A_MEAN %s %s all=%s own=%s common=%s common_A95=%s' % (
                m, q, fmt(x.mean()), fmt(x[own].mean()), fmt(x[common].mean()),
                'NA' if band is None else '%s,%s' % (fmt(band[0]), fmt(band[1]))))
        T = np.array([vals[m, 'D', j].mean() for j in TEN])
        Tbm = Tb[:, [pos['D', m, j] for j in TEN]]
        q, bands, sd = maxstat(T, Tbm)
        for j, t, b, s in zip(TEN, T, bands, sd):
            sink.put(m, 'D_COL %s S-%s point=%s sim95=%s,%s sd=%s' % (m, j.replace('|', '(') + (')' if '|' in j else ''),
                                                                      fmt(t), fmt(b[0]), fmt(b[1]), fmt(s)))
        jmin = int(np.argmin(T))
        mb = strict_band(Tbm.min(axis=1))
        sink.put(m, 'D_MIN %s arm=%s point=%s A95=%s q=%s' % (
            m, TEN[jmin].replace('|', '('), fmt(T[jmin]), 'NA' if mb is None else '%s,%s' % (fmt(mb[0]), fmt(mb[1])),
            fmt(q)))
    for m in ('NDPNet',):
        per = []
        for seed, r in zip(SEEDS, R[m]):
            if not r.gate:
                continue
            bins, rest = quintiles(r.proj, r.v['W2'], r.n6_act, r.s_act, n)
            per.append(bins)
            total = sum(b['contrib'] for b in bins) + rest
            ok = abs(total - r.v['W2'].mean()) <= 1e-9 * max(1.0, abs(r.v['W2'].mean()))
            sink.put(m, 'E_CHECK %s %s contributions_sum_to_W2_mean=%s off_support=%s' % (m, seed, 'yes' if ok else 'no',
                                                                                     fmt(rest)))
            need(ok, 'E contributions')
            for i, b in enumerate(bins):
                sink.put(m, 'E_BIN %s %s q%d n=%d absproj=%s,%s W2_mean=%s W2_contrib=%s N6_rate=%s S_rate=%s' % (
                    m, seed, i + 1, b['n'], fmt(b['lo']), fmt(b['hi']), fmt(b['w2_mean']), fmt(b['contrib']),
                    fmt(b['n6_rate']), fmt(b['s_rate'])))
        for i in range(5):
            g = lambda k: None if any(p[i][k] is None for p in per) else float(np.mean([p[i][k] for p in per]))
            sink.put(m, 'E_MEAN %s q%d seeds=%d n=%s W2_mean=%s W2_contrib=%s N6_rate=%s S_rate=%s' % (
                m, i + 1, len(per), fmt(g('n')), fmt(g('w2_mean')), fmt(g('contrib')), fmt(g('n6_rate')), fmt(g('s_rate'))))
    sink.close()
    return 0


# ------------------------------------------------------------------------------------------------ per window (乙, 丙)
def dist_to(P, a):
    return 1000.0 * np.sqrt(((P - P[a]) ** 2).sum(axis=-1)).mean(axis=-1)


def greedy(P):
    """Reps (indices) and radius after each added rep, up to MAXK reps; zero_k = reps count at the first zero-distance
    step that leaves actions outside the reps (0 if none)."""
    A = len(P)
    d = dist_to(P, 0)
    reps, rad, zero_k = [0], [float(d.max())], 0
    while len(reps) < min(A, MAXK):
        j = int(np.argmax(d))
        if d[j] == 0.0 and zero_k == 0:
            zero_k = len(reps)
        reps.append(j)
        d = np.minimum(d, dist_to(P, j))
        d[j] = 0.0
        rad.append(float(d.max()))
    return reps, rad, zero_k


def radius_at(rad, A, k):
    return 0.0 if k >= A else rad[k - 1]


def window_b(P, e, kinds):
    """乙 for one window and seed.  P (A, 30, 2) Top-1 in metres, e (A,) stored Top-1 ADE in mm, kinds (A,) str."""
    A = len(P)
    need(kinds[0] == 'S0', 'S0 first')
    reps, rad, zero_k = greedy(P)
    g = float(e[0]) - np.asarray(e, dtype=np.float64)
    g[0] = 0.0
    R = np.array([k == 'R' for k in kinds])
    ub_full = max(0.0, float(g.max()))
    ub_r = max(0.0, float(g[R].max())) if R.any() else 0.0
    radii = [radius_at(rad, A, k) for k in KS]
    ubrep, viol = [], 0
    for k, r in zip(KS, radii):
        u = max(0.0, float(g[reps[:k]].max()))
        ubrep.append(u)
        if not (-TOL <= ub_full - u <= r + TOL):
            viol += 1
    full = [radius_at(rad, A, k) for k in range(1, MAXK + 1)]
    kneed = [next((k for k, r in enumerate(full, 1) if r <= t), MAXK + 1) for t in THR]
    return dict(A=A, radii=radii, kneed=kneed, zero_k=zero_k, ub_full=ub_full, ub_r=ub_r, ubrep=ubrep, viol=viol)


def window_c(Ps, es, kinds):
    """丙 for one window with the same keys in all three seeds.  Returns common, separate, and per ordered pair (s, t):
    identity, displacement and path transport gains and H_t."""
    R = np.flatnonzero(np.array([k == 'R' for k in kinds]))
    gs = []
    for P, e in zip(Ps, es):
        g = float(e[0]) - np.asarray(e, dtype=np.float64)
        g[0] = 0.0
        gs.append(g)
    if len(R) == 0:
        z = {(s, t): (0.0, 0.0, 0.0, 0.0) for s in range(3) for t in range(3) if s != t}
        return 0.0, 0.0, z
    gR = [g[R] for g in gs]
    H = [max(0.0, float(x.max())) for x in gR]
    win = [int(np.argmax(x)) if x.max() > 0 else None for x in gR]
    common = max(0.0, float(np.mean(np.stack(gR), axis=0).max()))
    separate = float(np.mean(H))
    disp = [P[R] - P[0] for P in Ps]
    path = [P[R] for P in Ps]
    pairs = {}
    for s in range(3):
        for t in range(3):
            if s == t:
                continue
            a = win[s]
            if a is None:
                pairs[s, t] = (0.0, 0.0, 0.0, H[t])
                continue
            bd = int(np.argmin(dist_to(np.concatenate((disp[s][a:a + 1], disp[t])), 0)[1:]))
            bp = int(np.argmin(dist_to(np.concatenate((path[s][a:a + 1], path[t])), 0)[1:]))
            pairs[s, t] = (float(gR[t][a]), float(gR[t][bd]), float(gR[t][bp]), H[t])
    return common, separate, pairs


PAIRS = [(s, t) for s in range(3) for t in range(3) if s != t]


def row_header():
    h = ['z', 'repl', 'valid']
    for i in range(3):
        h += ['A%d' % i] + ['r%d_%d' % (i, k) for k in KS] + ['kn%d_%g' % (i, t) for t in THR]
        h += ['zero%d' % i, 'ubf%d' % i, 'ubr%d' % i] + ['ubp%d_%d' % (i, k) for k in KS] + ['viol%d' % i]
    h += ['common', 'separate']
    for s, t in PAIRS:
        h += ['id%d%d' % (s, t), 'dp%d%d' % (s, t), 'pa%d%d' % (s, t), 'Ht%d%d' % (s, t)]
    return h


def row_values(z, repl, valid, bs, c):
    v = [z, int(repl), int(valid)]
    for b in bs:
        v += [b['A']] + b['radii'] + b['kneed'] + [b['zero_k'], b['ub_full'], b['ub_r']] + b['ubrep'] + [b['viol']]
    if c is None:
        v += ['NA'] * (2 + 4 * len(PAIRS))
    else:
        common, separate, pairs = c
        v += [common, separate]
        for p in PAIRS:
            v += list(pairs[p])
    return [fmt(x) if not isinstance(x, str) else x for x in v]


# ------------------------------------------------------------------------------------------------ ledger readers
def t1_reader(model, seed, cfg, canon, mine):
    """Yields (z, kinds, keys, P, e, H_record) for the windows z in mine, canonical order."""
    sys.path.insert(0, cfg['T1_CODE'])
    import r9_input as A
    if not hasattr(t1_reader, 'roster'):
        t1_reader.roster = A.roster(A.H / 'inputs/windows.jsonl', A.H / 'inputs/indexes/cache/WINDOWS.jsonl',
                                    A.H / 'k31_a.jsonl', True)[1]
    ordered = t1_reader.roster
    need([m['id'] for m in ordered] == canon, 'T1 roster order')
    st, pin = A.real_stream(model, int(seed))
    root = cfg['NDP_ROOT'] if model == 'NDPNet' else cfg['DT_ROOT']
    with open(os.path.join(root, 'restricted', seed, 'actions.jsonl'), 'rb') as f:
        for z, line in enumerate(f):
            if z not in mine:
                continue
            d = json.loads(line)
            m = ordered[z]
            need(d['id'] == m['id'] == canon[z], 'T1 window id')
            amap = {tuple(a): float(v) for a, v in zip(d['actions'], d['action_ade'])}
            keep = [x for x in st.window(m) if x[0][0] != 'O']
            keys = [tuple(x[0]) for x in keep]
            need(all(k in amap for k in keys) and len(keys) == sum(1 for a in d['actions'] if a[0] != 'O'),
                 'T1 ledger keys against actions.jsonl')
            P = np.stack([x[1][x[3]] for x in keep]).astype(np.float64)
            e = np.array([amap[k] for k in keys])
            l, n = len(d['outside']), len(d['slots']) - 1
            v = d['action_ade']
            H = max(0.0, float(v[0]) - min(float(x) for x in v[1 + n:1 + n + n * l])) if l else 0.0
            yield z, [k[0] for k in keys], keys, P, e, H


def ab_reader(seed, cfg, canon, mine):
    c = cfg['AUTOBOT'][seed]
    d = c['dir']
    header = json.loads(read_checked(os.path.join(d, 'HEADER.json'), c['header'], 'AB header'))
    need(str(header['seed']) == seed and header['store'] == 'xy30', 'AB header seed/store')
    rows = json.loads(read_checked(os.path.join(d, 'INDEX.json'), c['index'], 'AB index'))
    raw = read_checked(os.path.join(d, 'ACTION_IDENTITIES.jsonl'), c['identities'], 'AB identities')
    ident = {}
    for line in raw.decode('utf-8').splitlines():
        if line.strip():
            x = json.loads(line)
            ident[x['scenario_id']] = x
    rows = sorted(rows, key=lambda r: int(r['superset_index']))
    need([r['scenario_id'] for r in rows] == canon, 'AB ledger order')
    sd = os.path.join(cfg['AB_ROOT'], seed)
    with np.load(os.path.join(sd, 'store_%s.npz' % seed), allow_pickle=False) as z:
        top1_ade, offsets = z['top1_ade'].astype(np.float64), z['offsets'].astype(np.int64)
        wids = json.loads(bytes(z['window_ids_json']).decode('utf-8'))
    need(wids == canon and len(offsets) == len(canon) + 1, 'AB store order')
    with open(os.path.join(sd, 'window_quantities.csv'), encoding='utf-8', newline='') as f:
        Hrec = {r['window_id']: float(r['H_top1']) for r in csv.DictReader(f)}
    kmap = {0: 'S0', 1: 'D', 2: 'R'}
    for zi, r in enumerate(rows):
        if zi not in mine:
            continue
        x = ident[r['scenario_id']]
        p = os.path.normpath(os.path.join(d, r['file']))
        need(p.startswith(d + os.sep) and '..' not in r['file'], 'AB shard path')
        b = read_checked(p, r['sha256'], 'AB shard')
        with np.load(io.BytesIO(b), allow_pickle=False) as z:
            a = {k: z[k] for k in ('traj', 'probs', 'top1', 'a_type', 'o_slot', 'i_index')}
        A = len(x['action_ids'])
        need(a['traj'].shape == (A, 6, 30, 2) and a['probs'].shape == (A, 6), 'AB shapes')
        need(np.array_equal(a['top1'].astype(np.int64), np.argmax(a['probs'], axis=1)), 'AB top1 first maximum')
        acts = [tuple(int(v) for v in t) for t in zip(a['a_type'], a['o_slot'], a['i_index'])]
        need(acts == [tuple(v) for v in x['action_ids']], 'AB actions against identities')
        e = top1_ade[offsets[zi]:offsets[zi + 1]]
        need(len(e) == A, 'AB store length')
        keys = [(kmap[k], o, i) for k, o, i in acts]
        P = a['traj'][np.arange(A), a['top1'].astype(np.int64)].astype(np.float64)
        yield zi, [k[0] for k in keys], keys, P, e, Hrec[canon[zi]]


def wf_menu_ok(r, kinds):
    slots, outs = r['slot_ids'], r['candidate_ids']
    m = sum(1 for s in slots if s is not None) - 1
    want = ['S0'] + ['D'] * m + ['R'] * (m * len(outs))
    if kinds != want:
        return False
    acts = r['actions']
    d = [(int(a['slot'])) for a in acts[1:1 + m]]
    rr = [(int(a['slot']), int(a['candidate'])) for a in acts[1 + m:]]
    return d == list(range(1, m + 1)) and rr == [(i, j) for i in range(1, m + 1) for j in range(len(outs))]


def wf_reader(seed, cfg, canon, mine):
    F = json.loads(read_checked(cfg['WF_F'], cfg['WF_F_PIN'], 'WF F.json'))
    f = F[seed]
    d = cfg['WF_LEDGERS'][seed]
    need(os.path.join(f['path'], 'ledger') == d, 'WF ledger path')
    index = json.loads(read_checked(os.path.join(d, 'INDEX.json'), f['header']['ledger/INDEX.json'], 'WF index'))
    read_checked(os.path.join(d, 'HEADER.json'), index['header_sha256'], 'WF header')
    need(sorted(r['vehicle_day'] for r in index['windows']) == sorted(canon), 'WF window set')
    keep = {canon[z] for z in mine}
    by = {r['vehicle_day']: r for r in index['windows'] if r['vehicle_day'] in keep}
    del index
    z = wf_reduced(cfg['WF_ROOT'], seed)
    need([x[0] for x in z[11]] == canon and len(z[9]) == len(canon), 'WF REDUCED order')
    rows = {zi: z[9][zi] for zi in mine}
    b7 = {zi: z[11][zi] for zi in mine}
    del z
    for zi in range(len(canon)):
        if zi not in mine:
            continue
        r = by[canon[zi]]
        b = read_checked(os.path.join(d, r['window_id'] + '.npz'), r['shard_sha256'], 'WF shard')
        with np.load(io.BytesIO(b), allow_pickle=False) as q:
            t, p, top = q['trajectory'], q['probability'], q['top1']
        A = len(r['actions'])
        need(t.shape == (A, 6, 60, 5) and p.shape == (A, 6), 'WF shapes')
        need(np.array_equal(top.astype(np.int64), np.argmax(p, axis=1)), 'WF top1 first maximum')
        kinds = [a['kind'] for a in r['actions']]
        need(wf_menu_ok(r, kinds), 'WF ledger order against the native menu')
        slots_red, outs_red, J = rows[zi][0], rows[zi][1], rows[zi][2]
        need(list(slots_red) == list(r['slot_ids']) and list(outs_red) == list(r['candidate_ids']), 'WF slots/outs')
        need(len(J) == A, 'WF J length')
        keys = [(a['kind'], int(a['slot']), int(a['candidate'])) for a in r['actions']]
        P = t[np.arange(A), top.astype(np.int64), :30, :2].astype(np.float64)
        yield zi, kinds, keys, P, np.asarray(J, dtype=np.float64), float(b7[zi][3])


def led_part(model, out, k, K, cfg, gates, canon, repl):
    mine = set(range(k, len(canon), K))
    od = os.path.join(out, model.lower())
    os.makedirs(od, mode=0o700, exist_ok=True)
    readers = []
    for seed in SEEDS:
        if model in ('NDPNet', 'DenseTNT'):
            readers.append(t1_reader(model, seed, cfg, canon, mine))
        elif model == 'AutoBot':
            readers.append(ab_reader(seed, cfg, canon, mine))
        else:
            readers.append(wf_reader(seed, cfg, canon, mine))
    p = os.path.join(od, 'chunk_%d_of_%d.tsv' % (k, K))
    fd = os.open(p, os.O_WRONLY | os.O_CREAT | os.O_EXCL, 0o600)
    nwin = hmis = viol = cbad = 0
    t0 = time.perf_counter()
    with os.fdopen(fd, 'w', encoding='utf-8') as f:
        f.write('\t'.join(row_header()) + '\n')
        for items in zip(*readers):
            zs = {it[0] for it in items}
            need(len(zs) == 1, 'seed readers out of step')
            z = items[0][0]
            bs = []
            for zz, kinds, keys, P, e, H in items:
                b = window_b(P, e, kinds)
                if abs(b['ub_r'] - H) > TOL * max(1.0, abs(H)):
                    hmis += 1
                viol += b['viol']
                bs.append(b)
            same = all(it[2] == items[0][2] for it in items)
            valid = same and all(gates)
            c = window_c([it[3] for it in items], [it[4] for it in items], items[0][1]) if valid else None
            if c is not None and c[0] > c[1] + 1e-9:
                cbad += 1
            f.write('\t'.join(row_values(z, repl[z], valid, bs, c)) + '\n')
            nwin += 1
    print('LED %s chunk %d/%d windows=%d H_mismatch=%d bound_violations=%d common_gt_separate=%d seconds=%s' % (
        model, k, K, nwin, hmis, viol, cbad, round(time.perf_counter() - t0, 1)), flush=True)
    need(nwin == len(mine), 'chunk window count')
    need(hmis == 0, 'upper bound from the stored errors differs from the record')
    need(viol == 0, 'representative bound violated')
    need(cbad == 0, 'common optimum above separate')
    return 0


# ------------------------------------------------------------------------------------------------ merge
QS = (0.10, 0.25, 0.50, 0.75, 0.90)


def qline(x):
    x = np.asarray(x, dtype=np.float64)
    if len(x) <= SUPPRESS_AT:
        return 'n=%d suppressed' % len(x)
    q = np.quantile(x, QS)
    return 'n=%d mean=%s %s max=%s' % (len(x), fmt(x.mean()), ' '.join('q%02d=%s' % (int(a * 100), fmt(b))
                                                                       for a, b in zip(QS, q)), fmt(x.max()))


def merge_part(model, out, K):
    od = os.path.join(out, model.lower())
    rows = []
    for k in range(K):
        with open(os.path.join(od, 'chunk_%d_of_%d.tsv' % (k, K)), encoding='utf-8') as f:
            r = list(csv.DictReader(f, delimiter='\t'))
        rows += r
    rows.sort(key=lambda r: int(r['z']))
    need([int(r['z']) for r in rows] == list(range(len(rows))), 'merge window set')
    sink = Sink(out, 'merge_' + model.lower())
    num = lambda r, c: float(r[c])
    repl = np.array([r['repl'] == '1' for r in rows])
    for sup, mask in (('all', np.ones(len(rows), bool)), ('repl', repl)):
        sel = [r for r, m in zip(rows, mask) if m]
        for i, seed in list(enumerate(SEEDS)) + [(None, 'pooled')]:
            idx = range(3) if i is None else (i,)
            for k in KS:
                x = [num(r, 'r%d_%d' % (j, k)) for r in sel for j in idx]
                sink.put(model, 'B_RAD %s %s %s k=%d %s' % (model, sup, seed, k, qline(x)))
            for t in THR:
                x = np.array([num(r, 'kn%d_%g' % (j, t)) for r in sel for j in idx])
                over = int((x > MAXK).sum())
                inside = x[x <= MAXK]
                sink.put(model, 'B_KNEED %s %s %s thr=%g over256=%d %s' % (model, sup, seed, t, over, qline(inside)))
            zero = sum(1 for r in sel for j in idx if num(r, 'zero%d' % j) > 0)
            sink.put(model, 'B_ZERO %s %s %s windows=%d of=%d' % (model, sup, seed, zero, len(sel) * len(idx)))
            ubf = np.mean([num(r, 'ubf%d' % j) for r in sel for j in idx])
            ubr = np.mean([num(r, 'ubr%d' % j) for r in sel for j in idx])
            for k in KS:
                u = np.mean([num(r, 'ubp%d_%d' % (j, k)) for r in sel for j in idx])
                sink.put(model, 'B_UB %s %s %s k=%d ub_rep_mean=%s ub_full_mean=%s ratio=%s ub_R_mean=%s' % (
                    model, sup, seed, k, fmt(u), fmt(ubf), fmt(u / ubf if ubf else None), fmt(ubr)))
    viol = sum(int(num(r, 'viol%d' % j)) for r in rows for j in range(3))
    sink.put(model, 'B_CHECK %s bound_violations=%d' % (model, viol))
    val = [r for r in rows if r['valid'] == '1']
    sink.put(model, 'C_WINDOWS %s valid=%d of=%d valid_repl=%d' % (model, len(val), len(rows),
                                                                  sum(1 for r in val if r['repl'] == '1')))
    if val:
        cm, sp = np.mean([num(r, 'common') for r in val]), np.mean([num(r, 'separate') for r in val])
        bad = sum(1 for r in val if num(r, 'common') > num(r, 'separate') + 1e-9)
        sink.put(model, 'C_COMMON %s common_mean=%s separate_mean=%s ratio=%s common_gt_separate=%d' % (
            model, fmt(cm), fmt(sp), fmt(cm / sp if sp else None), bad))
        acc = {'id': [], 'dp': [], 'pa': []}
        for s, t in PAIRS:
            ht = np.mean([num(r, 'Ht%d%d' % (s, t)) for r in val])
            parts = []
            for key in ('id', 'dp', 'pa'):
                g = np.mean([num(r, '%s%d%d' % (key, s, t)) for r in val])
                ratio = g / ht if ht else None
                if ratio is not None:
                    acc[key].append(ratio)
                parts.append('%s_mean=%s %s_ratio=%s' % (key, fmt(g), key, fmt(ratio)))
            sink.put(model, 'C_PAIR %s %s->%s H_t_mean=%s %s' % (model, SEEDS[s][-2:], SEEDS[t][-2:], fmt(ht),
                                                                  ' '.join(parts)))
        sink.put(model, 'C_AVG %s pairs=6 id_ratio_mean=%s dp_ratio_mean=%s pa_ratio_mean=%s' % (
            model, fmt(np.mean(acc['id'])), fmt(np.mean(acc['dp'])), fmt(np.mean(acc['pa']))))
    sink.close()
    print('MERGE %s windows=%d bound_violations=%d' % (model, len(rows), viol), flush=True)
    need(viol == 0, 'bound violations in merge')
    return 0


# ------------------------------------------------------------------------------------------------ selftest
def selftest():
    rng = np.random.default_rng(7)
    res = []

    def window(A, nR, dup=None):
        P = rng.normal(size=(A, 30, 2))
        if dup is not None:
            P[dup[1]] = P[dup[0]]
        gt = rng.normal(size=(30, 2))
        e = 1000.0 * np.sqrt(((P - gt) ** 2).sum(-1)).mean(-1)
        kinds = ['S0'] + ['D'] * (A - 1 - nR) + ['R'] * nR
        return P, e, kinds
    P, e, kinds = window(7, 4)
    b = window_b(P, e, kinds)
    res.append(('B1 distinct menu: no zero step, no violation, radius_1 = max displacement',
                b['zero_k'] == 0 and b['viol'] == 0 and abs(b['radii'][0] - dist_to(P, 0).max()) < 1e-12, b['zero_k']))
    P2, e2, k2 = window(8, 5, dup=(3, 7))
    b2 = window_b(P2, e2, k2)
    res.append(('B2 must fail: a copied action gives a zero farthest distance that is counted', b2['zero_k'] > 0,
                b2['zero_k']))
    e3 = e.copy()
    far = int(np.argmax(dist_to(P, 0)))
    e3[far] = e3[0] - (b['ub_full'] + 10 * b['radii'][0] + 100.0)
    b3 = window_b(P, e3, kinds)
    res.append(('B3 must fail: errors inconsistent with the trajectories break the representative bound',
                b3['viol'] > 0, b3['viol']))
    PB, eB, kB = window(300, 290)
    bB = window_b(PB, eB, kB)
    res.append(('B4 large menu: radii non-increasing, no violation, k-needed in range',
                all(x >= y - 1e-12 for x, y in zip(bB['radii'], bB['radii'][1:])) and bB['viol'] == 0
                and all(1 <= k <= MAXK + 1 for k in bB['kneed']), bB['radii'][-1]))
    Pc, ec, kc = window(12, 9)
    c = window_c([Pc] * 3, [ec] * 3, kc)
    ok = all(abs(c[2][p][0] - c[2][p][3]) < 1e-12 and abs(c[2][p][1] - c[2][p][3]) < 1e-12
             and abs(c[2][p][2] - c[2][p][3]) < 1e-12 for p in PAIRS)
    res.append(('C1 must fail case: three identical seeds give transport ratio 1 and common = separate',
                ok and abs(c[0] - c[1]) < 1e-12, (c[0], c[1])))
    Pd, ed, kd = window(12, 9)
    c2 = window_c([Pc, Pc, Pd], [ec, ec, ed], kc)
    res.append(('C2 two identical seeds: identity transport between them equals the target bound',
                abs(c2[2][0, 1][0] - c2[2][0, 1][3]) < 1e-12 and c2[0] <= c2[1] + 1e-12, c2[2][0, 1]))
    Pe, ee, ke = window(12, 9)
    c3 = window_c([Pc, Pd, Pe], [ec, ed, ee], kc)
    res.append(('C3 common optimum <= separate on unrelated seeds', c3[0] <= c3[1] + 1e-12, (c3[0], c3[1])))
    n = 9
    X = rng.normal(size=(n, 3))
    Xs = X.copy()
    Xs[:, 1] = 0.0
    T = Xs.mean(axis=0)
    res.append(('D1 must fail case: S equal to a correction gives a zero column', T[1] == 0.0, T[1]))
    M = build_matrix(n)
    fresh = np.random.Generator(np.random.PCG64(MATRIX_SEED)).integers(0, n, size=(PREFIX_ROWS, n))
    res.append(('D2 matrix prefix equals a fresh generator; another seed differs',
                np.array_equal(M[:PREFIX_ROWS], fresh) and matrix_digest(build_matrix(n, MATRIX_SEED + 1)) !=
                matrix_digest(M), M.shape))
    Tb = draw_means(M, X)
    direct = np.array([X[M[r]].mean(axis=0) for r in range(50)])
    res.append(('D3 draw means equal the direct resample means', np.allclose(Tb[:50], direct, rtol=0, atol=1e-12),
                float(np.abs(Tb[:50] - direct).max())))
    q, bands, sd = maxstat(X.mean(axis=0), Tb)
    res.append(('D4 simultaneous bands contain the point and q above the single-column 1.96 order',
                all(b[0] <= t <= b[1] for b, t in zip(bands, X.mean(axis=0))) and q > 1.5, q))
    x = np.where(rng.random(n) < 0.5, X[:, 0], np.nan)
    tb = draw_means(M, x)[:, 0]
    direct = np.array([np.nanmean(x[M[r]]) if np.isfinite(x[M[r]]).any() else np.nan for r in range(50)])
    res.append(('D5 support by NaN equals the resample mean over the support', np.allclose(tb[:50], direct, equal_nan=True),
                float(np.nanmax(np.abs(tb[:50] - direct)))))
    proj = [None if i % 3 == 0 else float(rng.normal()) for i in range(40)]
    w2 = np.where([p is None for p in proj], 0.0, rng.normal(size=40))
    bins, rest = quintiles(proj, w2, rng.random(40) < .5, rng.random(40) < .5, 40)
    tot = sum(b['contrib'] for b in bins) + rest
    res.append(('E1 contributions sum to the W2 mean', abs(tot - w2.mean()) < 1e-12, tot))
    tot2 = sum(b['contrib'] for b in bins[1:]) + rest
    res.append(('E2 must fail: dropping a bin breaks the sum', abs(tot2 - w2.mean()) > 1e-12, tot2))
    return res


# ------------------------------------------------------------------------------------------------ guard and main
def guard(out, cfg, fixture=False):
    allowed_prefix = [os.path.abspath(out) + os.sep] + [p + os.sep for p in {sys.prefix, sys.base_prefix, sys.exec_prefix}]
    allowed_prefix += ['/proc/', '/dev/', '/sys/']
    allowed_prefix += [os.path.abspath(cfg['T1_CODE'].split('/code/')[0] + '/code') + os.sep,
                       os.path.abspath(T1_STREAMS + '/ndpnet') + os.sep, os.path.abspath(T1_STREAMS + '/densetnt') + os.sep,
                       os.path.abspath(cfg['AB_ROOT']) + os.sep]
    allowed_prefix += [os.path.abspath(c['dir']) + os.sep for c in cfg['AUTOBOT'].values()]
    allowed_prefix += [os.path.abspath(d) + os.sep for d in cfg['WF_LEDGERS'].values()]
    files = {os.path.abspath(cfg['WF_F'])}
    files |= {os.path.abspath(os.path.join(T1_INPUTS, p)) for p in ('inputs/windows.jsonl',
                                                                    'inputs/indexes/cache/WINDOWS.jsonl', 'k31_a.jsonl')}
    for root in (cfg['NDP_ROOT'], cfg['DT_ROOT']):
        for s in SEEDS:
            files |= {os.path.abspath(os.path.join(root, 'restricted', s, x)) for x in ('actions.jsonl', 'seed.json')}
    for s in SEEDS:
        files.add(os.path.abspath(os.path.join(cfg['WF_ROOT'], 'WF-MAIN-CL1313-%s-a01' % s[-2:], 'private',
                                               'REDUCED.bin')))
    allowed_prefix = tuple(allowed_prefix)
    opened = set()

    def hook(event, args):
        if event != 'open' or not args or isinstance(args[0], int):
            return
        ap = os.path.abspath(os.fsdecode(args[0]))
        low = ap.lower()
        if any(w in low for w in TRUTH_WORDS):
            raise PermissionError('guard refused a truth-word path')
        if ap in files or ap.startswith(allowed_prefix) or ap.rstrip(os.sep) == os.path.abspath(out):
            opened.add(ap)
            return
        raise PermissionError('guard refused an open')
    sys.addaudithook(hook)
    return opened


def main(argv):
    with open(os.path.abspath(__file__), 'rb') as f:
        me = sha_bytes(f.read())
    print('PROGRAM deep_01.py', me, 'numpy', np.__version__, flush=True)
    res = selftest()
    for name, ok, info in res:
        print('SELFTEST', 'PASS' if ok else 'FAIL', name, '' if ok else repr(info)[:120], flush=True)
    if not all(ok for _, ok, _ in res):
        print('STOP selftest')
        return 3
    print('SELFTEST %d/%d PASS' % (len(res), len(res)), flush=True)
    if argv[0] == 'selftest':
        return 0
    cfg = dict(CFG)
    fixture = os.environ.get('DEEP_FIXTURE')
    if fixture:
        with open(fixture, encoding='utf-8') as f:
            cfg.update(json.load(f))
        cfg['fixture'] = True
    out = os.path.abspath(argv[1] if argv[0] == 'rec' else argv[2])
    opened = guard(out, cfg)
    for probe in ('/mnt/evo/thsxw/womd_eval/__probe_truth_not_named__', '/home/thsxw/__deep_probe_not_named__'):
        try:
            open(probe, 'rb')
            print('STOP probe accepted', probe)
            return 6
        except PermissionError:
            print('PROBE refused', probe, flush=True)
        except OSError as e:
            print('STOP probe reached the file system', type(e).__name__)
            return 6
    if argv[0] == 'rec':
        rc = rec_part(cfg, out)
    elif argv[0] == 'led':
        model, k, K = argv[1], int(argv[3]), int(argv[4])
        need(model in MODELS, 'model')
        recs = []
        for seed in SEEDS:
            if model == 'NDPNet':
                recs.append(t1_seed(cfg['NDP_ROOT'], seed))
            elif model == 'DenseTNT':
                recs.append(t1_seed(cfg['DT_ROOT'], seed))
            elif model == 'AutoBot':
                recs.append(ab_seed(cfg['AB_ROOT'], seed))
            else:
                recs.append(wf_seed(cfg['WF_ROOT'], seed))
        canon = recs[0].ids
        need(all(r.ids == canon for r in recs), 'record order across seeds')
        rc = led_part(model, out, k, K, cfg, [r.gate for r in recs], canon, recs[0].repl)
    elif argv[0] == 'merge':
        rc = merge_part(argv[1], out, int(argv[3]))
    else:
        print('STOP mode')
        return 2
    print('OPEN_CHECK opened=%d truth_word_paths=%d' % (len(opened), sum(1 for p in opened
                                                                          if any(w in p.lower() for w in TRUTH_WORDS))))
    return rc


if __name__ == '__main__':
    try:
        sys.exit(main(sys.argv[1:]))
    except Stop as e:
        print('STOP', str(e)[:300], flush=True)
        sys.exit(4)
    except Exception as e:
        import traceback
        print('ERROR', type(e).__name__, str(e)[:200], flush=True)
        print(' | '.join(traceback.format_exc().splitlines()[-4:])[:800], flush=True)
        sys.exit(1)
