"""Deepen batch 1 (main board note 8b58f774, 甲 4, 乙, 丙, 丁, 戊) on the stored first-read records and the evaluation
ledgers of NDPNet, DenseTNT, AutoBot and Wayformer (WOMD) (research 11, 2026-12-25; 241 only).
Post-hoc description, not a registered result.  Reads no truth, label or annotation file: per-action errors are the ones
the first reads stored (NDPNet/DenseTNT restricted/<seed>/actions.jsonl action_ade; AutoBot store_<seed>.npz top1_ade;
Wayformer private/REDUCED.bin per-window J); trajectories come from the label-free evaluation ledgers.

Modes
  selftest                   synthetic checks of every reducer, the must-fail cases of the note among them
  rec <out>                  甲 4 (H, W4, W2, W1 on all windows, own replaceable windows and the four-model common
                             replaceable windows; A95 band on the common support), 丁 (S minus each of ten direct
                             corrections, simultaneous max-|t| 95% band, the smallest of the ten and its A95 band),
                             戊 (NDPNet).  Draws: the registered scene matrix (PCG64(20261115), 2,000 + 18,000 rows over
                             the registered window order), the same rows for every model and column.
  led <model> <out> <k> <K>  乙 and 丙 for the windows at canonical position z with z % K == k; one TSV row per window
                             in <out>/<model>/ (mode 0600; stays on this host)
  merge <model> <out> <K>    reads the K chunk files, prints the 乙 / 丙 summaries and their checks
DenseTNT: every number goes to <out>/densetnt/<part>.txt (mode 0600); stdout gets that file's size and SHA-256 and the
check statuses only.

Definitions (mm; Top-1 = the stored first maximum of the six scores; windows keyed by their scene key, canonical order =
the NDPNet record order, which must be increasing in the registered index)
  乙 menu     不动 (S0) and every D and R action (O controls are not actions of the note), as in the response table
  distance    1000 * mean over the 30 stored frames of the Euclidean norm between two Top-1 trajectories (metres in the
              ledgers); equal to the distance between the two displacements from S0
  gain        g(a) = e(S0) - e(a), e = stored Top-1 ADE in mm; g(S0) = 0
  乙 greedy   reps start at S0; each step adds the non-rep action farthest from the reps (first index on ties);
              radius_k = max over the menu of the distance to the nearest of the first k reps; k >= menu size gives 0.
              zero step = a step whose farthest non-rep distance is 0 (an output repeated); counted per window
              UB_full = max(0, max g over the menu); UB_rep(k) = max(0, max g over the first k reps); per window and k
              0 <= UB_full - UB_rep(k) <= radius_k (+1e-3 mm), else STOP; UB_R = max(0, max g over R) must equal the
              record's H (1e-6 relative), else STOP; unit check: the largest |g(a)| / d(a, S0) over actions with
              d >= 1 mm lies in [0.5, 1 + 1e-3] for each model, else STOP
  丙          windows whose three ledgers list the same physical action keys, all three seeds past their gate.
              menu = 不动 plus the R actions (the registered menu of H and of the copy).  Common optimum: max over the
              menu of the three-seed mean gain; separate optimum: mean of the three per-seed maxima (= H).  Winner of
              seed s: first R action with the largest positive gain; none -> abstain, transported gain 0.  Identity
              transport = the registered copy (same key); displacement transport: the R action of the target seed
              whose displacement from its S0 is nearest to the source winner's displacement from the source S0;
              path transport: the R action of the target seed whose Top-1 is nearest to the source winner's Top-1.
              Reported per ordered seed pair: mean target gain over the windows and its ratio to the mean target H.
              Check common <= separate per window (+1e-9), else STOP.
  丁          per window the mean over passing seeds of S - each of N1..N5(F0), N6(F0), N6-1se, C(F0), CG(F0), M1;
              band_j = T_j +- q sd_j, q = 95% quantile over draws of max_j |T*_j - T_j| / sd_j
  戊          NDPNet, per seed: valued windows (replaceable, N6 projection finite and not 0, as in the ruler sheet) in five
              equal-count bins of |projection| (rank order, canonical position breaks ties); per bin W2 mean,
              contribution sum(W2 over the bin) / 5,858, N6 acted rate, S acted rate; then the mean over seeds
Version 02 (2026-12-25): deep_01 let both transports also pick 不动; 02 picks among the R actions (note 丙 1 names 不动 only for the optimum).
usage: python -I -B deep_02.py selftest | rec <out> | led <model> <out> <k> <K> | merge <model> <out> <K>"""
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
BOUND_TOL = 1e-3
TIGHT_MIN_MM = 1.0
MATRIX_SEED, PREFIX_ROWS, EXTRA_ROWS = 20261115, 2000, 18000
CHUNK_ROWS = 500
QS = (0.10, 0.25, 0.50, 0.75, 0.90)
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
CFG = dict(NDP_ROOT=NDP_ROOT, DT_ROOT=DT_ROOT, T1_CODE=T1_CODE, T1_STREAMS=T1_STREAMS, T1_INPUTS=T1_INPUTS,
           AB_ROOT=AB_ROOT, AUTOBOT=AUTOBOT, WF_ROOT=WF_ROOT, WF_F=WF_F, WF_F_PIN=WF_F_PIN, WF_LEDGERS=WF_LEDGERS)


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
    if isinstance(x, (bool, np.bool_)):
        return str(int(x))
    if isinstance(x, (int, np.integer)):
        return str(int(x))
    x = float(x)
    return repr(x) if math.isfinite(x) else 'NA'


def arm_name(k):
    return k.replace('|F0', '(F0)')


