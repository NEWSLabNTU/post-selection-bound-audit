"""CL449 blind final fit, spec v0.2 section 2 (032201e7...): the five-fold selection and the final refit.

In-memory only: no file, stream or log access.  Every numerical step calls the frozen CL240-CL259 cores and the deployed
CL224 v1.2 copy of the CL162 core (PC) exactly as the spec names them; this module only arranges the calls:

  calibration tables C[B]   cl243_core.build_prior (cuts, strata, occupancy) + cl244_core.stratum_median   (spec 2.2)
  residual rule             cl245_core.resid_key                                                            (spec 2.3)
  ridge                     cl244_core.Ridge                                                                 (spec 2.3)
  N6                        cl259_core.n6_fit / n6_lookup / n6_inner / n6_corr / gate_nan, cl244_core.corr_gain (2.4)
  S                         cl259_core.prior_stack / pick_dhat / window_realized                            (spec 2.5)
  pooled grid               cl245_core.grid_candidates -> PC.grid_thresholds / PC.agg3                       (spec 2.6)
  selection                 cl259_core.select_step (N6), cl259_core.select_s = cl253_core.select_joint3 (S) (spec 2.6)
  N6-1se                    new (spec 2.7): PC.agg3 day values, np.std(ddof=1) / sqrt(m), inclusive comparison
  refit                     K = empty set, the same functions                                               (spec 2.8)
"""
import math

import numpy as np

import cl240_core as C
import cl243_core as P
import cl244_core as Q
import cl245_core as Z
import cl248_core as W
import cl259_core as K9

N_FOLDS = 5
N_GRID = 12
ALPHAS = (0.1, 10.0, 1e3, 1e5, 1e7)
KAPPAS = (0.05, 0.1, 0.2, 0.3, 0.5, 0.75, 1.0)
LAM8 = (0.1, 0.2, 0.3, 0.5, 0.7, 1.0, 1.5, 2.0)
RHOS = (0.01, 0.02, 0.05, 0.10, 0.15, 0.25, 0.35, 0.50, 0.75, 1.00)
SEL_TOL_MM = 1e-6
UNDEFINED_REASON = 1          # 'insufficient represented dev days (m<2)'


class NonFiniteStop(Exception):
    """An unexpected non-finite required numerical quantity (spec 4, 9)."""


class FitStop(Exception):
    """A registered stop other than non-finiteness (double-empty lookup, binding/consistency failure)."""


def check_grids(PC):
    """The frozen grids must be the spec's literal values; a difference is a spec/frozen-code conflict (stop)."""
    ok = (tuple(K9.ALPHAS) == ALPHAS and tuple(K9.KAPPAS) == KAPPAS and tuple(K9.LAM8) == LAM8
          and tuple(PC.RHOS) == RHOS and PC.N_GRID == N_GRID and PC.SEL_TOL_MM == SEL_TOL_MM and PC.BATCH == 8192)
    if not ok:
        raise FitStop('frozen grid constants differ from the spec')


def finite_or_stop(*arrays):
    for a in arrays:
        if not np.all(np.isfinite(np.asarray(a, dtype=np.float64))):
            raise NonFiniteStop()


# ================================================================================================ calibration (2.2)
class Calib:
    """C[B]: P10 and same-support P3 tables on the scorable replaceable windows whose day's fold is outside B."""

    def __init__(self, B, E, v0, day, rec, fold, repl):
        self.B = frozenset(B)
        self.elig = np.asarray(repl, dtype=bool) & ~np.isin(fold, sorted(self.B))
        self.empty = not bool(self.elig.any())
        if self.empty:                     # no support: every required lookup is double-empty (stop at lookup)
            self.p10 = self.p3 = None
            self.med10, self.med3 = {}, {}
            return
        self.p10 = P.build_prior(E, v0, day, rec, self.elig, 'P10')
        self.p3 = P.build_prior(E, v0, day, rec, self.elig, 'P3')
        self.med10 = {s: Q.stratum_median(E, np.flatnonzero(self.elig & (self.p10['strata'] == s))) for s in self.p10['prior']}
        self.med3 = {s: Q.stratum_median(E, np.flatnonzero(self.elig & (self.p3['strata'] == s))) for s in self.p3['prior']}
        finite_or_stop(*self.med10.values())
        finite_or_stop(*self.med3.values())
        finite_or_stop(self.p10['cuts'])


