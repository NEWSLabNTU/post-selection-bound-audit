"""Independent stand-in references (no import of the production package `womdr`).

Recomputes, from the synthetic cohort inputs (truth, ledgers, cache, stage-0 rows, tables) and the reader's written
outputs, the quantities needed by the comparison classes Receipts/Scalar, Fit/Annotations, Pair, Draws, Placebo/Profile and
Arms (C-train). Own arithmetic throughout (fsum ADE, own additive fit, own tie rules, own bincount draws).
"""
import csv
import hashlib
import json
import math
import os

import numpy as np

T = np.arange(1, 31, dtype=float) / 10


def rd_csv(p):
    with open(p, newline='', encoding='utf-8') as f:
        return list(csv.DictReader(f))


def ade(traj, gt):
    d = np.sqrt(((np.asarray(traj, float)[:30, :2] - np.asarray(gt, float)[:30, :2]) ** 2).sum(axis=1))
    return 1000.0 * math.fsum(d.tolist()) / 30


def top1(probs):
    p = np.asarray(probs, dtype=np.float64)
    return int(np.flatnonzero(p == p.max())[0])


def score_actions(traj, probs, gt):
    """Top-1 ADE per action (A,) and the per-mode ADEs."""
    J, PM = [], []
    for a in range(len(probs)):
        pm = [ade(traj[a][m], gt) for m in range(6)]
        PM.append(pm)
        J.append(pm[top1(probs[a])])
    return np.array(J), np.array(PM)