class Sink:
    """stdout for NDPNet, AutoBot, Wayformer; one 0600 file per part for DenseTNT."""

    def __init__(self, out, part):
        self.dt, self.out, self.part = [], out, part

    def put(self, model, text):
        if False:
            self.dt.append(text)
        else:
            print(text, flush=True)

    def close(self):
        if not self.dt:
            return
        d = os.path.join(self.out, 'densetnt')
        os.makedirs(d, mode=0o700, exist_ok=True)
        p = os.path.join(d, self.part + '.txt')
        b = ('\n'.join(self.dt) + '\n').encode('utf-8')
        fd = os.open(p, os.O_WRONLY | os.O_CREAT | os.O_EXCL, 0o600)
        with os.fdopen(fd, 'wb') as f:
            f.write(b)
        print('DT_FILE', self.part, len(b), sha_bytes(b), flush=True)


# ------------------------------------------------------------------------------------------------ registered draws
def build_matrix(n, seed=MATRIX_SEED):
    """womdr/draws.py build_matrix: one generator, 2,000 rows then 18,000 rows."""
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


def strict_band(d):
    """A95: linear 2.5% and 97.5% quantiles; NA if any draw is undefined (womdr/draws.py strict_band)."""
    d = np.asarray(d, dtype=np.float64)
    if not np.isfinite(d).all():
        return None
    q = np.quantile(d, [0.025, 0.975])
    return [float(q[0]), float(q[1])]


def ding(T, Tb):
    """丁 for one model: T (10,) point differences, Tb (draws, 10).  Simultaneous band by the max statistic; the
    smallest of the ten with the A95 band of the per-draw minimum."""
    sd = Tb.std(axis=0, ddof=1)
    use = sd > 0
    z = np.abs(Tb[:, use] - T[use]) / sd[use]
    q = float(np.quantile(z.max(axis=1), 0.95)) if use.any() else 0.0
    bands = [[float(t - q * s), float(t + q * s)] if u else [float(t), float(t)] for t, s, u in zip(T, sd, use)]
    j = int(np.argmin(T))
    return dict(q=q, bands=bands, sd=sd, jmin=j, minband=strict_band(Tb.min(axis=1)))


# ------------------------------------------------------------------------------------------------ records
class Rec:
    def __init__(self):
        self.ids = self.gate = self.repl = self.s_act = self.n6_act = self.proj = self.boot = self.index = None
        self.v, self.tot = {}, {}

    def take(self, perm):
        r = Rec()
        r.gate, r.boot = self.gate, self.boot
        r.ids = [self.ids[i] for i in perm]
        r.repl = self.repl[perm]
        r.v = {k: a[perm] for k, a in self.v.items()}
        r.tot = {k: a[perm] for k, a in self.tot.items()}
        r.s_act = None if self.s_act is None else self.s_act[perm]
        r.n6_act = None if self.n6_act is None else self.n6_act[perm]
        r.proj = None if self.proj is None else [self.proj[i] for i in perm]
        r.index = None if self.index is None else [self.index[i] for i in perm]
        return r


def align(rec, canon):
    pos = {w: i for i, w in enumerate(rec.ids)}
    need(len(pos) == len(rec.ids) == len(canon) and set(pos) == set(canon), 'window set differs')
    return rec.take([pos[w] for w in canon])


def t1_rows(lines):
    rec = Rec()
    ids, idx, repl, s_act, n6_act, proj = [], [], [], [], [], []
    cols = {q: [] for q in QTY}
    tot = {k: [] for k in ('S|F0',) + TEN}
    for line in lines:
        if not line.strip():
            continue
        d = json.loads(line)
        l, n = len(d['outside']), len(d['slots']) - 1
        acts, v = d['actions'], d['action_ade']
        need(len(acts) == len(v) == 1 + n + n * l + n, 'physical order')
        need(acts[0][0] == 'S0' and all(a[0] == 'D' for a in acts[1:1 + n])
             and all(a[0] == 'R' for a in acts[1 + n:1 + n + n * l]), 'action kinds')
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
        idx.append(int(d['index']))
        repl.append(l >= 1)
        need(type(f['S_abstain']) is bool, 'S flag')
        s_act.append(not f['S_abstain'])
        a6 = f.get('N6_abstain')
        n6_act.append(None if a6 is None else (not a6))
        p = f.get('N6_projection')
        proj.append(float(p) if (l >= 1 and type(p) is float and math.isfinite(p)) else None)
    rec.ids, rec.index, rec.repl = ids, idx, np.array(repl, dtype=bool)
    rec.v = {q: np.array(c, dtype=np.float64) for q, c in cols.items()}
    rec.tot = {k: np.array(c, dtype=np.float64) for k, c in tot.items()}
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


def ab_files(root, seed):
    d = os.path.join(root, seed)
    return [os.path.join(d, x) for x in ('ARM_GAINS.csv', 'window_quantities.csv', 'SEED_AGGREGATES.json',
                                         'store_%s.npz' % seed)]


def ab_seed(root, seed):
    pa, pw, pg, _ = ab_files(root, seed)
    with open(pa, encoding='utf-8', newline='') as f:
        rows = list(csv.DictReader(f))
    with open(pw, encoding='utf-8', newline='') as f:
        wq = {r['window_id']: r for r in csv.DictReader(f)}
    with open(pg, encoding='utf-8') as f:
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
    """reduced.py load(): 8-byte big-endian header length, JSON header, then array blocks."""
    size = struct.unpack('>Q', data[:8])[0]
    pos = [8 + size]
    need(pos[0] <= len(data), 'header')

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


def wf_path(root, seed):
    return os.path.join(root, 'WF-MAIN-CL1313-%s-a01' % seed[-2:], 'private', 'REDUCED.bin')


def wf_reduced(root, seed):
    with open(wf_path(root, seed), 'rb') as f:
        return reduced_load(f.read())