class Lookups:
    """Required C-med lookups with the P10 -> P3 fallback.  One miss per distinct (table key, window) actually looked up;
    repeated uses of a result are memo hits and count once; a double-empty lookup stops before assignment."""

    def __init__(self, cal_of):
        self.cal_of = cal_of
        self.memo = {}
        self.misses = 0

    def get(self, B, k):
        key = (frozenset(B), int(k))
        if key in self.memo:
            return self.memo[key]
        cal = self.cal_of(B)
        if cal.empty:
            raise FitStop('double-empty lookup')
        s = int(cal.p10['strata'][k])
        if s in cal.med10:
            val = cal.med10[s]
        else:
            self.misses += 1
            s3 = int(cal.p3['strata'][k])
            if s3 not in cal.med3:
                raise FitStop('double-empty lookup')
            val = cal.med3[s3]
        self.memo[key] = val
        return val


# ================================================================================================ data holder
class FitData:
    """dev: PC.Dev; E (n, 30, 2) signed native error; F0 (n_rep, 36) on r_idx; YALL / KIND per replaceable dev index."""

    def __init__(self, PC, dev, E, F0, YALL, KIND):
        self.PC, self.dev = PC, dev
        self.n = dev.n
        self.E = E
        self.F0 = F0
        self.YALL, self.KIND = YALL, KIND
        self.fold, self.day, self.rec, self.v0, self.repl = dev.fold, dev.day, dev.rec, dev.v0, dev.repl
        self.r_idx = np.flatnonzero(self.repl)
        self.n_rep = int(len(self.r_idx))
        self.keep_all = np.ones(self.n, dtype=bool)
        self._cal = {}
        self.lookups = Lookups(self.cal)

    def cal(self, B):
        B = frozenset(B)
        if B not in self._cal:
            self._cal[B] = Calib(B, self.E, self.v0, self.day, self.rec, self.fold, self.repl)
        return self._cal[B]

    def residuals(self, K):
        """R[K, x] = E[x] - C[K u {fold(x)}](x) on every replaceable window x (order r_idx): cl245_core.resid_key."""
        R = np.empty((self.n_rep, 30, 2))
        for j, x in enumerate(self.r_idx):
            R[j] = self.E[x] - self.lookups.get(Z.resid_key(K, self.fold[x]), x)
        finite_or_stop(R)
        return R


def ridge(X, Y, alpha):
    r = Q.Ridge(X, Y.reshape(len(Y), 60), alpha)
    finite_or_stop(r.mu, r.sd, r.ybar, r.beta)
    return r


# ================================================================================================ fold scoring (2.3-2.5)
def n6_gate(ip, V, mk, has, kappa):
    """N6 score and correction: cl259_core.n6_corr, then the registered finite conjunction (occupied layer, finite and
    nonzero p; the old ip != 0 test alone accepts NaN), cl259_core.gate_nan.  A subnormal p acts; both signed zeros
    abstain.  Returns (score with abstentions as NaN, correction with abstentions as 0)."""
    c, aip, ok = K9.n6_corr(ip, V, mk, has, kappa)
    ok = ok & np.isfinite(ip)
    c = np.where(ok[:, None, None], c, 0.0)
    return K9.gate_nan(aip, ok), c


