"""WOMD multi-object analysis: in-memory computations of the label process (design 20dcab0f..., dispatch CL1020-29).

Every formula is taken unchanged from the registered reader (dev35: cl298_core.score_ext, womdr.arms, womdr.item12) and
from the dev-set multi-object run (cl1005_core 4bd5962d...).  Nothing here opens a file or prints a value.
"""
import math

import numpy as np

import analysis_core as AC
import cl240_core as C
import cl243_core as P
import cl244_core as Q
import cl245_core as Z
import cl253_core as K5
import cl259_core as K9
import cl1005_core as M

KS = M.KS
KALL = (1,) + KS
N_FOLDS = 5
FLIPS = (None, 'baseline', 'error', 'displacement', 'scorer')
DONOR_STREAM = (20261118, 12)                 # womdr.item12: PCG64(SeedSequence([20261118, 12, seed index, lexical ordinal]))


class CheckStop(RuntimeError):
    pass


def f0_matrix(final, fold, hist, s0f, lengths, indices):
    """(dev, X): womdr.arms.ArmsHook.run lines 120-137 (F0: CL279 history table + the seed's S0 table)."""
    import adapters as AD
    from features import ALL_NAMES, S0_NAMES, assemble
    common = np.array([[float(hist[w][c]) for c in ALL_NAMES[:5]] for w in final])
    ctxm = np.array([[float(hist[w][c]) for c in AD.CTX_CSV_NAMES] for w in final if int(hist[w]['L_w']) >= 1])
    if any(int(hist[w]['L_w']) != int(x) for w, x in zip(final, lengths)):
        raise CheckStop('feature L differs from the cache')
    summary = np.array([[float(s0f[w][c]) for c in S0_NAMES] for w in final])
    dev = AD.womd_table(final, fold, common[:, 4], np.asarray(lengths), np.asarray(indices))
    _, rep = assemble(common, ctxm, summary, dev.repl)
    X = np.full((len(final), rep.shape[1]), np.nan)
    X[np.flatnonzero(dev.repl)] = rep
    return dev, X