def wf_seed(root, seed):
    s, draw, prelog, zv, loss, pair, stats, mu, receipt, rows, arms, b7 = wf_reduced(root, seed)
    rec = Rec()
    rec.gate = zv['gate']['pass']
    need(type(rec.gate) is bool and (rows is not None) == rec.gate and rec.gate, 'WF gate')
    n = len(b7)
    need(n == len(rows) and arms.shape == (n, 18), 'WF arms')
    need(all(len(r[1]) == int(x[1]) for r, x in zip(rows, b7)), 'WF L against outs')
    col = {k: arms[:, i].astype(np.float64) for i, k in enumerate(WF_ARMS + WF_PAIRED)}
    rec.ids = [x[0] for x in b7]
    rec.repl = np.array([int(x[1]) >= 1 for x in b7], dtype=bool)
    rec.tot = {k: col[k] for k in ('S|F0',) + TEN}
    rec.v = dict(H=np.array([float(x[3]) for x in b7]), W4=col['N6|F0'], W2=col['S|F0'] - col['N6|F0'], W1=col['S|F0'])
    return rec


def seed_recs(model, cfg):
    out = []
    for seed in SEEDS:
        if model == 'NDPNet':
            out.append(t1_seed(cfg['NDP_ROOT'], seed))
        elif model == 'DenseTNT':
            out.append(t1_seed(cfg['DT_ROOT'], seed))
        elif model == 'AutoBot':
            out.append(ab_seed(cfg['AB_ROOT'], seed))
        else:
            out.append(wf_seed(cfg['WF_ROOT'], seed))
    return out


def canonical(cfg):
    """Canonical window order = NDPNet seed 1 record order; its registered index must increase along it."""
    r = t1_seed(cfg['NDP_ROOT'], SEEDS[0])
    need(all(a < b for a, b in zip(r.index, r.index[1:])), 'record order is not the registered index order')
    return r.ids


def seed_mean(recs, getter):
    use = [r for r in recs if r.gate]
    need(use, 'no passing seed')
    return np.mean(np.stack([getter(r) for r in use]), axis=0), len(use)


def quintiles(proj, w2, n6a, sa, n_all):
    """戊 for one seed: windows with a value (finite, not 0) in five equal-count bins of |projection|."""
    idx = np.array([i for i, p in enumerate(proj) if p is not None and p != 0.0], dtype=np.int64)
    a = np.array([abs(proj[i]) for i in idx])
    order = idx[np.lexsort((idx, a))]
    out = []
    for b in np.array_split(order, 5):
        ab = np.array([abs(proj[i]) for i in b])
        out.append(dict(n=len(b), lo=float(ab.min()), hi=float(ab.max()), w2_mean=float(w2[b].mean()),
                        contrib=float(w2[b].sum() / n_all),
                        n6_rate=None if n6a is None else float(n6a[b].mean()), s_rate=float(sa[b].mean())))
    rest = float(w2[np.setdiff1d(np.arange(len(w2)), idx)].sum() / n_all)
    return out, rest, len(idx)


def rec_part(cfg, out):
    t0 = time.perf_counter()
    canon = canonical(cfg)
    n = len(canon)
    need(n == 5858 or cfg.get('fixture'), 'window count')
    R = {m: [align(r, canon) for r in seed_recs(m, cfg)] for m in MODELS}
    for m, recs in R.items():
        need(all(np.array_equal(r.repl, recs[0].repl) for r in recs), 'replaceable set differs across seeds ' + m)
    print('RECORDS loaded seconds', round(time.perf_counter() - t0, 1), flush=True)
    sink = Sink(out, 'rec')
    common = np.logical_and.reduce([R[m][0].repl for m in MODELS])
    for m in MODELS:
        sink.put(m, 'A_SUPPORT %s all=%d own=%d common=%d gates=%s' % (
            m, n, int(R[m][0].repl.sum()), int(common.sum()), ''.join('1' if r.gate else '0' for r in R[m])))
    print('A_COMMON n=%d' % int(common.sum()), flush=True)
    for i, a in enumerate(MODELS):
        for b in MODELS[i + 1:]:
            print('A_PAIR %s %s both=%d' % (a, b, int((R[a][0].repl & R[b][0].repl).sum())), flush=True)
    M = build_matrix(n)
    dig = matrix_digest(M)
    same = all(r.boot == dig for r in R['NDPNet'])
    print('MATRIX rows=%d n=%d sha256=%s equal_to_ndpnet_records=%s' % (M.shape[0], n, dig, 'yes' if same else 'no'),
          flush=True)
    need(cfg.get('fixture') or same, 'registered matrix digest differs')
    cols, names, vals = [], [], {}
    for m in MODELS:
        for q in QTY:
            x, _ = seed_mean(R[m], lambda r: r.v[q])
            vals[m, q] = x
            cols.append(np.where(common, x, np.nan))
            names.append(('A', m, q))
        for j in TEN:
            x, _ = seed_mean(R[m], lambda r: r.tot['S|F0'] - r.tot[j])
            vals[m, 'D', j] = x
            cols.append(x)
            names.append(('D', m, j))
    t1 = time.perf_counter()
    Tb = draw_means(M, np.column_stack(cols))
    del M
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
        r = ding(T, Tb[:, [pos['D', m, j] for j in TEN]])
        for j, t, b, s in zip(TEN, T, r['bands'], r['sd']):
            sink.put(m, 'D_COL %s S-%s point=%s sim95=%s,%s sd=%s' % (m, arm_name(j), fmt(t), fmt(b[0]), fmt(b[1]),
                                                                    fmt(s)))
        mb = r['minband']
        sink.put(m, 'D_MIN %s arm=%s point=%s A95_of_min=%s q=%s' % (
            m, arm_name(TEN[r['jmin']]), fmt(T[r['jmin']]), 'NA' if mb is None else '%s,%s' % (fmt(mb[0]), fmt(mb[1])),
            fmt(r['q'])))
    m = 'NDPNet'
    per = []
    for seed, r in zip(SEEDS, R[m]):
        if not r.gate:
            continue
        bins, rest, nv = quintiles(r.proj, r.v['W2'], r.n6_act, r.s_act, n)
        per.append(bins)
        total = sum(b['contrib'] for b in bins) + rest
        ok = abs(total - r.v['W2'].mean()) <= 1e-9 * max(1.0, abs(r.v['W2'].mean()))
        nz = sum(1 for p in r.proj if p == 0.0)
        sink.put(m, 'E_CHECK %s %s valued=%d finite_zero=%d contributions_sum_to_W2_mean=%s off_support=%s' % (
            m, seed, nv, nz, 'yes' if ok else 'no', fmt(rest)))
        need(ok, 'E contributions')
        for i, b in enumerate(bins):
            sink.put(m, 'E_BIN %s %s q%d n=%d absproj=%s,%s W2_mean=%s W2_contrib=%s N6_rate=%s S_rate=%s' % (
                m, seed, i + 1, b['n'], fmt(b['lo']), fmt(b['hi']), fmt(b['w2_mean']), fmt(b['contrib']),
                fmt(b['n6_rate']), fmt(b['s_rate'])))
    for i in range(5):
        g = lambda k: None if any(p[i][k] is None for p in per) else float(np.mean([p[i][k] for p in per]))
        sink.put(m, 'E_MEAN %s q%d seeds=%d n=%s W2_mean=%s W2_contrib=%s N6_rate=%s S_rate=%s' % (
            m, i + 1, len(per), fmt(g('n')), fmt(g('w2_mean')), fmt(g('contrib')), fmt(g('n6_rate')),
            fmt(g('s_rate'))))
    sink.close()
    return 0