def fold_scores(fd, hooks=None):
    """Held-out fold-k scores and realized increments for every candidate setting, one per replaceable window.

    Returns {'N6': {(alpha, kappa): (sc, u)}, 'S': {(alpha, lam): (sc, u)}, 'CG': {(alpha, lam): (sc, u)}} with vectors over r_idx."""
    PC = fd.PC
    nr = fd.n_rep
    fr = fd.fold[fd.r_idx]
    RH = {a: np.full((nr, 30, 2), np.nan) for a in ALPHAS}       # held-out rhat per alpha
    Rev = np.full((nr, 30, 2), np.nan)                            # R[{k}, w] of the evaluated rows
    V = np.zeros((nr, 30, 2)); mk = np.zeros(nr); has = np.zeros(nr, dtype=bool)
    for k in range(N_FOLDS):
        K = frozenset({k})
        tr = np.flatnonzero(fr != k)
        te = np.flatnonzero(fr == k)
        if len(te) == 0:
            continue
        RK = fd.residuals(K)
        Rev[te] = RK[te]
        for a in ALPHAS:
            m = ridge(fd.F0[tr], RK[tr], a)
            RH[a][te] = m.predict(fd.F0[te]).reshape(-1, 30, 2)
        calK = fd.cal(K)
        fit = K9.n6_fit(RK[tr], calK.p10['strata'][fd.r_idx[tr]])
        for v_, m_ in fit.values():
            finite_or_stop(v_, m_)
        V[te], mk[te], has[te] = K9.n6_lookup(fit, calK.p10['strata'][fd.r_idx[te]])
        if hooks and hooks.get('fold_fit'):                 # test observation of the production fold-k training fields
            hooks['fold_fit'](k, {'R_train': RK[tr].copy(), 'rhat': {a: RH[a][te].copy() for a in ALPHAS},
                                  'n6': fit, 'cuts': calK.p10['cuts']})
    finite_or_stop(Rev)
    out = {'N6': {}, 'S': {}, 'CG': {}}
    for a in ALPHAS:
        ip = K9.n6_inner(RH[a], V)
        for kp in KAPPAS:
            sc, c = n6_gate(ip, V, mk, has, kp)
            out['N6'][(a, kp)] = (sc, Q.corr_gain(Rev, c))
    scS = np.full((len(ALPHAS) * len(LAM8), nr), np.nan)
    uS = np.full((len(ALPHAS) * len(LAM8), nr), np.nan)
    for j, x in enumerate(fd.r_idx):
        x = int(x)
        Y, kind = fd.YALL[x], fd.KIND[x]
        s0 = int(np.flatnonzero(kind == C.A_S0)[0])
        sw = kind == C.A_REP
        base = np.stack([RH[a][j] for a in ALPHAS])
        pri = K9.prior_stack(base, LAM8)                                # row order [alpha][lam]
        sc, jj = K9.pick_dhat(Y, s0, sw, pri, (None,))[0]
        D = K9.window_realized(Y, s0, sw, Rev[j][None])                 # (1, n_swaps), pseudo-target Y0 - R[K, w]
        scS[:, j] = sc
        uS[:, j] = D[0, jj]
    for ia, a in enumerate(ALPHAS):
        for il, lam in enumerate(LAM8):
            p = ia * len(LAM8) + il
            out['S'][(a, lam)] = (scS[p].copy(), uS[p].copy())
            # CG(F0), kappa=0: use the same out-of-fold prior without a swap menu.
            correction = lam * RH[a]
            out['CG'][(a, lam)] = (W.gate_score(correction), Q.corr_gain(Rev, correction))
    if hooks and hooks.get('after_fold_scores'):
        hooks['after_fold_scores'](out)
    return out


# ================================================================================================ pooled grid (2.6)
def pooled_table(fd, scores, family):
    """One row per (setting, original grid point): 420 N6 or 480 S rows, original indices kept."""
    PC = fd.PC
    rows = []
    if family == 'N6':
        settings = [(a, kp) for a in ALPHAS for kp in KAPPAS]
    else:
        settings = [(a, lam) for a in ALPHAS for lam in LAM8]
    for st in settings:
        sc, u = scores[family][st]
        fin = np.isfinite(sc)
        finite_or_stop(u[fin])                       # an acting window's realized increment must be finite
        cands = Z.grid_candidates(PC, fd.dev, sc, u, fd.r_idx, fd.keep_all)
        if len(cands) != N_GRID:
            raise FitStop('grid size')
        for c in cands:
            finite_or_stop(c['U'], c['rate'])
            c['alpha'] = st[0]
            if family == 'N6':
                c['p'] = st[1]
            else:
                c['lam'] = st[1]
            c['row'] = len(rows)                     # 0-based position in the pooled table
            rows.append(c)
    return rows