class SeedState:
    """One seed: errors, C-med residuals, refitted r-hat, selections.  Lives only in the label process."""

    def __init__(self, seed_index, dev, X, acts, Y0, y, per_fold_s, lexical, flip=None):
        """acts {k: (Y (n_act, 30, 2) float64, kind)} for the replaceable scenes; y (n, 30, 2) truth;
        per_fold_s: stored choices of S(F0): [{'outer_fold', 'chosen': {'alpha', 'lam', 'tau'}}].
        flip: rehearsal only, a deliberate sign error (FLIPS); the label process refuses it outside stand-in mode."""
        if flip not in FLIPS:
            raise CheckStop('unknown sign test')
        self.flip = flip
        self.si, self.dev, self.acts, self.Y0 = seed_index, dev, acts, Y0
        n = self.n = dev.n
        fold, repl = dev.fold, dev.repl
        self.E = E = Y0 - y                                                    # arms.py:153
        if flip == 'error':
            self.E = E = -E
        keys = Z.all_keys(2)                                                   # {a} and {a, g}; tables are per key
        allowed = {K: ~np.isin(fold, sorted(K)) for K in keys}
        elig = {K: repl & allowed[K] for K in keys}
        tables = AC.correction_tables(dev, E, keys, elig, True)                # cl298_core.py:166
        K1 = [frozenset({a}) for a in range(N_FOLDS)]
        R1 = {K: np.stack([E[k] - tables[Z.resid_key(K, fold[k])][k] for k in range(n)]) for K in K1}
        self.Rout = np.stack([R1[frozenset({int(fold[k])})][k] for k in range(n)])
        self.Gc = Q.corr_gain(E, np.stack([tables[frozenset({int(fold[k])})][k] for k in range(n)]))
        del tables
        if flip == 'baseline':
            self.Rout = -self.Rout
        # r-hat: refit with the stored alpha of each outer fold, no tuning (cl298_core.py:183-204, the branch g == a)
        self.lam, self.tau = np.full(n, np.nan), np.full(n, np.nan)
        self.rhat = np.zeros((n, 30, 2))
        if sorted(int(x['outer_fold']) for x in per_fold_s) != list(range(N_FOLDS)):
            raise CheckStop('stored per-fold choices incomplete')
        for x in per_fold_s:
            a, ch = int(x['outer_fold']), x['chosen']
            alpha, lam, tau = float(ch['alpha']), float(ch['lam']), float(ch['tau'])      # float('-inf') is stored as text
            if alpha not in K9.ALPHAS or lam not in K9.LAM8 or math.isnan(tau):
                raise CheckStop('stored choice outside the registered grid')
            Ka = frozenset({a})
            m = allowed[Ka] & repl
            te = np.flatnonzero((fold == a) & repl)
            self.rhat[te] = Q.Ridge(X[m], R1[Ka][m].reshape(-1, 60), alpha).predict(X[te]).reshape(-1, 30, 2)
            self.lam[fold == a], self.tau[fold == a] = lam, tau
        del R1
        # truth placebo donors of item 12 (womdr/item12.py:71-95)
        self.J0 = np.array([float(C.ade_mm(Y0[i], Y0[i] - E[i])) for i in range(n)])
        pools = C.donor_pools([C.speed_tier(v) for v in dev.v0], list(range(n)), self.J0, list(dev.window_id))
        self.dons = []
        for i, w in enumerate(dev.window_id):
            d = np.zeros(0, dtype=np.int64)
            if len(pools[i]):
                rng = np.random.Generator(np.random.PCG64(np.random.SeedSequence([*DONOR_STREAM, seed_index, int(lexical[w])])))
                d = pools[i][rng.integers(0, len(pools[i]), size=C.R_DONOR)]
            self.dons.append(np.asarray(d, dtype=np.int64))
        self.r_idx = np.flatnonzero(repl)

    def menu(self, k):
        Y, kind = self.acts[k]
        s0 = int(np.flatnonzero(kind == C.A_S0)[0])
        if s0 != 0 or not np.array_equal(Y[0], self.Y0[k]):
            raise CheckStop('S0 row')
        if self.flip == 'displacement':
            Y = 2.0 * Y[0] - Y                                                 # every displacement reversed, S0 kept
        return Y, kind == C.A_REP, np.flatnonzero(kind == C.A_REP), np.flatnonzero(kind == C.A_DEL)

    # -------------------------------------------------------------------------------------------- decision-time arm
    def select_decision(self):
        """S(F0) and S_k, k = 2, 3, 5, with S(F0)'s stored lam and tau.  Returns the per-scene S(F0) record for the
        check against the registered product; fills self.S = {k: (picks, gains)}."""
        n = self.n
        tot, row = self.Gc.copy(), np.full(n, -1, dtype=np.int64)
        self.S = {}
        for k in self.r_idx:
            k = int(k)
            Y, sw, swr, _ = self.menu(k)
            prior = self.lam[k] * self.rhat[k]
            picks, gains = M.greedy(Y, 0, sw, int(self.dev.L[k]), prior[None])
            self.S[k] = (picks[0], gains[0])
            if np.isfinite(gains[0, 0]) and gains[0, 0] > self.tau[k]:
                u = K9.window_realized(Y, 0, sw, self.Rout[k][None])[0, picks[0, 0]]
                tot[k] = tot[k] + u
                row[k] = swr[picks[0, 0]]
        return tot, row

    def k1_arm(self):
        """The k = 1 decision-time arm through the same job, key and scoring path as k = 2, 3, 5.  One action is the
        stored ledger row (need_keys is empty), never a new forward.  Returns (totals, rows, forwards asked for)."""
        sc, row, asked = Scores(self.n), np.full(self.n, -1, dtype=np.int64), 0
        v = sc.arm('S_1')[0]
        for k in self.r_idx:
            k = int(k)
            jobs = decision_jobs(self, k, (1,))
            asked += len(need_keys(jobs))
            sc.score(self, k, jobs, {})
            if jobs:
                row[k] = jobs[0][3][0]
        return self.Gc + v, row, asked

    def s_combo(self, k, kk):
        """Swap indices of S_kk at scene k, or None when it does not act."""
        picks, gains = self.S[k]
        g = M.gain_at(gains, kk)
        return M.prefix(picks, kk) if np.isfinite(g) and g > self.tau[k] else None

    # -------------------------------------------------------------------------------------------- hindsight arms
    def donor_errors(self, k):
        return C.scaled_donor_fields(self.E[self.dons[k]], self.J0[k]) if len(self.dons[k]) else None

    def select_hindsight(self):
        """H_k, H'_k and the three deletion orders.  Returns (H_1, H'_1) per scene for the check against item 12a."""
        n = self.n
        h1, hp1 = np.zeros(n), np.full(n, np.nan)
        self.H, self.Hp, self.Dt, self.Dd = {}, {}, {}, {}
        for i in range(n):
            if len(self.dons[i]):
                hp1[i] = 0.0                                                   # a scene without swaps: window_hw gives 0
        for k in self.r_idx:
            k = int(k)
            Y, sw, _, der = self.menu(k)
            ep = self.donor_errors(k)
            eb = self.E[k][None] if ep is None else np.concatenate([self.E[k][None], ep])
            picks, gains = M.greedy(Y, 0, sw, int(self.dev.L[k]), eb)
            self.H[k] = (picks[0], gains[0])
            h1[k] = max(0.0, gains[0, 0])
            self.Dt[k] = M.delete_order(C.gains(Y, 0, self.Y0[k] - self.E[k])[der])
            if ep is not None:
                self.Hp[k] = (picks[1:], gains[1:])
                hp1[k] = float(np.mean(np.maximum(0.0, gains[1:, 0])))
                Dp = C.gains(Y, 0, self.Y0[k][None] - ep)[:, der]
                self.Dd[k] = [M.delete_order(d) for d in Dp]
        return h1, hp1