# ------------------------------------------------------------------------------------------------ per window (乙, 丙)
def dist_to(P, a):
    return 1000.0 * np.sqrt(((P - P[a]) ** 2).sum(axis=-1)).mean(axis=-1)


def greedy(P):
    """Reps (indices) and the radius after each added rep, up to MAXK reps; zero steps counted."""
    A = len(P)
    d = dist_to(P, 0)
    rep = np.zeros(A, dtype=bool)
    rep[0] = True
    reps, rad, zeros = [0], [float(d.max())], 0
    while len(reps) < min(A, MAXK):
        sel = np.where(rep, -1.0, d)
        j = int(np.argmax(sel))
        if sel[j] == 0.0:
            zeros += 1
        reps.append(j)
        rep[j] = True
        d = np.minimum(d, dist_to(P, j))
        rad.append(float(d.max()))
    return reps, rad, zeros


def radius_at(rad, A, k):
    return 0.0 if k >= A else rad[k - 1]


def window_b(P, e, kinds):
    """乙 for one window and seed: P (A, 30, 2) Top-1 in metres, e (A,) stored Top-1 ADE in mm."""
    A = len(P)
    need(kinds[0] == 'S0', 'S0 first')
    reps, rad, zeros = greedy(P)
    g = float(e[0]) - np.asarray(e, dtype=np.float64)
    g[0] = 0.0
    R = np.array([k == 'R' for k in kinds])
    ub_full = max(0.0, float(g.max()))
    ub_r = max(0.0, float(g[R].max())) if R.any() else 0.0
    radii = [radius_at(rad, A, k) for k in KS]
    ubrep, viol, excess = [], 0, -math.inf
    for k, r in zip(KS, radii):
        u = max(0.0, float(g[reps[:k]].max()))
        ubrep.append(u)
        x = max(-(ub_full - u), (ub_full - u) - r)
        excess = max(excess, x)
        if x > BOUND_TOL:
            viol += 1
    full = [radius_at(rad, A, k) for k in range(1, MAXK + 1)]
    kneed = [next((k for k, r in enumerate(full, 1) if r <= t), MAXK + 1) for t in THR]
    d0 = dist_to(P, 0)
    big = d0 >= TIGHT_MIN_MM
    tight = float((np.abs(g[big]) / d0[big]).max()) if big.any() else math.nan
    return dict(A=A, radii=radii, kneed=kneed, zeros=zeros, ub_full=ub_full, ub_r=ub_r, ubrep=ubrep, viol=viol,
                excess=excess, tight=tight)


PAIRS = [(s, t) for s in range(3) for t in range(3) if s != t]


def window_c(Ps, es, kinds):
    """丙 for one window with the same keys in all three seeds: (common, separate, {(s, t): (id, dp, pa, H_t)})."""
    R = np.flatnonzero(np.array([k == 'R' for k in kinds]))
    gs = []
    for e in es:
        g = float(e[0]) - np.asarray(e, dtype=np.float64)
        g[0] = 0.0
        gs.append(g)
    if len(R) == 0:
        return 0.0, 0.0, {p: (0.0, 0.0, 0.0, 0.0) for p in PAIRS}
    menu = np.concatenate(([0], R))
    H = [max(0.0, float(g[R].max())) for g in gs]
    win = []
    for g in gs:
        b = int(R[np.argmax(g[R])])
        win.append(b if g[b] > 0 else None)
    common = max(0.0, float(np.mean(np.stack([g[menu] for g in gs]), axis=0).max()))
    separate = float(np.mean(H))
    pairs = {}
    for s, t in PAIRS:
        a = win[s]
        if a is None:
            pairs[s, t] = (0.0, 0.0, 0.0, H[t])
            continue
        Ps_, Pt = Ps[s], Ps[t]
        dsrc = Ps_[a] - Ps_[0]
        dd = 1000.0 * np.sqrt((((Pt[R] - Pt[0]) - dsrc) ** 2).sum(-1)).mean(-1)
        dp = 1000.0 * np.sqrt(((Pt[R] - Ps_[a]) ** 2).sum(-1)).mean(-1)
        bd, bp = int(R[int(np.argmin(dd))]), int(R[int(np.argmin(dp))])
        pairs[s, t] = (float(gs[t][a]), float(gs[t][bd]), float(gs[t][bp]), H[t])
    return common, separate, pairs


def row_header():
    h = ['z', 'repl', 'valid']
    for i in range(3):
        h += ['A%d' % i] + ['r%d_%d' % (i, k) for k in KS] + ['kn%d_%g' % (i, t) for t in THR]
        h += ['zero%d' % i, 'ubf%d' % i, 'ubr%d' % i] + ['ubp%d_%d' % (i, k) for k in KS]
        h += ['viol%d' % i, 'exc%d' % i, 'tight%d' % i]
    h += ['common', 'separate']
    for s, t in PAIRS:
        h += ['id%d%d' % (s, t), 'dp%d%d' % (s, t), 'pa%d%d' % (s, t), 'Ht%d%d' % (s, t)]
    return h