class Cohort:
    def __init__(self, cfg):
        self.cfg = cfg
        z = np.load(cfg['standin_truth'][0])
        self.truth = {str(w): (z['valid'][i], z['gt'][i], bool(z['has_gt'][i])) for i, w in enumerate(z['ids'])}
        self.ann = {str(w): set(json.loads(str(s))) for w, s in zip(z['ann_ids'], z['ann_selected'])}
        with open(os.path.join(cfg['cache']['dir'], 'WINDOWS.jsonl'), encoding='utf-8') as f:
            self.cache_rows = sorted((json.loads(x) for x in f), key=lambda r: r['superset_index'])
        with open(os.path.join(cfg['formal_root'], cfg['stage0'][0]), encoding='utf-8') as f:
            self.stage0 = {r['scenario_id']: r for r in (json.loads(x) for x in f)}
        with open(os.path.join(cfg['formal_root'], cfg['excluded'][0]), encoding='utf-8') as f:
            self.excl = [json.loads(x) for x in f if x.strip()]
        self.meta = {}
        for r in self.cache_rows:
            with open(os.path.join(cfg['cache']['dir'], r['meta_file']), encoding='utf-8') as f:
                self.meta[r['scenario_id']] = json.load(f)

    def eligibility(self):
        cached = [r['scenario_id'] for r in self.cache_rows]
        nf = [e['scenario_id'] for e in self.excl]
        C = sum(1 for w in cached if self.truth[w][0].all())
        F = sum(1 for w in nf if self.truth[w][0].all())
        final = [w for w in cached if self.truth[w][0].all()]
        return {'C': C, 'F': F, 'cap': (C + F) // 100, 'n': len(final)}, final

    def ledger(self, seed, sid, kind='original', eps=None):
        if kind == 'original':
            d = self.cfg['ledgers'][str(seed)]['dir']
            with open(os.path.join(d, 'INDEX.json'), encoding='utf-8') as f:
                idx = {r['scenario_id']: r for r in json.load(f)}
            with np.load(os.path.join(d, idx[sid]['file'])) as z:
                return {k: z[k] for k in z.files}
        return self.noise(seed, 'N2', eps, sid)

    def noise(self, seed, method, a, sid):
        """Own reader of the synthetic CL308 package: the seed manifest's shard line for (method, a, scene); None when the
        window has no rows."""
        man = getattr(self, '_man', {})
        if seed not in man:
            # supplement 04: the seed's seal sits in its wave's gates directory; the wave names the data directory
            gates = os.path.dirname(self.cfg['noise_gates'][str(seed)]['positive_seal'][0])
            wave = [w for w in self.cfg['noise']['waves'] if os.path.realpath(w['gates_dir']) == os.path.realpath(gates)][0]
            p = os.path.join(gates, 'SEED_MANIFEST_%d.jsonl' % seed)
            with open(p, encoding='utf-8') as f:
                rows = [json.loads(x) for x in f if x.strip()]
            man[seed] = (wave['data_dir'], {(r['method'], int(r['a']), r['scenario_id']): r for r in rows
                                            if r['kind'] == 'shard'})
            self._man = man
        data, lines = man[seed]
        line = lines.get((method, int(a), sid))
        if line is None:
            return None
        with np.load(os.path.join(data, line['path'])) as z:
            return {k: z[k] for k in z.files}

    def history(self, sid):
        r = [x for x in self.cache_rows if x['scenario_id'] == sid][0]
        with np.load(os.path.join(self.cfg['cache']['dir'], r['npz_file'])) as z:
            return z['s0_obj_trajs'][0, :, :2].astype(np.float64), z['s0_obj_trajs_mask'][0].astype(bool)


def cv_ade(hist, mask, gt):
    """Consecutive-pair CV (reference predictor contract): latest j with frames j-1, j valid; v = (p_j - p_{j-1}) / 0.1."""
    for j in range(20, 0, -1):
        if mask[j] and mask[j - 1]:
            v = (hist[j] - hist[j - 1]) / 0.1
            cv = hist[20][None, :] + v[None, :] * T[:, None]
            return ade(cv, gt)
    return None


def scene_oracles(J, a_type, o_slot, i_index, cand_ids, L):
    D = J[0] - J
    sw = np.flatnonzero(a_type == 2)
    de = np.flatnonzero(a_type == 1)
    H = max(0.0, float(D[sw].max())) if len(sw) else 0.0
    Hdel = (max(0.0, float(D[de].max())) if len(de) else 0.0) if L >= 1 else 0.0
    best = None
    if len(sw) and D[sw].max() > 0:
        m = D[sw].max()
        tied = [j for j in sw if D[j] == m]
        best = min(tied, key=lambda j: (int(o_slot[j]), cand_ids[int(i_index[j])].encode('utf-8')))
    return D, H, Hdel, best


# ------------------------------------------------------------------------------------------------ additive fit (own)
def add_fit(Dg):
    mu = float(Dg.mean())
    rm, cm = Dg.mean(axis=1), Dg.mean(axis=0)
    Dh = rm[:, None] + cm[None, :] - mu
    sst = float(((Dg - mu) ** 2).sum())
    sse = float(((Dg - Dh) ** 2).sum())
    return {'R2': (1 - sse / sst) if sst > 0 else None, 'alpha': rm - mu, 'beta': cm - mu, 'sse': sse}


def holdout_r2(Dg, k):
    K, L = Dg.shape
    rng = np.random.Generator(np.random.PCG64(np.random.SeedSequence([20261114, 197, k])))
    n = max(1, int(np.floor(.2 * K * L)))
    allc = np.arange(K * L)
    for _ in range(100):
        held = rng.choice(K * L, n, replace=False)
        train = np.setdiff1d(allc, held)
        if len(np.unique(train // L)) == K and len(np.unique(train % L)) == L:
            break
    else:
        return 'unavailable'
    X = np.zeros((K * L, 1 + K + L))
    X[:, 0] = 1
    X[allc, 1 + allc // L] = 1
    X[allc, 1 + K + allc % L] = 1
    coef = np.linalg.lstsq(X[train], Dg.ravel()[train], rcond=None)[0]
    pred = X @ coef
    t = Dg.ravel()[held]
    sst = float(((t - t.mean()) ** 2).sum())
    return None if sst == 0 else 1 - float(((t - pred[held]) ** 2).sum()) / sst


def u_alignment(Dg, k):
    if Dg.shape[1] < 32:
        return None
    colmax = Dg.max(axis=0)
    rng = np.random.Generator(np.random.PCG64(np.random.SeedSequence([20261114, 155, k, 32])))
    mx = np.array([colmax[rng.choice(Dg.shape[1], 32, replace=False)].max() for _ in range(100)])
    return {'raw_U32': math.fsum(mx.tolist()) / 100, 'abstain_U32': float(np.maximum(mx, 0).mean()),
            'raw_U1': math.fsum(colmax.tolist()) / len(colmax), 'abstain_U1': float(np.maximum(colmax, 0).mean()),
            'raw_Uall': float(colmax.max())}


def pair_prob(effect, selected, side, absolute=False):
    e = np.abs(effect) if absolute else np.asarray(effect)
    pos, neg = np.flatnonzero(selected), np.flatnonzero(~selected)
    if not len(pos) or not len(neg):
        return None
    diff = e[pos, None] - e[neg][None, :]
    if side == 'out' and not absolute:
        diff = -diff
    return float(np.mean((diff > 0) + .5 * (diff == 0)))


# ------------------------------------------------------------------------------------------------ pairs (own)
def spearman(x, y):
    x, y = np.asarray(x, float), np.asarray(y, float)
    if len(x) < 2 or np.all(x == x[0]) or np.all(y == y[0]):
        return None

    def rk(v):
        o = np.argsort(v, kind='mergesort')
        r = np.empty(len(v))
        sv = v[o]
        i = 0
        while i < len(v):
            j = i
            while j + 1 < len(v) and sv[j + 1] == sv[i]:
                j += 1
            r[o[i:j + 1]] = (i + j) / 2.0 + 1
            i = j + 1
        return r
    a, b = rk(x), rk(y)
    a, b = a - a.mean(), b - b.mean()
    return float(np.dot(a, b) / math.sqrt(np.dot(a, a) * np.dot(b, b)))


def matrix_prefix(n):
    rng = np.random.Generator(np.random.PCG64(20261115))
    return rng.integers(0, n, size=(2000, n))


def draw_means(M, x):
    out = np.empty(len(M))
    for b, row in enumerate(M):
        c = np.bincount(row, minlength=len(x)).astype(float)
        out[b] = float(c @ x / c.sum())
    return out


def ctrain_gain(e, v0, cuts, values):
    """Own C-train: layer = number of cuts <= v0; correction only at v0 >= 0.5; gain = 1000 (mean|e| - mean|e - c|)."""
    if v0 < 0.5:
        return 0.0
    layer = int(np.sum(np.asarray(cuts) <= v0))
    c = values[layer]
    return 1000.0 * (np.sqrt((e ** 2).sum(-1)).mean() - np.sqrt(((e - c) ** 2).sum(-1)).mean())


def rot(e, q):
    x, y = e[..., 0], e[..., 1]
    return np.stack([-y, x], axis=-1) if q == 1 else np.stack([y, -x], axis=-1)


def sha_file(p):
    with open(p, 'rb') as f:
        return hashlib.sha256(f.read()).hexdigest()