def select(rows, family):
    if family == 'N6':
        return K9.select_step(rows, SEL_TOL_MM)
    return K9.select_s(rows, SEL_TOL_MM)


def zero_extended(fd, sc, u, tau):
    """The grid evaluation's zero-extended window increments for one numeric threshold (cl245_core.grid_candidates)."""
    act = np.isfinite(sc) & (sc > tau)
    inc = np.zeros(fd.n)
    inc[fd.r_idx[act]] = u[act]
    return inc


# ================================================================================================ N6-1se (2.7)
def n6_1se(fd, scores, rows, ch, hooks=None):
    """N6-1se from the selected N6 row.  Returns a record dict (defined or undefined)."""
    PC = fd.PC
    sc, u = scores['N6'][(ch['alpha'], ch['p'])]
    inc = zero_extended(fd, sc, u, ch['tau'])
    ag = PC.agg3(fd.dev, inc, fd.keep_all)
    if not (ag['mean'] == ch['U']):                  # the same float64 increments as the grid evaluation
        raise FitStop('selected-row increments')
    dv = ag['day_values']
    dm = np.ascontiguousarray(np.array([dv[d] for d in sorted(dv)], dtype=np.float64))
    if hooks and hooks.get('force_1se_undefined'):
        dm = dm[:1]
    m = int(len(dm))
    if m < 2:
        return {'defined': False, 'm': m, 'reason': UNDEFINED_REASON, 'SE': None, 'tau': None, 'grid': None, 'row': None}
    se = float(np.std(dm, ddof=1) / math.sqrt(m))
    finite_or_stop(se)
    same = [c for c in rows if c['alpha'] == ch['alpha'] and c['p'] == ch['p']]
    if len(same) != N_GRID:
        raise FitStop('1se rows')
    ok = [c for c in same if math.isfinite(c['U']) and c['U'] >= ch['U'] - se]
    c1 = min(ok, key=lambda c: (c['rate'], c['grid']))
    return {'defined': True, 'm': m, 'reason': 0, 'SE': se, 'tau': c1['tau'], 'grid': c1['grid'], 'row': c1['row'],
            'U_star': ch['U']}


# ================================================================================================ refit (2.8)
def final_refit(fd, chN, chS, chCG):
    """K = empty set: C[empty] on all eligible rows, residual rows E[h] - C[{fold h}](h), the three ridge fits at their own
    alpha, N6 axes and amplitudes under the full-dev P10 cuts."""
    cal0 = fd.cal(frozenset())
    if cal0.empty:
        raise FitStop('empty final support')
    R0 = fd.residuals(frozenset())
    rN = ridge(fd.F0, R0, chN['alpha'])
    rS = ridge(fd.F0, R0, chS['alpha'])
    rCG = ridge(fd.F0, R0, chCG['alpha'])
    fit = K9.n6_fit(R0, cal0.p10['strata'][fd.r_idx])
    for v_, m_ in fit.values():
        finite_or_stop(v_, m_)
    return {'cal': cal0, 'ridge_N6': rN, 'ridge_S': rS, 'ridge_CG': rCG, 'n6': fit}


def run_section2(fd, hooks=None):
    """The whole section 2 for one system.  Returns the private result tree (never leaves the worker)."""
    scores = fold_scores(fd, hooks)
    rowsN = pooled_table(fd, scores, 'N6')
    rowsS = pooled_table(fd, scores, 'S')
    rowsCG = pooled_table(fd, scores, 'CG')
    chN = select(rowsN, 'N6')
    chS = select(rowsS, 'S')
    chCG = select(rowsCG, 'CG')
    one = n6_1se(fd, scores, rowsN, chN, hooks)
    fin = final_refit(fd, chN, chS, chCG)
    if hooks and hooks.get('after_section2'):
        hooks['after_section2']()
    return {'rowsN': rowsN, 'rowsS': rowsS, 'chN': chN, 'chS': chS, 'chCG': chCG, 'rowsCG': rowsCG, 'n6_1se': one, 'final': fin,
            'fallbacks': int(fd.lookups.misses)}
