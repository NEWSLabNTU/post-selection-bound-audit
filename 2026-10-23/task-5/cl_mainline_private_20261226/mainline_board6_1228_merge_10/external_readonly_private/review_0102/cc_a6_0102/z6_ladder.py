"""A6-6, the ladder (SUPP01 section three): how simple a rank rule already reproduces the pairing of S's pick with the window's gain. 读后补充，非登记终点.
Every level replaces the rank S chose by a draw from a frequency table; the gain of a window is the expectation over its legal ranks. Merged with the registered weights, zero outside the windows where S acts.
Levels: A uniform over the legal ranks | global: frequencies of all S windows, own window included | global_loo, var1, var12: frequencies of the S windows of the same stratum on OTHER vehicle days | R: the rank S chose.
Both bands resample and re-estimate every frequency. A day drawn twice counts twice, and no copy of a window's own day enters its frequency. A level without any other day in a replicate falls back to the level above it."""
import math
import numpy as np
from scipy import sparse
LEVELS = ('A', 'global', 'global_loo', 'var1', 'var12', 'R'); PARENT = {'global_loo': 'A', 'var1': 'global_loo', 'var12': 'var1'}; TAILS = {'98.75%': .00625, '95%': .025}

def thirds(v):
    """Three groups of an ordered variable, equal values never separated; the two cuts belong to the lower group."""
    s = np.sort(v); n = len(s); return tuple(s[math.ceil(k * n / 3) - 1] for k in (1, 2))

def merge(first, second, day, least_windows, least_days):
    """Coarser strata for one system, from window and day counts of the S windows only. A group that is too small joins the smaller of its neighbours; the smallest group goes first. Returns both labels and the list of joins."""
    def join(groups, size, days, tag, log):
        groups = [[g] for g in groups]
        while len(groups) > 1:
            n = [sum(size[g] for g in q) for q in groups]; d = [len(set().union(*(days[g] for g in q))) for q in groups]; weak = [i for i in range(len(groups)) if n[i] < least_windows or d[i] < least_days]
            if not weak: break
            i = min(weak, key=lambda i: (n[i], i)); j = min((j for j in (i - 1, i + 1) if 0 <= j < len(groups)), key=lambda j: (n[j], j)); log.append(f'{tag}{groups[i]} + {groups[j]}'); a, b = sorted((i, j)); groups[a:b + 1] = [groups[a] + groups[b]]
        return groups
    log = []; cnt = lambda m: int(m.sum()); G1 = join(sorted(set(first.tolist())), {g: cnt(first == g) for g in set(first.tolist())}, {g: set(day[first == g].tolist()) for g in set(first.tolist())}, 'var1 ', log); l1 = np.full(len(first), -1); l2 = l1.copy(); k = 0
    for a, q in enumerate(G1):
        m = np.isin(first, q); l1[m] = a; s = sorted(set(second[m].tolist()))
        for p in join(s, {g: cnt(m & (second == g)) for g in s}, {g: set(day[m & (second == g)].tolist()) for g in s}, f'var1 {q}, var2 ', log): l2[m & np.isin(second, p)] = k; k += 1
    return l1, l2, log