def row_values(z, repl, valid, bs, c):
    v = [z, int(repl), int(valid)]
    for b in bs:
        v += [b['A']] + b['radii'] + b['kneed'] + [b['zeros'], b['ub_full'], b['ub_r']] + b['ubrep']
        v += [b['viol'], b['excess'], b['tight']]
    if c is None:
        v += [None] * (2 + 4 * len(PAIRS))
    else:
        v += [c[0], c[1]]
        for p in PAIRS:
            v += list(c[2][p])
    return [fmt(x) for x in v]


# ------------------------------------------------------------------------------------------------ ledger readers
def t1_reader(model, seed, cfg, canon, mine):
    """Yields (z, kinds, keys, P, e, H_record) for z in mine in canonical order (actions.jsonl in canonical order)."""
    if cfg['T1_CODE'] not in sys.path:
        sys.path.insert(0, cfg['T1_CODE'])
    import r9_input as A
    if getattr(t1_reader, 'menu', None) is None:
        t1_reader.menu = A.roster(A.H / 'inputs/windows.jsonl', A.H / 'inputs/indexes/cache/WINDOWS.jsonl',
                                  A.H / 'k31_a.jsonl', True)[0]
    menu = t1_reader.menu
    need(set(menu) == set(canon), 'T1 roster set')
    st, pin = A.real_stream(model, int(seed))
    root = cfg['NDP_ROOT'] if model == 'NDPNet' else cfg['DT_ROOT']
    with open(os.path.join(root, 'restricted', seed, 'actions.jsonl'), 'rb') as f:
        for z, line in enumerate(f):
            if z not in mine:
                continue
            d = json.loads(line)
            need(d['id'] == canon[z], 'T1 window order')
            m = menu[d['id']]
            amap = {tuple(a): float(v) for a, v in zip(d['actions'], d['action_ade'])}
            keep = [x for x in st.window(m) if x[0][0] != 'O']
            keys = [tuple(x[0]) for x in keep]
            need(len(keys) == sum(1 for a in d['actions'] if a[0] != 'O') and all(k in amap for k in keys),
                 'T1 ledger keys against actions.jsonl')
            P = np.stack([np.asarray(x[1], dtype=np.float64)[x[3]] for x in keep])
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
    rows = {r['scenario_id']: r for r in json.loads(read_checked(os.path.join(d, 'INDEX.json'), c['index'], 'AB index'))}
    raw = read_checked(os.path.join(d, 'ACTION_IDENTITIES.jsonl'), c['identities'], 'AB identities')
    ident = {}
    for line in raw.decode('utf-8').splitlines():
        if line.strip():
            x = json.loads(line)
            need(x['scenario_id'] not in ident, 'AB identity repeated')
            ident[x['scenario_id']] = x
    need(set(rows) == set(ident) == set(canon), 'AB ledger window set')
    _, pw, _, ps = ab_files(cfg['AB_ROOT'], seed)
    with np.load(ps, allow_pickle=False) as z:
        top1_ade, offsets = z['top1_ade'].astype(np.float64), z['offsets'].astype(np.int64)
        wids = json.loads(bytes(z['window_ids_json']).decode('utf-8'))
    need(len(offsets) == len(wids) + 1 and set(wids) == set(canon), 'AB store windows')
    spos = {w: i for i, w in enumerate(wids)}
    with open(pw, encoding='utf-8', newline='') as f:
        Hrec = {r['window_id']: float(r['H_top1']) for r in csv.DictReader(f)}
    kmap = {0: 'S0', 1: 'D', 2: 'R'}
    for zi in sorted(mine):
        w = canon[zi]
        r, x = rows[w], ident[w]
        p = os.path.normpath(os.path.join(d, r['file']))
        need(p.startswith(d + os.sep) and '..' not in r['file'], 'AB shard path')
        b = read_checked(p, r['sha256'], 'AB shard')
        with np.load(io.BytesIO(b), allow_pickle=False) as q:
            a = {k: q[k] for k in ('traj', 'probs', 'top1', 'a_type', 'o_slot', 'i_index')}
        A = len(x['action_ids'])
        need(a['traj'].shape == (A, 6, 30, 2) and a['probs'].shape == (A, 6) and a['top1'].shape == (A,), 'AB shapes')
        need(np.array_equal(a['top1'].astype(np.int64), np.argmax(a['probs'], axis=1)), 'AB top1 first maximum')
        acts = [tuple(int(v) for v in t) for t in zip(a['a_type'], a['o_slot'], a['i_index'])]
        need(acts == [tuple(v) for v in x['action_ids']], 'AB actions against identities')
        i0 = spos[w]
        e = top1_ade[offsets[i0]:offsets[i0 + 1]]
        need(len(e) == A, 'AB store length')
        sl, ca = x['slot_ids'], x['candidate_ids']
        keys = [(kmap[k], sl[o] if o >= 0 else None, ca[i] if i >= 0 else None) for k, o, i in acts]
        P = a['traj'][np.arange(A), a['top1'].astype(np.int64)].astype(np.float64)
        yield zi, [k[0] for k in keys], keys, P, e, Hrec[w]


def wf_expected(slots, outs):
    """readers39/native.py menu() order as (kind, outgoing object, incoming object)."""
    ids = [k for k in slots if k is not None]
    m = len(ids) - 1
    need(list(slots) == ids + [None] * (len(slots) - 1 - m) and (m == 31 or not outs), 'WF slots')
    return [('S0', None, None)] + [('D', ids[i], None) for i in range(1, m + 1)] + [
        ('R', ids[i], k) for i in range(1, m + 1) for k in outs]


