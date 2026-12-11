"""CL162 FREEZE CANDIDATE: policy-stage engine of POLICY_STAGE_REGISTRATION_v1_0_FROZEN.md (3e59ed99...) P3-P6.

Data, three-level aggregation, P3 standardization, P5 training (MSE regressor for G_direct / P_del, pairwise G_rank),
H_cv, the 12-point grid, the selection rule, nested evaluation and the final (B-line) procedure.
Labels enter only through cl162.labels.open_label_table (synthetic marker required).
"""
import csv
import hashlib
import io
import json
import math
import os

import numpy as np

K = 14
SYSTEMS = (20261006, 20261007, 20261008)
METRICS = ('top1', 'pw', 'min6')
BUDGETS = (1000, 3000, 10000)
RHOS = (0.01, 0.02, 0.05, 0.10, 0.15, 0.25, 0.35, 0.50, 0.75, 1.00)
N_GRID = 12
SEL_TOL_MM = 1e-6
BATCH = 8192
RANK_WINDOWS, RANK_PAIRS, RANK_EPS_MM = 64, 512, 0.01
N_FOLDS = 5
FINAL_A = 5                     # a' = 5 for the final policy's fits
LEARNED = ('G_direct', 'P_del', 'G_rank')
# v1.2 (CL224, POLICY_STAGE_REGISTRATION_v1_0_ADDENDUM_04 draft v0.2): G_direct label-variant diagnostics.  'own' is the
# v1.1 behaviour (regression target = the target system's own Top-1 gain); the other two replace only the regression
# target of each fit (section 2); scoring, selection and every other path keep reading the original labels.
LABEL_VARIANTS = ('own', 'additive', 'loso_mean')
VARIANT_ID = {'additive': 'V_add', 'loso_mean': 'V_loso'}


class FitStopped(RuntimeError):
    """A fit stopped by rule (zero weight sum, non-finite loss / input); the policy's evaluation is incomplete."""


class VariantRefused(RuntimeError):
    """v1.2: a label-variant shape / action-binding / slice / finiteness check failed; the run stops (addendum 04 s2)."""


def ukey(s):
    return s.encode('utf-8')


def sha256_bytes(b):
    return hashlib.sha256(b).hexdigest()


def sha256_file(path):
    h = hashlib.sha256()
    with open(path, 'rb') as f:
        for chunk in iter(lambda: f.read(1 << 22), b''):
            h.update(chunk)
    return h.hexdigest()


def fsum_mean(values):
    values = list(values)
    return math.fsum(values) / len(values)