class Rungs:
    """One system. x (n, ranks): gain of every rank in the S windows, nan where the rank is not legal; pick: column S chose; gain: registered weight; freq: weight in the frequency table; labels: stratum of every level that uses one."""
    def __init__(self, x, pick, gain, freq, day, labels):
        self.legal = np.isfinite(x); self.x = np.where(self.legal, x, 0.); self.pick, self.gain, self.freq, self.day = pick, gain, freq, day; n, k = x.shape; i = np.arange(n); self.labels = {'global': np.zeros(n, int), 'global_loo': np.zeros(n, int), **labels}
        hot = np.zeros((n, k)); hot[i, pick] = freq; self.hot = hot; kinds, which = np.unique(self.legal, axis=0, return_inverse=True); self.kinds, self.which = kinds.astype(float), which.ravel(); self.own = {}; self.A = self.x.sum(1) / self.legal.sum(1); self.R = self.x[i, pick]; assert self.legal[i, pick].all()
        for l in ('global_loo', *labels):
            lab = self.labels[l]; r, c = np.nonzero((day[:, None] == day[None]) & (lab[:, None] == lab[None])); self.own[l] = [sparse.csr_matrix((freq[c] * v[r, pick[c]], (r, c)), (n, n)) for v in (self.x, self.legal.astype(float))]
    def windows(self, M):
        """M (n, T): how often each S window is in each replicate. Expected gain of every window under every level, and where a level had to fall back."""
        T = M.shape[1]; out = {'A': np.repeat(self.A[:, None], T, 1), 'R': np.repeat(self.R[:, None], T, 1)}; back = {}
        for l, lab in self.labels.items():
            num, den = np.zeros(M.shape), np.zeros(M.shape)
            for s in np.unique(lab): q = lab == s; F = self.hot[q].T @ M[q]; num[q] = self.x[q] @ F; den[q] = (self.kinds @ F)[self.which[q]]
            if l in self.own: whole = den.copy(); num -= self.own[l][0] @ M; den -= self.own[l][1] @ M; empty = den <= 1e-9 * whole
            else: empty = den <= 0
            out[l] = np.where(empty, out[PARENT.get(l, 'A')], num / np.where(empty, 1., den)); back[l] = empty & (M > 0)
        return out, back
    def merged(self, M, total):
        out, back = self.windows(M); g = self.gain[:, None] * M; return {l: (g * out[l]).sum(0) / total for l in LEVELS if l in out}, {l: int(b.sum()) for l, b in back.items()}

def day_counts(signature, bundle):
    """(replicates, days): the registered day bootstrap as counts, days in the order of the signature."""
    row = {}; out = None
    for i, (c, _) in enumerate(signature): row.setdefault(c, []).append(i)
    for c, ix in row.items():
        idx = bundle.indices[c]; out = np.zeros((len(idx), len(signature)), np.int32) if out is None else out; np.add.at(out, (np.arange(len(idx))[:, None], np.array(ix)[idx]), 1)
    return out

def gaps(v):
    """values of the levels -> plus the differences that are read"""
    d = dict(v); d.update({'R-' + l: v['R'] - v[l] for l in LEVELS[:-1] if l in v}); steps = [l for l in ('global_loo', 'var1', 'var12') if l in v]; d.update({f'{b}-{a}': v[b] - v[a] for a, b in zip(steps, steps[1:])}); d['global-A'] = v['global'] - v['A']; return d

def ladder(systems, counts, w, day_of, batch=1000):
    """systems: one Rungs per system with .ix (rows of its windows); counts: {band: (T, N) or (T, days)}. Point and bands per system and for the mean of the systems."""
    res = {}; one = []; pt = []
    for r in systems: v, b = r.merged(np.ones((len(r.ix), 1)), 1.); pt.append({k: float(x[0]) for k, x in gaps(v).items()}); assert not any(b.values()), 'a stratum without another day in the sample itself'
    draws = {}; fell = {}
    for band, C in counts.items():
        per = [[] for _ in systems]; fell[band] = {}
        for t in range(0, len(C), batch):
            c = C[t:t + batch].astype(float); allw = c if c.shape[1] == len(w) else c[:, day_of]; total = allw @ w
            for j, r in enumerate(systems):
                v, b = r.merged(allw[:, r.ix].T, total); per[j].append(gaps(v))
                for l, k in b.items(): fell[band][l] = fell[band].get(l, 0) + k
        draws[band] = [{k: np.concatenate([q[k] for q in p]) for k in p[0]} for p in per]
    names = list(pt[0]); mean = lambda q: {k: sum(x[k] for x in q) / len(q) for k in names}
    for j, (p, *d) in enumerate([(pt[j], *(draws[b][j] for b in draws)) for j in range(len(systems))] + [(mean(pt), *(mean(draws[b]) for b in draws))]):
        res[j] = {k: dict(point=p[k], **{b: {t: [float(np.quantile(q[k], a)), float(np.quantile(q[k], 1 - a))] for t, a in TAILS.items()} for b, q in zip(draws, d)}) for k in names}
    return list(res.values()), fell