def wf_reader(seed, cfg, canon, mine):
    F = json.loads(read_checked(cfg['WF_F'], cfg['WF_F_PIN'], 'WF F.json'))
    f = F[seed]
    d = cfg['WF_LEDGERS'][seed]
    need(os.path.normpath(os.path.join(f['path'], 'ledger')) == os.path.normpath(d), 'WF ledger path')
    index = json.loads(read_checked(os.path.join(d, 'INDEX.json'), f['header']['ledger/INDEX.json'], 'WF index'))
    header = json.loads(read_checked(os.path.join(d, 'HEADER.json'), index['header_sha256'], 'WF header'))
    need(index['header_sha256'] == f['header']['ledger/HEADER.json'], 'WF header digest against F.json')
    need(cfg.get('fixture') or (header['schema'] == 'cl787-ledger-v1' and header['store'] == 'full'
                                and header['K'] == 31 and header['slots'] == 32), 'WF header schema')
    need(sorted(r['vehicle_day'] for r in index['windows']) == sorted(canon), 'WF ledger window set')
    keep = {canon[z] for z in mine}
    by = {r['vehicle_day']: r for r in index['windows'] if r['vehicle_day'] in keep}
    del index
    z = wf_reduced(cfg['WF_ROOT'], seed)
    rpos = {x[0]: i for i, x in enumerate(z[11])}
    need(set(rpos) == set(canon) and len(z[9]) == len(canon), 'WF REDUCED windows')
    red = {zi: (z[9][rpos[canon[zi]]], z[11][rpos[canon[zi]]]) for zi in mine}
    del z
    for zi in sorted(mine):
        r = by[canon[zi]]
        (slots, outs, J, _pw, _mn, _mode), b7 = red[zi]
        b = read_checked(os.path.join(d, r['window_id'] + '.npz'), r['shard_sha256'], 'WF shard')
        with np.load(io.BytesIO(b), allow_pickle=False) as q:
            t, p, top = q['trajectory'], q['probability'], q['top1']
        A = len(r['actions'])
        need(t.shape == (A, 6, 60, 5) and p.shape == (A, 6) and top.shape == (A,), 'WF shapes')
        need(np.array_equal(top.astype(np.int64), np.argmax(p, axis=1)), 'WF top1 first maximum')
        keys = [(x['kind'], x['object_id'], x['candidate_id']) for x in r['actions']]
        need(keys == wf_expected(slots, outs), 'WF ledger actions against the REDUCED menu')
        need(len(J) == A and abs(float(J[0]) - float(b7[2])) <= 1e-9 * max(1.0, abs(float(b7[2]))), 'WF J')
        P = t[np.arange(A), top.astype(np.int64), :30, :2].astype(np.float64)
        yield zi, [k[0] for k in keys], keys, P, np.asarray(J, dtype=np.float64), float(b7[3])


def led_part(model, out, k, K, cfg):
    canon = canonical(cfg)
    recs = [align(r, canon) for r in seed_recs(model, cfg)]
    gates = [r.gate for r in recs]
    repl = recs[0].repl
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
            need(len({it[0] for it in items}) == 1, 'seed readers out of step')
            z = items[0][0]
            bs = []
            for _, kinds, keys, P, e, H in items:
                b = window_b(P, e, kinds)
                if abs(b['ub_r'] - H) > 1e-6 * max(1.0, abs(H)):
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
def qline(x):
    x = np.asarray(x, dtype=np.float64)
    if len(x) == 0:
        return 'n=0'
    q = np.quantile(x, QS)
    return 'n=%d mean=%s %s' % (len(x), fmt(x.mean()), ' '.join('q%02d=%s' % (int(a * 100), fmt(b)) for a, b in zip(QS, q)))