# ================================================================================================ data
class Dev:
    """Label-free dev structure: evaluation windows, replaceable windows, features, H_cv geometry."""

    def __init__(self, feat_dir, verify=True, load_x=True):
        self.feat_dir = feat_dir
        with open(os.path.join(feat_dir, 'MANIFEST.json'), encoding='utf-8') as f:
            self.manifest = json.load(f)
        if verify:
            for name, ent in sorted(self.manifest.items()):
                if sha256_file(os.path.join(feat_dir, name)) != ent['sha256']:
                    raise RuntimeError('feature file %s differs from MANIFEST.json' % name)
        with open(os.path.join(feat_dir, 'eval_windows.csv'), newline='', encoding='utf-8') as f:
            ev = list(csv.DictReader(f))
        with open(os.path.join(feat_dir, 'windows_index.csv'), newline='', encoding='utf-8') as f:
            wi = list(csv.DictReader(f))
        self.window_id = [r['window_id'] for r in ev]
        if self.window_id != sorted(self.window_id, key=ukey):
            raise RuntimeError('eval_windows.csv not in window_id byte order')
        self.n = len(ev)
        self.day_names = sorted({r['vehicle_day'] for r in ev}, key=ukey)
        self.rec_names = sorted({r['recording_id'] for r in ev}, key=ukey)
        dpos = {d: j for j, d in enumerate(self.day_names)}
        rpos = {r: j for j, r in enumerate(self.rec_names)}
        self.day = np.array([dpos[r['vehicle_day']] for r in ev], dtype=np.int64)
        self.rec = np.array([rpos[r['recording_id']] for r in ev], dtype=np.int64)
        self.rec_day = np.full(len(self.rec_names), -1, dtype=np.int64)
        for e in range(self.n):
            if self.rec_day[self.rec[e]] not in (-1, self.day[e]):
                raise RuntimeError('recording in two vehicle-days')
            self.rec_day[self.rec[e]] = self.day[e]
        self.day_city = {}
        self.day_fold = {}
        for r in ev:
            d = dpos[r['vehicle_day']]
            if self.day_city.setdefault(d, r['city_stratum']) != r['city_stratum'] or \
                    self.day_fold.setdefault(d, int(r['fold'])) != int(r['fold']):
                raise RuntimeError('day with two strata or folds')
        self.fold = np.array([int(r['fold']) for r in ev], dtype=np.int64)
        self.L = np.array([int(r['L_w']) for r in ev], dtype=np.int64)
        self.repl = np.array([int(r['replaceable']) for r in ev], dtype=bool)
        self.widx = np.array([int(r['widx']) for r in ev], dtype=np.int64)
        self.v0 = np.array([float(r['ego_speed_t0_mps']) for r in ev], dtype=np.float64)
        # recording / day membership (lists of eval indices) for the exact (fsum) aggregation
        self.rec_members = [[] for _ in self.rec_names]
        for e in range(self.n):
            self.rec_members[self.rec[e]].append(e)
        self.day_recs = [[] for _ in self.day_names]
        for r in range(len(self.rec_names)):
            self.day_recs[self.rec_day[r]].append(r)
        n_rec_day = np.array([len(self.day_recs[d]) for d in range(len(self.day_names))], dtype=np.float64)
        n_win_rec = np.array([len(m) for m in self.rec_members], dtype=np.float64)
        # alpha_w: the window's share in the three-level aggregation over all dev evaluation windows
        self.alpha = 1.0 / (len(self.day_names) * n_rec_day[self.day] * n_win_rec[self.rec])
        # P5 window share inside a training day: 1 / (recordings of the day x evaluation windows of the recording)
        self.win_share = 1.0 / (n_rec_day[self.day] * n_win_rec[self.rec])
        # replaceable windows
        self.n_repl = len(wi)
        self.repl_eval = np.empty(self.n_repl, dtype=np.int64)
        pos = {w: e for e, w in enumerate(self.window_id)}
        self.row_off = np.array([int(r['row_offset']) for r in wi], dtype=np.int64)
        self.n_rows = np.array([int(r['n_rows']) for r in wi], dtype=np.int64)
        self.cand_off = np.array([int(r['cand_offset']) for r in wi], dtype=np.int64)
        for j, r in enumerate(wi):
            if int(r['widx']) != j:
                raise RuntimeError('windows_index.csv widx order')
            self.repl_eval[j] = pos[r['window_id']]
            if self.widx[pos[r['window_id']]] != j:
                raise RuntimeError('eval_windows widx mismatch')
        self.n_oi = int(self.n_rows.sum())
        self.n_o = K * self.n_repl
        self.row_window = np.repeat(np.arange(self.n_repl), self.n_rows)        # widx of each x_oi row
        idx = np.load(os.path.join(feat_dir, 'index_oi.npy'))
        self.row_o = idx[:, 1].astype(np.int64)
        self.row_i = idx[:, 2].astype(np.int64)
        if not np.array_equal(idx[:, 0].astype(np.int64), self.row_window):
            raise RuntimeError('index_oi.npy window column differs from windows_index.csv')
        # H_cv geometry
        self.m_o = np.load(os.path.join(feat_dir, 'hcv_m_o.npy'))
        self.m_i = np.load(os.path.join(feat_dir, 'hcv_m_i.npy'))
        self.hcv_s, self.hcv_row = self._hcv()
        # E-prox per action: m(o) - m(i), NaN when either side is not scoreable
        self.prox = self.m_o[self.row_window, self.row_o - 1] - self.m_i[self.cand_off[self.row_window] + self.row_i]
        self.x_oi = self.x_o = None
        if load_x:
            self.x_oi = np.load(os.path.join(feat_dir, 'x_oi.npy'))
            self.x_o = np.load(os.path.join(feat_dir, 'x_o.npy'))
            if self.x_oi.shape != (self.n_oi, 111) or self.x_o.shape != (self.n_o, 43):
                raise RuntimeError('feature table shapes')
            if not (np.isfinite(self.x_oi).all() and np.isfinite(self.x_o).all()):
                raise FitStopped('non-finite feature value (P3: stop)')

    def _hcv(self):
        """Per replaceable window: s_w (NaN = H_cv unscoreable) and the x_oi row of (o*, i*) (-1 if unscoreable)."""
        s = np.full(self.n_repl, np.nan)
        row = np.full(self.n_repl, -1, dtype=np.int64)
        for w in range(self.n_repl):
            mo = self.m_o[w]
            L = int(self.n_rows[w] // K)
            mi = self.m_i[self.cand_off[w]:self.cand_off[w] + L]
            so = np.flatnonzero(np.isfinite(mo))
            si = np.flatnonzero(np.isfinite(mi))
            if len(so) == 0 or len(si) == 0:
                continue
            o = int(so[np.argmax(mo[so])])           # first maximum = smallest slot on ties
            i = int(si[np.argmin(mi[si])])           # first minimum = earliest in ledger order on ties
            s[w] = mo[o] - mi[i]
            row[w] = self.row_off[w] + o * L + i
        return s, row

    def days_mask(self, days):
        """Evaluation-window mask of a set of day indices."""
        return np.isin(self.day, np.asarray(sorted(days), dtype=np.int64))

    def fold_days(self, a):
        return {d for d, f in self.day_fold.items() if f == a}


# ================================================================================================ aggregation
def agg3(dev, values, keep=None):
    """Three-level aggregation (window -> recording -> vehicle-day, equal day weight) with exact fsum means.

    values: per evaluation window.  keep: boolean mask of the windows that enter (None = all).  A recording with no
    kept window and a day with no kept recording drop out (conditional mean).  Returns
    {'mean', 'day_values' {day index: value}, 'n_windows', 'n_recordings', 'n_days'}; mean is NaN when nothing is kept.
    """
    values = np.asarray(values, dtype=np.float64)
    if keep is None:
        keep = np.ones(dev.n, dtype=bool)
    rec_val = {}
    for r, members in enumerate(dev.rec_members):
        kept = [values[e] for e in members if keep[e]]
        if kept:
            if not all(math.isfinite(v) for v in kept):
                raise FitStopped('non-finite window value in aggregation')
            rec_val[r] = fsum_mean(kept)
    day_val = {}
    for d, recs in enumerate(dev.day_recs):
        kept = [rec_val[r] for r in recs if r in rec_val]
        if kept:
            day_val[d] = fsum_mean(kept)
    mean = fsum_mean(day_val.values()) if day_val else math.nan
    return {'mean': mean, 'day_values': day_val, 'n_windows': int(np.sum(keep)), 'n_recordings': len(rec_val),
            'n_days': len(day_val)}


# ================================================================================================ thresholds and selection
def quantile7(sorted_s, p):
    """Hyndman-Fan type 7 on an ascending array (window-equal)."""
    n = len(sorted_s)
    if n == 1:
        return float(sorted_s[0])
    h = (n - 1) * p
    lo = int(math.floor(h))
    if lo >= n - 1:
        return float(sorted_s[-1])
    return float(sorted_s[lo] + (h - lo) * (sorted_s[lo + 1] - sorted_s[lo]))


def grid_thresholds(S):
    """The 12 P6 grid points for the score set S (finite scores).  Returns [(grid number 1..12, tau)].
    S empty: no quantile is computed and every point is full abstention (+inf), so the selection rule ends at point 1."""
    S = np.sort(np.asarray(S, dtype=np.float64))
    if len(S) == 0:
        return [(g, math.inf) for g in range(1, N_GRID + 1)]
    out = [(1, math.inf)]
    for j, rho in enumerate(RHOS):
        out.append((j + 2, -math.inf if rho == 1.00 else quantile7(S, 1.0 - rho)))
    out.append((12, 0.0))
    return out


def select_candidate(cands):
    """cands: dicts with U, rate, T (None for H_cv -> treated as 0), grid.  P6 selection rule."""
    if not cands:
        raise ValueError('no candidates')
    u_max = max(c['U'] for c in cands)
    kept = [c for c in cands if u_max - c['U'] <= SEL_TOL_MM]
    return min(kept, key=lambda c: (c['rate'], c['T'] if c['T'] is not None else 0, c['grid']))


# ================================================================================================ policy actions
class Actions:
    """One policy's actions over all evaluation windows (abstention: g = 0, row = -1, o = 0)."""

    def __init__(self, dev, kind):
        self.kind = kind                                   # 'swap' or 'del'
        self.g = np.zeros(dev.n, dtype=bool)
        self.row = np.full(dev.n, -1, dtype=np.int64)      # x_oi row of the chosen swap
        self.o = np.zeros(dev.n, dtype=np.int64)           # chosen slot (swap: o of the row; del: deleted slot)
        self.score = np.full(dev.n, np.nan)               # s_w (NaN: no score / not replaceable / unscoreable)
        self.pred = np.full(dev.n, np.nan)                # predicted score of the chosen action (mm; MSE models)
        self.tau = np.full(dev.n, np.nan)                 # threshold applied in this window
        self.T = np.zeros(dev.n, dtype=np.int64)          # budget of the snapshot that scored the window (0: none)

    def digest(self):
        b = io.BytesIO()
        for a in (self.g.astype(np.int8), self.row, self.o):
            b.write(np.ascontiguousarray(a).tobytes())
        return sha256_bytes(b.getvalue())


def window_values(dev, lab, s, acts, metric='top1'):
    """U_w (zero-extended) of the actions under system index s's labels for one metric."""
    mi = METRICS.index(metric)
    u = np.zeros(dev.n)
    on = np.flatnonzero(acts.g)
    if acts.kind == 'swap':
        u[on] = lab['D'][s, mi, acts.row[on]]
    else:
        u[on] = lab['Gdel'][s, mi, dev.widx[on] * K + acts.o[on] - 1]
    return u


def components(dev, lab, s, acts):
    """P4 component arithmetic (Top-1 ADE): U, Del, F, F_excess, Del_rand (P_del), theta2 term (P_del)."""
    U = window_values(dev, lab, s, acts)
    on = np.flatnonzero(acts.g)
    Del = np.zeros(dev.n); F = np.zeros(dev.n); Fx = np.zeros(dev.n); Dr = np.zeros(dev.n); t2 = np.zeros(dev.n)
    G = lab['Gdel'][s, 0]
    w = dev.widx[on]
    if acts.kind == 'swap':
        gdel = G[w * K + acts.o[on] - 1]
        Del[on] = gdel
        F[on] = U[on] - gdel
        L = dev.n_rows[w] // K
        start = dev.row_off[w] + (acts.o[on] - 1) * L
        D = lab['D'][s, 0]
        rowmean = np.array([fsum_mean(D[a:a + l]) for a, l in zip(start, L)])
        Fx[on] = U[on] - rowmean
        return {'U': U, 'Del': Del, 'F': F, 'F_excess': Fx}
    Gw = G.reshape(-1, K)
    Del[on] = U[on]
    mean14 = np.array([fsum_mean(Gw[j]) for j in w])
    Dr[on] = mean14
    t2[on] = U[on] - mean14
    return {'U': U, 'Del': Del, 'F': F, 'Del_rand': Dr, 'theta2_term': t2}


def apply_threshold(dev, kind, scores, best, tau, eval_idx, pred=None, T=0):
    """Actions for the evaluation windows `eval_idx` from per-window scores (aligned with eval_idx; NaN = no score),
    the best action per window (x_oi row for swap, slot for del) and a numeric threshold: act iff s_w > tau."""
    a = Actions(dev, kind)
    sc = np.asarray(scores, dtype=np.float64)
    act = np.isfinite(sc) & (sc > tau)
    a.score[eval_idx] = sc
    a.tau[eval_idx] = tau
    a.T[eval_idx] = T
    on = eval_idx[act]
    a.g[on] = True
    if kind == 'swap':
        a.row[on] = best[act]
        a.o[on] = dev.row_o[best[act]]
    else:
        a.o[on] = best[act]
    if pred is not None:
        a.pred[on] = pred[act]
    return a


def merge(acts_list, dev):
    out = Actions(dev, acts_list[0].kind)
    for a in acts_list:
        m = ~np.isnan(a.tau)                               # windows this part assigned (tau may be +-inf)
        for name in ('g', 'row', 'o', 'score', 'pred', 'tau', 'T'):
            getattr(out, name)[m] = getattr(a, name)[m]
    return out


# ================================================================================================ training
class Config:
    def __init__(self, budgets=BUDGETS, batch=BATCH, rank_windows=RANK_WINDOWS, rank_pairs=RANK_PAIRS,
                 clip=None, device='cpu', threads=8, score_batch=65536):
        self.budgets = tuple(int(b) for b in budgets)
        self.batch = int(batch)
        self.rank_windows = int(rank_windows)
        self.rank_pairs = int(rank_pairs)
        self.clip = None if clip in (None, 'none', 'None') else float(clip)
        self.device = device
        self.threads = int(threads)
        self.score_batch = int(score_batch)

    def as_dict(self):
        return dict(budgets=list(self.budgets), batch=self.batch, rank_windows=self.rank_windows,
                    rank_pairs=self.rank_pairs, clip=self.clip, device=self.device, threads=self.threads,
                    score_batch=self.score_batch)


def setup_torch(cfg):
    import torch
    torch.set_num_threads(cfg.threads)
    torch.use_deterministic_algorithms(True)
    torch.backends.cudnn.benchmark = False
    torch.backends.cuda.matmul.allow_tf32 = False
    torch.backends.cudnn.allow_tf32 = False
    torch.set_float32_matmul_precision('highest')
    return torch


def make_net(d, init_seed):
    """Q2 Ranker structure; parameters drawn on CPU from a dedicated torch generator state (init stream)."""
    import torch
    import torch.nn as nn

    class Ranker(nn.Module):
        def __init__(self, d):
            super().__init__()
            self.net = nn.Sequential(nn.LayerNorm(d), nn.Linear(d, 64), nn.SiLU(), nn.Linear(64, 32), nn.SiLU(),
                                     nn.Linear(32, 1))

        def forward(self, x):
            return self.net(x).squeeze(-1)

    with torch.random.fork_rng(devices=[]):
        torch.manual_seed(init_seed)
        net = Ranker(d)
    return net


def derived_seed(s, a, b):
    """P5: seed = s x 100 + 10 a' + b'."""
    return int(s) * 100 + 10 * int(a) + int(b)


def stream_seeds(seed):
    """Independent streams of one fit: init (torch.manual_seed value) and sampling (numpy PCG64), both from
    numpy SeedSequence([seed, stream id]) with stream ids 1 (init) and 2 (sampling)."""
    init = int(np.random.SeedSequence([seed, 1]).generate_state(1, np.uint64)[0] % (2 ** 63))
    samp = np.random.SeedSequence([seed, 2])
    return init, samp


class Standardizer:
    def __init__(self, mean, sd, mask):
        self.mean, self.sd, self.mask = mean, sd, mask

    @classmethod
    def fit(cls, X, p, chunk=200000):
        """P3: weights p (sum 1), float64 weighted population mean / variance over the whole training table."""
        d = X.shape[1]
        s1 = np.zeros(d)
        for a0 in range(0, X.shape[0], chunk):
            s1 += (p[a0:a0 + chunk, None] * X[a0:a0 + chunk]).sum(axis=0)
        mean = s1
        s2 = np.zeros(d)
        for a0 in range(0, X.shape[0], chunk):
            s2 += (p[a0:a0 + chunk, None] * (X[a0:a0 + chunk] - mean) ** 2).sum(axis=0)
        sd = np.sqrt(s2)
        mask = sd < 1e-6
        return cls(mean, sd, mask)

    def transform(self, X, chunk=200000):
        out = np.empty(X.shape, dtype=np.float32)
        sd = np.where(self.mask, 1.0, self.sd)
        for a0 in range(0, X.shape[0], chunk):
            z = np.clip((np.asarray(X[a0:a0 + chunk], dtype=np.float64) - self.mean) / sd, -10.0, 10.0)
            z[:, self.mask] = 0.0
            out[a0:a0 + chunk] = z.astype(np.float32)
        return out

    def digest(self):
        return sha256_bytes(self.mean.tobytes() + self.sd.tobytes() + self.mask.astype(np.int8).tobytes())


def weighted_draw(rng, cdf, size):
    """Sampling with replacement proportional to the normalized weights: u ~ U[0, 1) from PCG64, index =
    searchsorted(cdf, u * cdf[-1], side='right'), clipped to the last row."""
    u = rng.random(size)
    idx = np.searchsorted(cdf, u * cdf[-1], side='right')
    return np.minimum(idx, len(cdf) - 1)


class TrainTable:
    """Training action table of one fit for G_direct / G_rank (x_oi rows) or P_del (x_o rows)."""

    def __init__(self, dev, lab, s, policy, train_days, variant='own'):
        if variant != 'own' and policy != 'G_direct':
            raise ValueError('label variants exist only for G_direct')
        dm = dev.days_mask(train_days)
        wins = np.sort(dev.widx[dm & dev.repl])                  # replaceable training windows, byte order
        self.wins = wins
        if policy == 'P_del':
            rows = (wins[:, None] * K + np.arange(K)[None, :]).ravel()
            self.X = dev.x_o
            self.y = lab['Gdel'][s, 0, rows]
            n_act = np.full(len(wins), K)
        else:
            rows = np.concatenate([np.arange(dev.row_off[w], dev.row_off[w] + dev.n_rows[w]) for w in wins]) \
                if len(wins) else np.zeros(0, dtype=np.int64)
            self.X = dev.x_oi
            if variant == 'own':
                self.y = lab['D'][s, 0, rows]
            else:                                                # v1.2: only the regression target changes
                self.y = variant_target(dev, lab, s, variant, wins)
            n_act = dev.n_rows[wins]
        self.rows = rows.astype(np.int64)
        share = dev.win_share[dev.repl_eval[wins]]
        w = np.repeat(share / n_act, n_act)
        tot = math.fsum(w.tolist()) if len(w) else 0.0
        if not tot > 0.0:
            raise FitStopped('training table weight sum is 0: the fit stops and no model is produced')
        self.p = w / tot
        self.n_act = n_act
        self.win_p = share / math.fsum(share.tolist())            # G_rank window draw weights
        self.win_start = np.concatenate([[0], np.cumsum(n_act)[:-1]]).astype(np.int64) if len(wins) else np.zeros(0, np.int64)

    def digest(self):
        return sha256_bytes(self.rows.tobytes() + self.y.astype(np.float64).tobytes() + self.p.tobytes())


def train(dev, lab, s, policy, train_days, seed, cfg, max_step, log, variant='own'):
    """One fit; returns (standardizer, {T: state_dict}) for the budgets <= max_step.  Snapshots are taken right
    after the T-th parameter update.  Training only up to the largest needed budget gives the same parameters at
    that budget as a full 10,000-step run (same streams, same order)."""
    torch = setup_torch(cfg)
    import torch.nn.functional as Fn
    tt = TrainTable(dev, lab, s, policy, train_days, variant)
    Xtr = tt.X[tt.rows]
    std = Standardizer.fit(Xtr, tt.p)
    Z = std.transform(Xtr)
    del Xtr
    dev_t = torch.device(cfg.device)
    Zt = torch.from_numpy(Z).to(dev_t)
    init_seed, samp_ss = stream_seeds(seed)
    rng = np.random.Generator(np.random.PCG64(samp_ss))
    net = make_net(Z.shape[1], init_seed).to(dev_t)
    opt = torch.optim.AdamW(net.parameters(), lr=1e-3, betas=(0.9, 0.999), eps=1e-8, weight_decay=1e-4)
    snaps = {}
    want = [b for b in cfg.budgets if b <= max_step]
    rec = {'policy': policy, 'system': SYSTEMS[s], 'seed': seed, 'init_seed': init_seed,
           'sampling_seedsequence': [seed, 2], 'train_days': [dev.day_names[d] for d in sorted(train_days)],
           'train_windows': int(len(tt.wins)), 'train_rows': int(len(tt.rows)), 'train_table_sha256': tt.digest(),
           'standardizer_sha256': std.digest(), 'masked_columns': [int(j) for j in np.flatnonzero(std.mask)],
           'steps': int(max_step), 'snapshots': {}, 'loss_at_snapshot': {}}
    if variant != 'own':
        rec['label_variant'] = variant
    if policy in ('G_direct', 'P_del'):
        yt = torch.from_numpy((tt.y / 100.0).astype(np.float32)).to(dev_t)
        cdf = np.cumsum(tt.p)
        for step in range(1, max_step + 1):
            idx = torch.from_numpy(weighted_draw(rng, cdf, cfg.batch)).to(dev_t)
            pred = net(Zt[idx])
            loss = torch.mean((pred - yt[idx]) ** 2)
            opt.zero_grad(set_to_none=True)
            loss.backward()
            if cfg.clip is not None:
                torch.nn.utils.clip_grad_norm_(net.parameters(), cfg.clip)
            opt.step()
            lv = float(loss.detach())
            if not math.isfinite(lv):
                raise FitStopped('non-finite training loss at step %d' % step)
            if step in want:
                snaps[step] = {k: v.detach().cpu().clone() for k, v in net.state_dict().items()}
                rec['loss_at_snapshot'][str(step)] = lv
    else:  # G_rank
        y = tt.y
        wcdf = np.cumsum(tt.win_p)
        for step in range(1, max_step + 1):
            picks = weighted_draw(rng, wcdf, cfg.rank_windows)
            seg_rows, coef_b, tgt, pa, pb, coef_p, sgn = [], [], [], [], [], [], []
            for k in picks:
                a0, n = int(tt.win_start[k]), int(tt.n_act[k])
                dv = y[a0:a0 + n]
                valid = np.abs(dv) > RANK_EPS_MM
                nv = int(valid.sum())
                ia = rng.integers(0, n, cfg.rank_pairs)
                ib = rng.integers(0, n, cfg.rank_pairs)
                dd = dv[ia] - dv[ib]
                keep = np.abs(dd) > RANK_EPS_MM
                nk = int(keep.sum())
                seg_rows.append(np.arange(a0, a0 + n))
                coef_b.append(valid / nv / cfg.rank_windows if nv else np.zeros(n))
                tgt.append((dv > 0).astype(np.float64))
                pa.append(a0 + ia)
                pb.append(a0 + ib)
                coef_p.append(keep / nk / cfg.rank_windows if nk else np.zeros(cfg.rank_pairs))
                sgn.append(np.sign(dd))
            R = np.concatenate(seg_rows); A = np.concatenate(pa); B = np.concatenate(pb)
            allrows = torch.from_numpy(np.concatenate([R, A, B])).to(dev_t)
            sc = net(Zt[allrows])
            nR, nA = len(R), len(A)
            s_r, s_a, s_b = sc[:nR], sc[nR:nR + nA], sc[nR + nA:]
            cb = torch.from_numpy(np.concatenate(coef_b).astype(np.float32)).to(dev_t)
            tg = torch.from_numpy(np.concatenate(tgt).astype(np.float32)).to(dev_t)
            cp = torch.from_numpy(np.concatenate(coef_p).astype(np.float32)).to(dev_t)
            sg = torch.from_numpy(np.concatenate(sgn).astype(np.float32)).to(dev_t)
            bce = Fn.binary_cross_entropy_with_logits(s_r, tg, reduction='none')
            loss = 2.0 * torch.sum(cb * bce) + torch.sum(cp * Fn.softplus(-sg * (s_a - s_b)))
            opt.zero_grad(set_to_none=True)
            loss.backward()
            if cfg.clip is not None:
                torch.nn.utils.clip_grad_norm_(net.parameters(), cfg.clip)
            opt.step()
            lv = float(loss.detach())
            if not math.isfinite(lv):
                raise FitStopped('non-finite training loss at step %d' % step)
            if step in want:
                snaps[step] = {k: v.detach().cpu().clone() for k, v in net.state_dict().items()}
                rec['loss_at_snapshot'][str(step)] = lv
    for T, sd in snaps.items():
        b = io.BytesIO()
        for k in sorted(sd):
            b.write(k.encode() + b'\0' + sd[k].numpy().tobytes())
        rec['snapshots'][str(T)] = sha256_bytes(b.getvalue())
    log.append(rec)
    return std, snaps, net


def predict(dev, cfg, policy, std, state, net, rows):
    """Scores of x_oi rows (G_direct, G_rank) or x_o rows (P_del) with one snapshot; mm (x100) for MSE models,
    raw for G_rank.  float32 forward, returned as float64."""
    import torch
    X = dev.x_o if policy == 'P_del' else dev.x_oi
    net.load_state_dict(state)
    net.eval()
    dev_t = torch.device(cfg.device)
    out = np.empty(len(rows), dtype=np.float64)
    with torch.inference_mode():
        for a0 in range(0, len(rows), cfg.score_batch):
            z = std.transform(X[rows[a0:a0 + cfg.score_batch]])
            out[a0:a0 + cfg.score_batch] = net(torch.from_numpy(z).to(dev_t)).double().cpu().numpy()
    net.train()
    if not np.isfinite(out).all():
        raise FitStopped('non-finite prediction')
    return out * 100.0 if policy in ('G_direct', 'P_del') else out


def window_scores(dev, policy, wins, preds):
    """Per replaceable window (wins = widx array): s_w = max prediction and the first maximizing action in ledger
    order (x_oi row for swaps, slot 1..14 for deletions).  preds aligned with the concatenated rows of wins."""
    s = np.empty(len(wins)); best = np.empty(len(wins), dtype=np.int64); pbest = np.empty(len(wins))
    off = 0
    for j, w in enumerate(wins):
        n = K if policy == 'P_del' else int(dev.n_rows[w])
        seg = preds[off:off + n]
        k = int(np.argmax(seg))
        s[j] = seg[k]
        pbest[j] = seg[k]
        best[j] = (k + 1) if policy == 'P_del' else int(dev.row_off[w]) + k
        off += n
    return s, best, pbest


def rows_of(dev, policy, wins):
    if policy == 'P_del':
        return (np.asarray(wins)[:, None] * K + np.arange(K)[None, :]).ravel()
    return np.concatenate([np.arange(dev.row_off[w], dev.row_off[w] + dev.n_rows[w]) for w in wins]) \
        if len(wins) else np.zeros(0, dtype=np.int64)


# ================================================================================================ candidates
def candidate_table(dev, lab, s, kind, train_days, scored):
    """All P6 candidates on the training days.  scored: {T: (eval_idx, s_w, best, pred)} with T = None for H_cv.
    The score set S of a T is the finite held-out scores; U and the action rate are zero-extended day-equal means
    over every evaluation window of the training days."""
    keep = dev.days_mask(train_days)
    rows = []
    for T in sorted(scored, key=lambda t: -1 if t is None else t):
        eidx, sc, best, pred = scored[T]
        S = sc[np.isfinite(sc)]
        for grid, tau in grid_thresholds(S):
            acts = apply_threshold(dev, kind, sc, best, tau, eidx, pred)
            u = window_values(dev, lab, s, acts)
            U = agg3(dev, u, keep)
            R = agg3(dev, acts.g.astype(np.float64), keep)
            rows.append({'T': T, 'grid': grid, 'tau': tau, 'U': U['mean'], 'rate': R['mean'],
                         'acted': int(np.sum(acts.g & keep)), 'S_size': int(len(S))})
    return rows


def fit_and_score(dev, lab, s, policy, fit_days, score_wins, seed, cfg, budgets, log, keep_preds=False, variant='own'):
    std, snaps, net = train(dev, lab, s, policy, fit_days, seed, cfg, max(budgets), log, variant)
    rows = rows_of(dev, policy, score_wins)
    out = {}
    for T in budgets:
        p = predict(dev, cfg, policy, std, snaps[T], net, rows)
        sc, best, pb = window_scores(dev, policy, score_wins, p)
        out[T] = (sc, best, pb, p if keep_preds else None)
    return out, std, snaps


def kind_of(policy):
    return 'del' if policy == 'P_del' else 'swap'


def hcv_scored(dev, wins):
    eidx = dev.repl_eval[wins]
    return eidx, dev.hcv_s[wins], dev.hcv_row[wins]


def nested(dev, lab, s, policy, cfg, log, variant='own', keep_del_scores=False):
    """P6 nested evaluation for one system and policy.  Returns OOF actions (all 2,915 windows), forced-action
    diagnostic actions (G_direct), per-fold selections and the E-sel score vector (G_direct).
    v1.2: variant != 'own' (G_direct only) replaces the regression target of every fit (inner and outer) and nothing
    else: candidate scoring, the selection of (T*, tau*) and the actions read the original labels `lab`; no forced
    actions and no E-sel vector are produced (addendum 04 s1).
    v1.3 (CL739, addendum 05 s4 item 2): keep_del_scores=True (P_del only; called only by the planted-signal derived
    entry cl162.run_planted) also returns 'del_scores', the outer fold's predicted score of every one of the 14 slots of
    every held-out replaceable window (x_o row order, NaN elsewhere).  It only keeps predictions that are computed
    anyway; with the default False nothing changes."""
    if variant not in LABEL_VARIANTS:
        raise ValueError('unknown label variant %r' % variant)
    diag = variant != 'own'
    if diag and policy != 'G_direct':
        raise ValueError('label variants exist only for G_direct')
    if keep_del_scores and policy != 'P_del':
        raise ValueError('keep_del_scores exists only for P_del')
    si = s
    sysv = SYSTEMS[si]
    kind = kind_of(policy)
    parts, forced_parts, selections = [], [], []
    esel = np.full(dev.n_oi, np.nan) if policy == 'G_direct' and not diag else None
    delsc = np.full(dev.n_o, np.nan) if keep_del_scores else None
    for a in range(N_FOLDS):
        train_days = set(range(len(dev.day_names))) - dev.fold_days(a)
        test_wins = np.sort(dev.widx[dev.days_mask(dev.fold_days(a)) & dev.repl])
        test_eidx = dev.repl_eval[test_wins]
        if policy == 'H_cv':
            tr_wins = np.sort(dev.widx[dev.days_mask(train_days) & dev.repl])
            e, sc, best = hcv_scored(dev, tr_wins)
            cands = candidate_table(dev, lab, si, kind, train_days, {None: (e, sc, best, None)})
            ch = select_candidate(cands)
            e2, sc2, best2 = hcv_scored(dev, test_wins)
            parts.append(apply_threshold(dev, kind, sc2, best2, ch['tau'], e2))
            selections.append({'outer_fold': a, 'chosen': ch, 'candidates': cands})
            continue
        scored = {T: ([], [], [], []) for T in cfg.budgets}
        for b in range(N_FOLDS):
            if b == a:
                continue
            fit_days = train_days - dev.fold_days(b)
            wins_b = np.sort(dev.widx[dev.days_mask(dev.fold_days(b)) & dev.repl])
            res, _, _ = fit_and_score(dev, lab, si, policy, fit_days, wins_b, derived_seed(sysv, a, b), cfg,
                                      cfg.budgets, log, variant=variant)
            for T in cfg.budgets:
                sc, best, pb, _ = res[T]
                scored[T][0].append(dev.repl_eval[wins_b]); scored[T][1].append(sc)
                scored[T][2].append(best); scored[T][3].append(pb)
        scored = {T: tuple(np.concatenate(v) for v in vals) for T, vals in scored.items()}
        cands = candidate_table(dev, lab, si, kind, train_days, scored)
        ch = select_candidate(cands)
        res, std, snaps = fit_and_score(dev, lab, si, policy, train_days, test_wins, derived_seed(sysv, a, 5), cfg,
                                        (ch['T'],), log, keep_preds=((policy == 'G_direct' and not diag) or keep_del_scores),
                                        variant=variant)
        sc, best, pb, p = res[ch['T']]
        parts.append(apply_threshold(dev, kind, sc, best, ch['tau'], test_eidx,
                                     pred=pb if policy != 'G_rank' else None, T=ch['T']))
        if policy == 'G_direct' and not diag:
            forced_parts.append(apply_threshold(dev, kind, sc, best, -math.inf, test_eidx, pred=pb, T=ch['T']))
            esel[rows_of(dev, policy, test_wins)] = p
        if keep_del_scores:
            delsc[rows_of(dev, policy, test_wins)] = p
        selections.append({'outer_fold': a, 'chosen': ch, 'candidates': cands,
                           'outer_seed': derived_seed(sysv, a, 5)})
    out = {'oof': merge(parts, dev), 'selections': selections}
    if diag:
        out['label_variant'] = variant
    elif policy == 'G_direct':
        out['forced'] = merge(forced_parts, dev)
        out['esel'] = esel
    if keep_del_scores:
        out['del_scores'] = delsc
    return out


# ================================================================================================ v1.2 label variants
def variant_target(dev, lab, s, variant, wins):
    """Addendum 04 v0.2 s2: float64 regression target (mm) of the G_direct training rows of the windows `wins`
    (training windows of one fit, byte order), aligned with TrainTable.rows.  Reads only these windows' labels.

    additive: per window, the full 14 x L_w Top-1 table M (row r = row_offset[w] + (o-1) L_w + i) is replaced by its
      cell-equal least-squares additive fit  M^_oi = mean_i(M_oi) + mean_o(M_oi) - mean(M)  (math.fsum means);
      L_w = 1 copies the window's labels unchanged.
    loso_mean: D[s', 0, r] and D[s'', 0, r] of the two other systems (table order), (a + b) / 2 in float64.
    The caller (train) applies v1.1's / 100 and float32 conversion unchanged."""
    D = lab['D']
    parts = []
    if variant == 'loso_mean':
        s1, s2 = [x for x in range(len(SYSTEMS)) if x != s]
    for w in wins:
        a, n = int(dev.row_off[w]), int(dev.n_rows[w])
        L = n // K
        if variant == 'additive':
            M = np.asarray(D[s, 0, a:a + n], dtype=np.float64).reshape(K, L)
            if L == 1:
                parts.append(M.reshape(-1).copy())
                continue
            mu = math.fsum(M.reshape(-1).tolist()) / n
            row = np.array([math.fsum(M[o].tolist()) / L for o in range(K)])        # mean over i for each o
            col = np.array([math.fsum(M[:, i].tolist()) / K for i in range(L)])     # mean over o for each i
            parts.append((row[:, None] + col[None, :] - mu).reshape(-1))
        elif variant == 'loso_mean':
            x1 = np.asarray(D[s1, 0, a:a + n], dtype=np.float64)
            x2 = np.asarray(D[s2, 0, a:a + n], dtype=np.float64)
            parts.append((x1 + x2) / 2.0)
        else:
            raise ValueError('unknown label variant %r' % variant)
    y = np.concatenate(parts) if parts else np.zeros(0, dtype=np.float64)
    if not np.isfinite(y).all():
        raise VariantRefused('non-finite label-variant target')
    return y


def variant_binding_check(dev, lab, variant):
    """Addendum 04 v0.2 s2 checks, run once before any diagnostic fit; any failure raises VariantRefused (stop).
    shape: D is (3 systems, 3 metrics, n_oi) float64.  action binding: every x_oi row r of window w carries
    index_oi (w, o, i) with r = row_offset[w] + (o-1) L_w + i, o = 1..14, i = 0..L_w-1 (the common feature / action
    index the table is bound to through its feature binding).  system order / slices (loso_mean): a real table's
    slices name (20261006, 20261007, 20261008) in table order and each system's D equals its bound slice SHA
    (np.save bytes, as cl162.labels); a synthetic table's header lists that system order.  finiteness: Top-1 of all
    three systems.  The table's own unlock and SHA checks (cl162.labels.open_label_table) are unchanged."""
    if variant not in LABEL_VARIANTS or variant == 'own':
        raise ValueError('not a label variant: %r' % variant)
    D = lab['D']
    if not (isinstance(D, np.ndarray) and D.dtype == np.float64 and D.ndim == 3 and
            D.shape == (len(SYSTEMS), len(METRICS), dev.n_oi)):
        raise VariantRefused('D shape / dtype %s %s, need (3, 3, %d) float64'
                             % (getattr(D, 'shape', None), getattr(D, 'dtype', None), dev.n_oi))
    for w in range(dev.n_repl):
        a, n = int(dev.row_off[w]), int(dev.n_rows[w])
        L = n // K
        if n != K * L or L < 1:
            raise VariantRefused('window %d: n_rows %d is not 14 x L_w' % (w, n))
        if not (np.array_equal(dev.row_window[a:a + n], np.full(n, w)) and
                np.array_equal(dev.row_o[a:a + n], np.repeat(np.arange(1, K + 1), L)) and
                np.array_equal(dev.row_i[a:a + n], np.tile(np.arange(L), K))):
            raise VariantRefused('window %d: index_oi rows differ from r = row_offset + (o-1) L_w + i' % w)
    if variant == 'loso_mean':
        hdr = lab.get('header') or {}
        sl = hdr.get('slices')
        if sl is not None:
            if not isinstance(sl, list) or len(sl) != len(SYSTEMS):
                raise VariantRefused('real table does not bind three system slices')
            for k, ent in enumerate(sl):
                if not isinstance(ent, dict) or ent.get('system') != SYSTEMS[k]:
                    raise VariantRefused('slice %d does not name system %d' % (k, SYSTEMS[k]))
                b = io.BytesIO()
                np.save(b, np.ascontiguousarray(D[k]), allow_pickle=False)
                if sha256_bytes(b.getvalue()) != (ent.get('arrays') or {}).get('D'):
                    raise VariantRefused('system %d: D differs from its bound slice SHA (action binding)' % SYSTEMS[k])
        elif list(hdr.get('systems') or []) != list(SYSTEMS):
            raise VariantRefused('label header system order %r, need %r' % (hdr.get('systems'), list(SYSTEMS)))
    for k in range(len(SYSTEMS)):
        if not np.isfinite(D[k, 0]).all():
            raise VariantRefused('non-finite Top-1 label of system %d' % SYSTEMS[k])
    return True


def final_policy(dev, lab, s, policy, cfg, log, out_dir=None):
    """B line: five-fold held-out scores on all 40 days select (T*, tau*); refit on 40 days (a' = 5, b' = 5)."""
    sysv = SYSTEMS[s]
    kind = kind_of(policy)
    all_days = set(range(len(dev.day_names)))
    if policy == 'H_cv':
        wins = np.sort(dev.widx[dev.repl])
        e, sc, best = hcv_scored(dev, wins)
        cands = candidate_table(dev, lab, s, kind, all_days, {None: (e, sc, best, None)})
        ch = select_candidate(cands)
        return {'chosen': ch, 'candidates': cands, 'selected_not_nested_U': ch['U']}
    scored = {T: ([], [], [], []) for T in cfg.budgets}
    for b in range(N_FOLDS):
        fit_days = all_days - dev.fold_days(b)
        wins_b = np.sort(dev.widx[dev.days_mask(dev.fold_days(b)) & dev.repl])
        res, _, _ = fit_and_score(dev, lab, s, policy, fit_days, wins_b, derived_seed(sysv, FINAL_A, b), cfg,
                                  cfg.budgets, log)
        for T in cfg.budgets:
            sc, best, pb, _ = res[T]
            scored[T][0].append(dev.repl_eval[wins_b]); scored[T][1].append(sc)
            scored[T][2].append(best); scored[T][3].append(pb)
    scored = {T: tuple(np.concatenate(v) for v in vals) for T, vals in scored.items()}
    cands = candidate_table(dev, lab, s, kind, all_days, scored)
    ch = select_candidate(cands)
    std, snaps, net = train(dev, lab, s, policy, all_days, derived_seed(sysv, FINAL_A, 5), cfg, ch['T'], log)
    out = {'chosen': ch, 'candidates': cands, 'selected_not_nested_U': ch['U'],
           'final_seed': derived_seed(sysv, FINAL_A, 5), 'standardizer_sha256': std.digest()}
    if out_dir is not None:
        os.makedirs(out_dir, exist_ok=True)
        stem = os.path.join(out_dir, '%s_s%d' % (policy, sysv))
        out['standardizer_file_sha256'] = save_arrays(stem + '_standardizer',
                                                      {'mean': std.mean, 'sd': std.sd, 'mask': std.mask.astype(np.int8)})
        out['weights_file_sha256'] = save_arrays(stem + '_weights', {k: v.numpy() for k, v in snaps[ch['T']].items()})
    return out


def save_arrays(stem, arrays):
    """Deterministic container (no zip timestamps, no torch serialization id): <stem>.bin holds the arrays' C-order
    bytes in sorted key order; <stem>.json lists key, dtype, shape, byte offset and the .bin SHA-256."""
    keys = sorted(arrays)
    b = io.BytesIO()
    index = []
    for k in keys:
        a = np.ascontiguousarray(arrays[k])
        index.append({'key': k, 'dtype': str(a.dtype), 'shape': list(a.shape), 'offset': b.tell()})
        b.write(a.tobytes())
    data = b.getvalue()
    with open(stem + '.bin', 'wb') as f:
        f.write(data)
    meta = {'arrays': index, 'bin_sha256': sha256_bytes(data), 'byte_order': 'little'}
    with open(stem + '.json', 'w', encoding='utf-8') as f:
        json.dump(meta, f, indent=1, sort_keys=True)
    return meta['bin_sha256']