# ------------------------------------------------------------------------------------------------ jobs and scoring
def swap_key(qs, L):
    return M.combo_key((), [M.swap_oi(q, L) for q in qs])


def decision_jobs(st, k, ks=KS):
    """[(arm, draw, key, ledger rows)] of S_2, S_3, S_5 at scene k."""
    _, _, swr, _ = st.menu(k)
    out = []
    for kk in ks:
        qs = st.s_combo(k, kk)
        if qs is not None:
            out.append(('S_%d' % kk, 0, swap_key(qs, int(st.dev.L[k])), [int(swr[q]) for q in qs]))
    return out


def hindsight_jobs(st, k):
    """H_k (acts when its first predicted gain is positive), H'_k per donor draw, the two ordered deletions."""
    _, _, swr, der = st.menu(k)
    L = int(st.dev.L[k])
    out = []
    for kk in KS:
        picks, gains = st.H[k]
        if gains[0] > 0:
            qs = M.prefix(picks, kk)
            out.append(('H_%d' % kk, 0, swap_key(qs, L), [int(swr[q]) for q in qs]))
        os_ = sorted(int(o) for o in st.Dt[k][:kk])
        out.append(('DEL_true_%d' % kk, 0, M.combo_key(os_, ()), [int(der[o - 1]) for o in os_]))
        if k in st.Hp:
            P_, G_ = st.Hp[k]
            for d in range(len(P_)):
                if G_[d, 0] > 0:
                    qs = M.prefix(P_[d], kk)
                    out.append(('Hp_%d' % kk, d, swap_key(qs, L), [int(swr[q]) for q in qs]))
                os_ = sorted(int(o) for o in st.Dd[k][d][:kk])
                out.append(('DEL_donor_%d' % kk, d, M.combo_key(os_, ()), [int(der[o - 1]) for o in os_]))
    return out


def need_keys(jobs):
    """Distinct combinations of two or more actions (one action = the stored ledger row, no new forward)."""
    return sorted({key for _, _, key, rows in jobs if len(rows) >= 2})


class Scores:
    """Per-scene results of one seed: arm -> (n,) gains from real forwards and from additive outputs, plus the
    additive-approximation sample and the number of new forwards."""

    def __init__(self, n):
        self.n, self.val, self.add, self.approx, self.nf = n, {}, {}, {}, {}

    def arm(self, nm):
        if nm not in self.val:
            self.val[nm], self.add[nm], self.approx[nm] = np.zeros(self.n), np.zeros(self.n), []
        return self.val[nm], self.add[nm], self.approx[nm]

    def score(self, st, k, jobs, out):
        """out: {key: Top-1 (30, 2) float64} for every key of need_keys(jobs)."""
        Y = st.menu(k)[0]
        ep = None
        seen = {}
        for nm, d, key, rows in jobs:
            fam = nm.rsplit('_', 1)[0]
            v, a, ap = self.arm(nm)
            Yadd = M.additive(Y, 0, rows)
            Yout = Y[rows[0]] if len(rows) == 1 else out[key]
            if fam == 'S':
                yt, w = Y[0] - (-st.Rout[k] if st.flip == 'scorer' else st.Rout[k]), 1.0
            elif fam == 'Hp':
                ep = st.donor_errors(k) if ep is None else ep
                yt, w = Y[0] - ep[d], 1.0 / len(st.dons[k])
            else:
                yt, w = st.Y0[k] - st.E[k], (1.0 / len(st.dons[k]) if fam == 'DEL_donor' else 1.0)
            gr, ga = M.realized(Y[0], Yout, yt), M.realized(Y[0], Yadd, yt)
            v[k] += w * gr
            a[k] += w * ga
            if len(rows) >= 2:
                ap.append((1000.0 * float(np.linalg.norm(Yout - Yadd, axis=-1).mean()), ga, gr))
                seen.setdefault(fam, set()).add(key)
        for fam, ks in seen.items():
            self.nf.setdefault(fam, np.zeros(self.n))[k] += len(ks)


def top1(traj, probs):
    return C.top1_xy(traj, probs)[0]


# ------------------------------------------------------------------------------------------------ statistics
def reading(point, bands, delta):
    """{'point', level: band, 'state_<level>'}; state table of the registered S - N6 reading (cl253_core.state)."""
    o = {'point': point}
    for lv, b in bands.items():
        o[lv] = b
        o['state_' + lv] = None if b is None or point is None else K5.state(point, b[0], b[1], delta)
    return o


def approx_summary(rows):
    if not rows:
        return {'n_combinations': 0}
    a = np.array(rows)
    return {'n_combinations': len(rows), 'traj_abs_diff_mm': C.quantiles(a[:, 0]), 'gain_additive_minus_real_mm': C.quantiles(a[:, 1] - a[:, 2]),
            'pearson_additive_vs_real_gain': C.pearson(a[:, 1], a[:, 2]), 'spearman_additive_vs_real_gain': C.spearman(a[:, 1], a[:, 2])}