def merge_part(model, out, K):
    od = os.path.join(out, model.lower())
    rows = []
    for k in range(K):
        with open(os.path.join(od, 'chunk_%d_of_%d.tsv' % (k, K)), encoding='utf-8') as f:
            rows += list(csv.DictReader(f, delimiter='\t'))
    rows.sort(key=lambda r: int(r['z']))
    need([int(r['z']) for r in rows] == list(range(len(rows))), 'merge window set')
    num = lambda r, c: float(r[c]) if r[c] != 'NA' else math.nan
    sink = Sink(out, 'merge_' + model.lower())
    repl = np.array([r['repl'] == '1' for r in rows])
    viol = sum(int(num(r, 'viol%d' % j)) for r in rows for j in range(3))
    exc = max(num(r, 'exc%d' % j) for r in rows for j in range(3))
    tight = np.array([num(r, 'tight%d' % j) for r in rows for j in range(3)])
    tight = tight[np.isfinite(tight)]
    tmax = float(tight.max()) if len(tight) else math.nan
    unit_ok = len(tight) > 0 and 0.5 <= tmax <= 1.0 + 1e-3
    sink.put(model, 'B_CHECK %s bound_violations=%d largest_excess_mm=%s unit_ratio_max=%s unit_ratio_q50=%s unit=%s' % (
        model, viol, fmt(exc), fmt(tmax), fmt(np.median(tight) if len(tight) else None), 'ok' if unit_ok else 'FAIL'))
    for sup, mask in (('all', np.ones(len(rows), bool)), ('repl', repl)):
        sel = [r for r, m in zip(rows, mask) if m]
        for i, seed in list(enumerate(SEEDS)) + [(None, 'pooled')]:
            idx = range(3) if i is None else (i,)
            tag = '%s %s %s' % (model, sup, seed)
            for k in KS:
                sink.put(model, 'B_RAD %s k=%d %s' % (tag, k, qline([num(r, 'r%d_%d' % (j, k)) for r in sel for j in idx])))
            for t in THR:
                x = np.array([num(r, 'kn%d_%g' % (j, t)) for r in sel for j in idx])
                sink.put(model, 'B_KNEED %s thr=%g over256=%d %s' % (tag, t, int((x > MAXK).sum()), qline(x[x <= MAXK])))
            zw = sum(1 for r in sel for j in idx if num(r, 'zero%d' % j) > 0)
            zs = int(sum(num(r, 'zero%d' % j) for r in sel for j in idx))
            sink.put(model, 'B_ZERO %s windows_with_zero_step=%d zero_steps=%d of=%d' % (tag, zw, zs, len(sel) * len(idx)))
            ubf = float(np.mean([num(r, 'ubf%d' % j) for r in sel for j in idx]))
            ubr = float(np.mean([num(r, 'ubr%d' % j) for r in sel for j in idx]))
            for k in KS:
                u = float(np.mean([num(r, 'ubp%d_%d' % (j, k)) for r in sel for j in idx]))
                sink.put(model, 'B_UB %s k=%d ub_rep_mean=%s ub_full_mean=%s ratio=%s ub_R_mean=%s' % (
                    tag, k, fmt(u), fmt(ubf), fmt(u / ubf if ubf else None), fmt(ubr)))
    val = [r for r in rows if r['valid'] == '1']
    sink.put(model, 'C_WINDOWS %s valid=%d of=%d valid_repl=%d' % (model, len(val), len(rows),
                                                                  sum(1 for r in val if r['repl'] == '1')))
    bad = 0
    if val:
        cm = float(np.mean([num(r, 'common') for r in val]))
        sp = float(np.mean([num(r, 'separate') for r in val]))
        bad = sum(1 for r in val if num(r, 'common') > num(r, 'separate') + 1e-9)
        sink.put(model, 'C_COMMON %s common_mean=%s separate_mean=%s ratio=%s common_gt_separate=%d' % (
            model, fmt(cm), fmt(sp), fmt(cm / sp if sp else None), bad))
        acc = {'id': [], 'dp': [], 'pa': []}
        for s, t in PAIRS:
            ht = float(np.mean([num(r, 'Ht%d%d' % (s, t)) for r in val]))
            parts = []
            for key in ('id', 'dp', 'pa'):
                g = float(np.mean([num(r, '%s%d%d' % (key, s, t)) for r in val]))
                ratio = g / ht if ht else None
                acc[key].append(ratio)
                parts.append('%s_mean=%s %s_ratio=%s' % (key, fmt(g), key, fmt(ratio)))
            sink.put(model, 'C_PAIR %s %s->%s H_t_mean=%s %s' % (model, SEEDS[s][-2:], SEEDS[t][-2:], fmt(ht), ' '.join(parts)))
        avg = lambda v: None if any(x is None for x in v) else float(np.mean(v))
        sink.put(model, 'C_AVG %s pairs=6 id_ratio_mean=%s dp_ratio_mean=%s pa_ratio_mean=%s' % (
            model, fmt(avg(acc['id'])), fmt(avg(acc['dp'])), fmt(avg(acc['pa']))))
    sink.close()
    print('MERGE %s windows=%d bound_violations=%d common_gt_separate=%d unit=%s' % (
        model, len(rows), viol, bad, 'ok' if unit_ok else 'FAIL'), flush=True)
    need(viol == 0 and bad == 0, 'merge checks')
    need(unit_ok, 'unit check: errors and distances disagree')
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
        P[1] = P[0] + 0.5 * (P[0] - gt)
        e = 1000.0 * np.sqrt(((P - gt) ** 2).sum(-1)).mean(-1)
        kinds = ['S0'] + ['D'] * (A - 1 - nR) + ['R'] * nR
        return P, e, kinds
    P, e, kinds = window(7, 4)
    b = window_b(P, e, kinds)
    res.append(('B1 distinct menu: no zero step, no violation, radius_1 = max displacement, unit ratio 1',
                b['zeros'] == 0 and b['viol'] == 0 and abs(b['radii'][0] - dist_to(P, 0).max()) < 1e-12
                and abs(b['tight'] - 1.0) < 1e-9, (b['zeros'], b['tight'])))
    P2, e2, k2 = window(8, 5, dup=(3, 7))
    b2 = window_b(P2, e2, k2)
    res.append(('B2 must fail: a copied action gives a zero farthest distance that is counted', b2['zeros'] == 1,
                b2['zeros']))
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
    b5 = window_b(P, e / 1000.0, kinds)
    res.append(('B5 must fail: errors in metres give a unit ratio far below 0.5', b5['tight'] < 0.01, b5['tight']))
    Pc, ec, kc = window(12, 9)
    c = window_c([Pc] * 3, [ec] * 3, kc)
    ok = all(abs(c[2][p][0] - c[2][p][3]) < 1e-12 and abs(c[2][p][1] - c[2][p][3]) < 1e-12
             and abs(c[2][p][2] - c[2][p][3]) < 1e-12 for p in PAIRS)
    res.append(('C1 must-fail case of the note: three identical seeds give transport ratio 1 and common = separate',
                ok and abs(c[0] - c[1]) < 1e-12 and c[1] > 0, (c[0], c[1])))
    Pd, ed, kd = window(12, 9)
    c2 = window_c([Pc, Pc, Pd], [ec, ec, ed], kc)
    res.append(('C2 two identical seeds: identity transport between them equals the target bound',
                abs(c2[2][0, 1][0] - c2[2][0, 1][3]) < 1e-12 and c2[0] <= c2[1] + 1e-12, c2[2][0, 1]))
    Pe, ee, ke = window(12, 9)
    c3 = window_c([Pc, Pd, Pe], [ec, ed, ee], kc)
    res.append(('C3 common optimum <= separate on unrelated seeds', c3[0] <= c3[1] + 1e-12, (c3[0], c3[1])))
    n = 9
    M = build_matrix(n)
    S = rng.normal(size=n)
    cols = rng.normal(size=(n, 10))
    cols[:, 3] = S
    X = S[:, None] - cols
    T = X.mean(axis=0)
    r = ding(T, draw_means(M, X))
    res.append(('D1 must-fail case of the note: S equal to one correction gives that column point 0 and band 0,0',
                T[3] == 0.0 and r['bands'][3] == [0.0, 0.0], (T[3], r['bands'][3])))
    fresh = np.random.Generator(np.random.PCG64(MATRIX_SEED)).integers(0, n, size=(PREFIX_ROWS, n))
    res.append(('D2 matrix prefix equals a fresh generator; another seed gives another digest',
                np.array_equal(M[:PREFIX_ROWS], fresh) and matrix_digest(build_matrix(n, MATRIX_SEED + 1)) !=
                matrix_digest(M), M.shape))
    Tb = draw_means(M, X)
    direct = np.array([X[M[i]].mean(axis=0) for i in range(50)])
    res.append(('D3 draw means equal the direct resample means', np.allclose(Tb[:50], direct, rtol=0, atol=1e-12),
                float(np.abs(Tb[:50] - direct).max())))
    res.append(('D4 simultaneous bands contain the points and q is at least 1',
                all(bb[0] <= t <= bb[1] for bb, t in zip(r['bands'], T)) and r['q'] >= 1.0, r['q']))
    x = np.where(rng.random(n) < 0.5, X[:, 0], np.nan)
    tb = draw_means(M, x)[:, 0]
    direct = np.array([np.nanmean(x[M[i]]) if np.isfinite(x[M[i]]).any() else np.nan for i in range(50)])
    res.append(('D5 support by NaN equals the resample mean over the support',
                np.allclose(tb[:50], direct, equal_nan=True), float(np.nanmax(np.abs(tb[:50] - direct)))))
    proj = [None if i % 3 == 0 else (0.0 if i % 7 == 0 else float(rng.normal())) for i in range(40)]
    w2 = np.where([p is None for p in proj], 0.0, rng.normal(size=40))
    bins, rest, nv = quintiles(proj, w2, rng.random(40) < .5, rng.random(40) < .5, 40)
    tot = sum(bb['contrib'] for bb in bins) + rest
    res.append(('E1 contributions sum to the W2 mean; zero projections are off the support',
                abs(tot - w2.mean()) < 1e-12 and nv == sum(1 for p in proj if p is not None and p != 0.0)
                and sum(bb['n'] for bb in bins) == nv, (tot, nv)))
    tot2 = sum(bb['contrib'] for bb in bins[1:]) + rest
    res.append(('E2 must fail: dropping a bin breaks the sum', abs(tot2 - w2.mean()) > 1e-12, tot2))
    return res


# ------------------------------------------------------------------------------------------------ guard and main
def guard(out, cfg):
    sep = os.sep
    pre = [os.path.abspath(out) + sep] + [os.path.abspath(p) + sep for p in {sys.prefix, sys.base_prefix, sys.exec_prefix}]
    pre += [sep + 'proc' + sep, sep + 'dev' + sep, sep + 'sys' + sep]
    pre += [os.path.abspath(cfg['T1_CODE']) + sep]
    pre += [os.path.abspath(os.path.join(cfg['T1_STREAMS'], x)) + sep for x in ('ndpnet', 'densetnt')]
    pre += [os.path.abspath(c['dir']) + sep for c in cfg['AUTOBOT'].values()]
    pre += [os.path.abspath(d) + sep for d in cfg['WF_LEDGERS'].values()]
    files = {os.path.abspath(cfg['WF_F'])}
    files |= {os.path.abspath(os.path.join(cfg['T1_INPUTS'], p)) for p in (
        'inputs/windows.jsonl', 'inputs/indexes/cache/WINDOWS.jsonl', 'k31_a.jsonl')}
    for root in (cfg['NDP_ROOT'], cfg['DT_ROOT']):
        for s in SEEDS:
            files |= {os.path.abspath(os.path.join(root, 'restricted', s, x)) for x in ('actions.jsonl', 'seed.json')}
    for s in SEEDS:
        files |= {os.path.abspath(p) for p in ab_files(cfg['AB_ROOT'], s)}
        files.add(os.path.abspath(wf_path(cfg['WF_ROOT'], s)))
    pre = tuple(pre)
    opened = set()

    def hook(event, args):
        if event != 'open' or not args or isinstance(args[0], int):
            return
        ap = os.path.abspath(os.fsdecode(args[0]))
        if any(w in ap.lower() for w in TRUTH_WORDS):
            raise PermissionError('guard refused a truth-word path')
        if ap in files or ap.startswith(pre):
            opened.add(ap)
            return
        raise PermissionError('guard refused an open')
    sys.addaudithook(hook)
    return opened


def main(argv):
    with open(os.path.abspath(__file__), 'rb') as f:
        me = sha_bytes(f.read())
    print('PROGRAM', os.path.basename(__file__), me, 'numpy', np.__version__, 'python', sys.version.split()[0], flush=True)
    res = selftest()
    for name, ok, info in res:
        print('SELFTEST', 'PASS' if ok else 'FAIL', name, '' if ok else repr(info)[:160], flush=True)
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
    need(os.path.isdir(out), 'out folder')
    opened = guard(out, cfg)
    probes = ('/mnt/evo/thsxw/womd_eval/__probe_truth_not_named__', '/home/thsxw/__deep_probe_not_named__',
              os.path.join(cfg['NDP_ROOT'], 'restricted', SEEDS[0], '__probe_not_named__'))
    for probe in probes:
        try:
            open(probe, 'rb')
            print('STOP probe accepted')
            return 6
        except PermissionError:
            print('PROBE refused', flush=True)
        except OSError as e:
            print('STOP probe reached the file system', type(e).__name__)
            return 6
    if argv[0] == 'rec':
        rc = rec_part(cfg, out)
    elif argv[0] == 'led':
        need(argv[1] in MODELS, 'model')
        rc = led_part(argv[1], out, int(argv[3]), int(argv[4]), cfg)
    elif argv[0] == 'merge':
        need(argv[1] in MODELS, 'model')
        rc = merge_part(argv[1], out, int(argv[3]))
    else:
        print('STOP mode')
        return 2
    print('OPEN_CHECK opened=%d truth_word_paths=%d' % (
        len(opened), sum(1 for p in opened if any(w in p.lower() for w in TRUTH_WORDS))), flush=True)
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
