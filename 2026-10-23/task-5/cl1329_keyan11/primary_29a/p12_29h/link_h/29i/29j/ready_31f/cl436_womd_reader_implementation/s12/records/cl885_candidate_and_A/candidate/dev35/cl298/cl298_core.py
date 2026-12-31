"""CL298 extended core (SPEC_CL298_v0_2.md ee74e296...): one fit per seed, dataset-independent.

Single entry `score_ext` (the counterpart of CL279 analysis_core.run/score_errors): the caller injects the window table
(dev), the F0 matrix, the stored ledger actions, the error y0 - y (from its own truth source), the aggregator, the keep
masks and the P6 grid.  Nothing here opens a file.  The bound modules are imported unchanged; the statements taken from
cl259_run.run (f3b87a55...) and cl290_run.run (d976dac9...) keep their order, batches and float64 arithmetic:

  tables     analysis_core.correction_tables (shared strict path) -> C-med (P10, P3 fallback) per exclusion set;
             P10 strata of the same build_prior call kept for N6.
  residuals  R_of / Rout / G_c as cl259_run.py:231-236.
  ridge      fit / pred / BASEB (F0) as cl290_run.py:384-414 (= cl259_run.py:254-291).
  C, CG      cl259_run.py:277-313 (F0 branch), selection by cl244_core.select_lam_alpha / cl253_core.select_joint3.
  pass 2     per replaceable window: scoring call (label-free; menu of the source window, prior lam * rhat of the
             receiving window) then a separate realisation call (cl259_core.window_realized with the receiving
             window's residuals).  S: source = the window itself; S_donor: source = first_donor(w).
  S, S_donor cl290_run.py:555-590 (s_arm / lam_keys).
  N1-N6      cl259_run.py:460-529 (F0 only).
  M1, M2     cl290_run.py:777-803 (outer folds only, no tuning).
  N6-1se     SPEC_CL298_v0_2.md section 4 (addendum 04 draft v0.5 section 6; NOT FROZEN in addendum 04).
"""
import math
from types import SimpleNamespace

import numpy as np

import analysis_core as AC
import cl240_core as C
import cl243_core as P
import cl244_core as Q
import cl245_core as Z
import cl248_core as W
import cl253_core as K5
import cl259_core as K9

N_FOLDS = 5
RSS_LIMIT_GB = 12.0
UNFROZEN = '补充说明 04 未冻结'
N_ARMS = tuple('%s|F0' % nm for nm in K9.N_ARMS)
GATED = ('CG|F0', 'S|F0', 'Sdonor|F0') + N_ARMS + ('M1', 'M2', 'N6-1se')


class ResourceStop(RuntimeError):
    pass


class N6SEStop(RuntimeError):
    """N6-1se: fewer than two units in the inner holdout -> the sample SE is undefined; stop and report."""


def rss_gb():
    try:
        with open('/proc/self/status') as f:
            for line in f:
                if line.startswith('VmRSS:'):
                    return float(line.split()[1]) / 1048576.0
    except OSError:
        return None
    return None


def rss_check(where, chk):
    g = rss_gb()
    chk.setdefault('rss_gb', {})[where] = g
    if g is not None and g > RSS_LIMIT_GB:
        raise ResourceStop('resident memory %.2f GB exceeds %.0f GB at %s' % (g, RSS_LIMIT_GB, where))


def lam_out(v):
    return 'dir' if v == K9.DIR else v


# ------------------------------------------------------------------------------------------------ units for N6-1se
def scenario_units(dev, z, keep):
    """WOMD: one unit per kept scenario (all of them, zeros included)."""
    return np.asarray(z, dtype=np.float64)[np.asarray(keep, dtype=bool)]


def day_units(dev, z, keep):
    """nuPlan form (synthetic checks only): per recording the mean over its kept windows, per vehicle-day the mean over
    its recordings with a kept window; one value per day with a kept window (zeros included)."""
    z = np.asarray(z, dtype=np.float64); keep = np.asarray(keep, dtype=bool)
    by_rec = {}
    for k in np.flatnonzero(keep):
        by_rec.setdefault(int(dev.rec[k]), []).append(k)
    by_day = {}
    for r, ks in sorted(by_rec.items()):
        by_day.setdefault(int(dev.day[ks[0]]), []).append(math.fsum(z[ks]) / len(ks))
    return np.array([math.fsum(v) / len(v) for _, v in sorted(by_day.items())], dtype=np.float64)


def select_1se(rows, u_star, se):
    """N6-1se threshold choice among the 12 original P6 rows of (alpha*, kappa*): U >= U* - SE, then the lowest rate,
    then the smallest grid number.  No SEL_TOL_MM, no new quantile."""
    ok = [c for c in rows if c['U'] >= u_star - se]
    return min(ok, key=lambda c: (c['rate'], c['grid']))


# ------------------------------------------------------------------------------------------------ scoring / realisation
def score_menu(Y, s0, sw, pri, chunk=64):
    """Scoring call (label-free): cl243_core.dhat on the source window's original action axis Y for every prior of pri,
    first maximum over the swap rows in ledger order (cl259_core.pick_dhat).  Returns (score (P,), j (P,))."""
    return K9.pick_dhat(Y, s0, sw, pri, chunk=chunk)[0]


def realize_menu(Y, s0, sw, res5, a_p, j):
    """Realisation call: realised gains of the source menu under the receiving window's residuals res5 (5, 30, 2)
    (cl259_core.window_realized), taken at the already fixed swap index j of each prior (outer fold a_p)."""
    return K9.window_realized(Y, s0, sw, res5)[a_p, j]


_G = None


def _p2(k):
    return pass2_window(_G, k)


def pass2_window(G, k):
    acts, donor, base_of, R_of, fold = G['acts'], G['donor'], G['base_of'], G['R_of'], G['fold']
    a_p, ch = G['a_p'], G['chunk']
    pri = K9.prior_stack(base_of(k), K9.LAM8)[G['pri_run']]
    Y, kind = acts[k]['Y'], acts[k]['kind']
    s0 = int(np.flatnonzero(kind == C.A_S0)[0]); sw = kind == C.A_REP
    sS, jS = score_menu(Y, s0, sw, pri, ch)
    d = int(donor[k])
    if d >= 0:
        Yd, kd = acts[d]['Y'], acts[d]['kind']
        s0d = int(np.flatnonzero(kd == C.A_S0)[0]); swd = kd == C.A_REP
        sD, jD = score_menu(Yd, s0d, swd, pri, ch)
    # ---- realisation (after the winners are fixed); residuals of the receiving window k
    g = int(fold[k])
    res5 = np.stack([R_of[Z.model_key(a, g)][k] for a in range(N_FOLDS)])
    uS = realize_menu(Y, s0, sw, res5, a_p, jS)
    if d >= 0:
        uD = realize_menu(Yd, s0d, swd, res5, a_p, jD)
    else:
        sD = np.full(len(pri), np.nan); jD = np.full(len(pri), -1, dtype=np.int64); uD = np.full(len(pri), np.nan)
    return k, (sS, jS, uS), (sD, jD, uD)


# ------------------------------------------------------------------------------------------------ main entry
def score_ext(dev, X, Y0, E, acts, donor, pc, agg, keep_of, *, strict_tables, external=None, n6_1se_units=None,
              workers=1, chunk=64, folds_run=None, log=print, _debug=None, observe=None):
    """dev: n, window_id, fold, day, rec, v0, repl.  X (n, 36): F0 matrix (rows of non-replaceable windows unused).
    Y0, E (n, 30, 2): S0 Top-1 and y0 - y.  acts {k: {'Y', 'kind', 'M6', 'k0'}} for every replaceable window k (Y: full
    float64 Top-1 action axis of the ledger).  donor (n,): first_donor.  pc: grid_thresholds, SEL_TOL_MM.
    agg(dev, values, keep) -> {'mean'}.  keep_of(a): windows outside outer fold a.  n6_1se_units: None (skip N6-1se)
    or units(dev, z, keep).  folds_run: outer folds to run (timing only; default all).  _debug: synthetic tests only (a
    dict that receives references to intermediate objects; it changes no computation).

    observe(event, **evidence) is an optional synchronous, in-process consumer.
    The evidence is borrowed. The consumer must not mutate it or persist raw
    inputs, and must finish using the references before returning.
    """
    global _G
    chk = {}
    n = dev.n
    fold, day, rec, v0, repl = dev.fold, dev.day, dev.rec, dev.v0, dev.repl
    folds_run = list(range(N_FOLDS)) if folds_run is None else list(folds_run)
    r_idx = np.flatnonzero(repl)
    n_rep = int(len(r_idx))
    pos_r = np.full(n, -1, dtype=np.int64); pos_r[r_idx] = np.arange(n_rep)
    grid_api = SimpleNamespace(grid_thresholds=pc.grid_thresholds, agg3=agg)
    tol = pc.SEL_TOL_MM
    keys = Z.all_keys(3)
    allowed = {K: ~np.isin(fold, sorted(K)) for K in keys}
    elig = {K: repl & allowed[K] for K in keys}
    if not (E.shape == (n, 30, 2) and Y0.shape == (n, 30, 2) and np.isfinite(E).all()):
        raise ValueError('error / S0 arrays')
    # ================================================================ C-med tables (shared strict path), residuals
    tables = AC.correction_tables(dev, E, keys, elig, strict_tables)
    strata10 = {K: P.build_prior(E, v0, day, rec, elig[K], 'P10')['strata'] for K in keys if len(K) <= 2}

    def et(K, k):
        return tables[Z.resid_key(K, fold[k])][k]
    R_of = {K: np.stack([E[k] - et(K, k) for k in range(n)]) for K in keys if len(K) <= 2}
    Rout = np.stack([R_of[frozenset({int(fold[k])})][k] for k in range(n)])
    Etil = np.stack([tables[frozenset({int(fold[k])})][k] for k in range(n)])
    Gc = Q.corr_gain(E, Etil)
    ext_gain = Q.corr_gain(E, external(v0)) if external is not None else None
    if observe is not None:
        observe('calibration', correction=Etil, residuals=R_of, outer_residual=Rout,
                speed_strata=strata10, allowed=allowed, eligible=elig)
    del tables, Etil
    rss_check('after_tables', chk)
    # ================================================================ ridge fits, BASEB (F0)
    fits = {}

    def fit(K, alpha):
        key = (K, alpha)
        if key not in fits:
            m = allowed[K] & repl
            fits[key] = Q.Ridge(X[m], R_of[K][m].reshape(-1, 60), alpha)
        return fits[key]

    def pred(K, alpha, idx):
        return fit(K, alpha).predict(X[idx]).reshape(-1, 30, 2)
    BASEB = {}
    for alpha in K5.ALPHAS_B:
        BASEB[alpha] = {a: np.zeros((n, 30, 2)) for a in range(N_FOLDS)}
    for a in range(N_FOLDS):
        tr = np.flatnonzero((fold != a) & repl)
        for alpha in K5.ALPHAS_B:
            ph = np.empty((len(tr), 30, 2))
            for b in range(N_FOLDS):
                if b == a:
                    continue
                mb = fold[tr] == b
                ph[mb] = pred(Z.model_key(a, b), alpha, tr[mb])
            for g_ in range(N_FOLDS):
                m = np.flatnonzero((fold == g_) & repl)
                BASEB[alpha][a][m] = ph[fold[tr] == g_] if g_ != a else pred(frozenset({a}), alpha, m)
    if observe is not None:
        observe('ridge', base=BASEB)
    # ================================================================ C, CG (F0)
    TOT, INC, ACT, PF = {'baseline': Gc}, {}, {}, {}
    incC = np.zeros(n); incCG = np.zeros(n); actCG = np.zeros(n, dtype=bool)
    PF['C|F0'], PF['CG|F0'] = [], []
    for a in folds_run:
        keep = keep_of(a)
        tr = np.flatnonzero((fold != a) & repl); te = np.flatnonzero((fold == a) & repl)
        Rtr = np.stack([R_of[Z.model_key(a, fold[k])][k] for k in tr])
        cC, cG = [], []
        for alpha in K5.ALPHAS_B:
            ph = BASEB[alpha][a][tr]
            for lam in K5.LAM_C_B:
                inc = np.zeros(n); inc[tr] = K5.c_outer(Rtr, ph, lam)
                cC.append({'lam': lam, 'alpha': alpha, 'U': agg(dev, inc, keep)['mean']})
            for lam in K5.LAM_GATED_B:
                p = lam * ph
                for c in Z.grid_candidates(grid_api, dev, W.gate_score(p), Q.corr_gain(Rtr, p), tr, keep):
                    c['lam'] = lam; c['alpha'] = alpha
                    cG.append(c)
        chC = Q.select_lam_alpha(cC)
        incC[te] = K5.c_outer(Rout[te], BASEB[chC['alpha']][a][te], chC['lam'])
        chG = K5.select_joint3(cG, tol)
        gi, ga, sc = K5.cg_outer(Rout[te], BASEB[chG['alpha']][a][te], chG['lam'], chG['tau'])
        incCG[te], actCG[te] = gi, ga
        if observe is not None:
            observe('direct_fold', outer=a, train=tr, test=te, c_candidates=cC,
                    cg_candidates=cG, c_chosen=chC, cg_chosen=chG, cg_score=sc, cg_acted=ga)
        PF['C|F0'].append({'outer_fold': a, 'chosen': {'alpha': chC['alpha'], 'lam': chC['lam'], 'inner_U': chC['U']}})
        PF['CG|F0'].append({'outer_fold': a, 'chosen': chG})
    TOT['C|F0'], INC['C|F0'], ACT['C|F0'] = Gc + incC, incC, repl.copy()
    TOT['CG|F0'], INC['CG|F0'], ACT['CG|F0'] = Gc + incCG, incCG, actCG
    rss_check('after_C_CG', chk)
    # ================================================================ pass 2: scoring then realisation (memory only)
    AB = [(a, alpha) for a in range(N_FOLDS) for alpha in K9.ALPHAS]
    ab_pos = {x: j for j, x in enumerate(AB)}
    a_of = np.array([a for a, _ in AB], dtype=np.int64)
    NA, N8 = len(AB), len(K9.LAM8)
    set_run = [j for j, (a, _) in enumerate(AB) if a in folds_run]
    pri_run = np.array([j * N8 + li for j in set_run for li in range(N8)], dtype=np.int64)
    ip_, il_ = pri_run // N8, pri_run % N8

    def base_of(k):
        return np.stack([BASEB[alpha][a][k] for a, alpha in AB])
    SS = {nm: (np.full((NA, N8, n), np.nan), np.full((NA, N8, n), -1, dtype=np.int64), np.full((NA, N8, n), np.nan))
          for nm in ('S', 'donor')}
    _G = {'acts': acts, 'donor': donor, 'base_of': base_of, 'R_of': R_of, 'fold': fold, 'a_p': a_of[ip_],
          'chunk': int(chunk), 'pri_run': pri_run}

    def store(res):
        k, s_, d_ = res
        for nm, v in (('S', s_), ('donor', d_)):
            for t in range(3):
                SS[nm][t][ip_, il_, k] = v[t]
    ks = [int(k) for k in r_idx]
    if workers > 1:
        import multiprocessing as mp
        with mp.get_context('fork').Pool(int(workers)) as pool:
            for cnt, res in enumerate(pool.imap(_p2, ks, chunksize=4)):
                store(res)
                if (cnt + 1) % 500 == 0:
                    log('pass 2 %d/%d windows' % (cnt + 1, n_rep))
                    rss_check('pass2', chk)
    else:
        for cnt, k in enumerate(ks):
            store(pass2_window(_G, k))
            if (cnt + 1) % 500 == 0:
                log('pass 2 %d/%d windows' % (cnt + 1, n_rep))
                rss_check('pass2', chk)
    _G = None
    rss_check('after_pass2', chk)

    # ================================================================ S, S_donor (s_arm / lam_keys)
    def s_arm(store_nm, chooser):
        act = np.zeros(n, dtype=bool); inc = np.zeros(n); jch = np.full(n, -1, dtype=np.int64); sels = []
        for a in folds_run:
            keep = keep_of(a)
            tr = r_idx[fold[r_idx] != a]; te = r_idx[fold[r_idx] == a]
            cands = []
            for alpha in K9.ALPHAS:
                for li, lam in enumerate(K9.LAM8):
                    p_ = ab_pos[(a, alpha)]
                    s_, u_ = SS[store_nm][0][p_, li], SS[store_nm][2][p_, li]
                    for c in Z.grid_candidates(grid_api, dev, s_[tr], u_[tr], tr, keep):
                        c['lam'] = lam; c['alpha'] = alpha
                        c['_x'] = (store_nm, alpha, li, lam)
                        cands.append(c)
            ch = chooser(cands)
            _, alpha, li, lam = ch['_x']
            p_ = ab_pos[(a, alpha)]
            s_, j_, u_ = (v_[p_, li] for v_ in SS[store_nm])
            on = te[np.isfinite(s_[te]) & (s_[te] > ch['tau'])]
            act[on] = True; inc[on] = u_[on]; jch[on] = j_[on]
            if observe is not None:
                observe('menu_fold', menu=store_nm, outer=a, train=tr, test=te, active=on,
                        candidates=cands, chosen=ch, cell=(p_, li))
            o = {k_: v_ for k_, v_ in ch.items() if k_ != '_x'}
            o['lam'] = lam_out(o['lam'])
            sels.append({'outer_fold': a, 'chosen': o})
        return act, inc, jch, sels
    actS, incS, jS, PF['S|F0'] = s_arm('S', lambda cs: K5.select_joint3(cs, tol))
    TOT['S|F0'] = Z.total_with_action(Gc, actS, incS); INC['S|F0'] = np.where(actS, incS, 0.0); ACT['S|F0'] = actS
    actD, incD, jD, PF['Sdonor|F0'] = s_arm('donor', lambda cs: K9.select_s(cs, tol))
    TOT['Sdonor|F0'] = Z.total_with_action(Gc, actD, incD); INC['Sdonor|F0'] = np.where(actD, incD, 0.0)
    ACT['Sdonor|F0'] = actD
    if observe is not None:
        observe('menu_grid', fit_cells=AB, scales=K9.LAM8,
                scores={name: values[0] for name, values in SS.items()},
                winners={name: values[1] for name, values in SS.items()})
    del SS
    rss_check('after_S', chk)
    # ================================================================ N1-N6 (F0)
    n6fit = {K: K9.n6_fit(R_of[K][elig[K]], strata10[K][elig[K]]) for K in keys if len(K) <= 2}
    chk['N6_layers_per_exclusion_set'] = {'min': int(min(len(v_) for v_ in n6fit.values())),
                                          'max': int(max(len(v_) for v_ in n6fit.values()))}
    fcache = {}

    def fields(arm, a, alpha):
        key = (arm, a, alpha)
        if key not in fcache:
            rh = BASEB[alpha][a][r_idx]
            if arm in ('N1', 'N3', 'N4'):
                u = rh if arm == 'N1' else (K9.n3_field(rh) if arm == 'N3' else
                                            np.stack([K9.n4_field(rh[j], acts[int(k)]['M6'], acts[int(k)]['k0'])
                                                      for j, k in enumerate(r_idx)]))
                fcache[key] = {'u': u, 'g': W.gate_score(rh)}
            elif arm in ('N2', 'N5'):
                fcache[key] = {'rh': rh}
            else:
                V = np.zeros((n_rep, 30, 2)); mk = np.zeros(n_rep); has = np.zeros(n_rep, dtype=bool)
                for g_ in range(N_FOLDS):
                    K = Z.model_key(a, g_)
                    m = np.flatnonzero(fold[r_idx] == g_)
                    V[m], mk[m], has[m] = K9.n6_lookup(n6fit[K], strata10[K][r_idx[m]])
                fcache[key] = {'V': V, 'mk': mk, 'has': has, 'ip': K9.n6_inner(rh, V)}
        return fcache[key]

    def corr(arm, a, alpha, prm, sel_):
        F = fields(arm, a, alpha)
        if arm in ('N1', 'N3', 'N4'):
            c, ok = K9.step_corr(F['u'][sel_], prm['p'])
            return c, K9.gate_nan(F['g'][sel_], ok)
        if arm == 'N2':
            c, ok = K9.n2_corr(F['rh'][sel_], prm['p'])
            return c, K9.gate_nan(W.gate_score(F['rh'][sel_]), ok)
        if arm == 'N5':
            c, sd_, ok = K9.n5_corr(F['rh'][sel_], prm['lam'], prm['b'])
            return c, K9.gate_nan(sd_, ok)
        c, aip, ok = K9.n6_corr(F['ip'][sel_], F['V'][sel_], F['mk'][sel_], F['has'][sel_], prm['p'])
        return c, K9.gate_nan(aip, ok)
    grids = {nm: [{'p': s} for s in K9.STEPS] for nm in ('N1', 'N2', 'N3', 'N4')}
    grids['N5'] = [{'lam': lam, 'b': b} for lam in K9.LAM8 for b in K9.STEPS]
    grids['N6'] = [{'p': kp} for kp in K9.KAPPAS]
    forced = {}
    n6 = {}                                                   # per a: chosen row, its 12 rows, tr / te
    c6_out = np.zeros((n, 30, 2))
    for full_nm in N_ARMS:
        arm = full_nm.split('|')[0]
        chooser = K9.select_n5 if arm == 'N5' else K9.select_step
        inc = np.zeros(n); act = np.zeros(n, dtype=bool); sels = []; nforced = 0
        for a in folds_run:
            keep = keep_of(a)
            tr = np.flatnonzero((fold != a) & repl); te = np.flatnonzero((fold == a) & repl)
            Rtr = np.stack([R_of[Z.model_key(a, fold[k])][k] for k in tr])
            ptr, pte = pos_r[tr], pos_r[te]
            cands = []
            for alpha in K9.ALPHAS:
                for prm in grids[arm]:
                    c, sc = corr(arm, a, alpha, prm, ptr)
                    for cd in Z.grid_candidates(grid_api, dev, sc, Q.corr_gain(Rtr, c), tr, keep):
                        cd['alpha'] = alpha
                        cd.update(prm)
                        cands.append(cd)
            ch = chooser(cands, tol)
            c, sc = corr(arm, a, ch['alpha'], ch, pte)
            gi, ga = W.gated(Q.corr_gain(Rout[te], c), sc, ch['tau'])
            inc[te], act[te] = gi, ga
            nforced += int(np.sum(~np.isfinite(sc)))
            if observe is not None:
                observe('n_fold', arm=full_nm, outer=a, train=tr, test=te,
                        candidates=cands, chosen=ch, score=sc, acted=ga, correction=c)
            sels.append({'outer_fold': a, 'chosen': dict(ch)})
            if arm == 'N6':
                c6_out[te] = np.where(ga[:, None, None], c, 0.0)
                rows = [cd for cd in cands if cd['alpha'] == ch['alpha'] and cd['p'] == ch['p']]
                n6[a] = {'ch': ch, 'rows': rows, 'tr': tr, 'te': te, 'Rtr': Rtr, 'ptr': ptr, 'pte': pte, 'keep': keep,
                         'c': c, 'sc': sc}
            rss_check('N_%s_a%d' % (arm, a), chk)
        TOT[full_nm], INC[full_nm], ACT[full_nm] = Gc + inc, inc, act
        PF[full_nm] = sels
        forced[full_nm] = nforced
    chk['N_forced_not_acting_outer_windows'] = forced
    # ================================================================ N6-1se (addendum 04 not frozen)
    if n6_1se_units is not None:
        inc1 = np.zeros(n); act1 = np.zeros(n, dtype=bool); sels1 = []
        for a in folds_run:
            x = n6[a]; ch = x['ch']; tr, te = x['tr'], x['te']
            ci, sci = corr('N6', a, ch['alpha'], ch, x['ptr'])
            gii, gai = W.gated(Q.corr_gain(x['Rtr'], ci), sci, ch['tau'])
            z = np.zeros(n); z[tr] = gii
            zu = n6_1se_units(dev, z, x['keep'])
            D = int(len(zu))
            if D < 2:
                raise N6SEStop('N6-1se: outer fold %d has D = %d units (< 2)' % (a, D))
            se = float(np.std(zu, ddof=1) / math.sqrt(D))
            if len(x['rows']) != 12:
                raise RuntimeError('N6-1se: expected the 12 P6 rows of (alpha*, kappa*), got %d' % len(x['rows']))
            ch1 = select_1se(x['rows'], ch['U'], se)
            gi1, ga1 = W.gated(Q.corr_gain(Rout[te], x['c']), x['sc'], ch1['tau'])
            inc1[te], act1[te] = gi1, ga1
            if observe is not None:
                observe('n6_1se_fold', outer=a, train=tr, test=te,
                        inherited_rows=x['rows'], chosen=ch1, score=x['sc'], acted=ga1,
                        n6_train_correction=ci, n6_train_score=sci, n6_train_acted=gai)
            o = dict(ch1)
            o.update({'U_star': ch['U'], 'tau_star': ch['tau'], 'SE': se, 'D_units': D,
                      'agg_z_equals_U_star': bool(agg(dev, z, x['keep'])['mean'] == ch['U']), 'flag': UNFROZEN})
            sels1.append({'outer_fold': a, 'chosen': o})
        TOT['N6-1se'], INC['N6-1se'], ACT['N6-1se'] = Gc + inc1, inc1, act1
        PF['N6-1se'] = sels1
    # ================================================================ M1, M2 (outer only, no tuning)
    incM1 = np.zeros(n); actM1 = np.zeros(n, dtype=bool)
    incM2 = np.zeros(n); actM2 = np.zeros(n, dtype=bool); n_m1_g0 = 0; n_m2_nodonor = 0
    act6 = ACT['N6|F0']
    for a in folds_run:
        ch = n6[a]['ch']
        te = np.flatnonzero((fold == a) & repl)
        pte = pos_r[te]
        F = fields('N6', a, ch['alpha'])
        rh = BASEB[ch['alpha']][a][te]
        on6 = act6[te]
        g_ = W.gate_score(rh)
        use = on6 & (g_ > 0)
        n_m1_g0 += int(np.sum(on6 & ~(g_ > 0)))
        cM1 = np.where(use[:, None, None], (ch['p'] * (F['mk'][pte] / np.where(use, g_, 1.0)))[:, None, None] * rh, c6_out[te])
        cM1 = np.where(on6[:, None, None], cM1, 0.0)
        incM1[te] = np.where(on6, Q.corr_gain(Rout[te], cM1), 0.0); actM1[te] = on6
        dte = donor[te]
        hasd = dte >= 0
        n_m2_nodonor += int(np.sum(~hasd))
        rhd = np.zeros((len(te), 30, 2))
        rhd[hasd] = BASEB[ch['alpha']][a][dte[hasd]]
        ip2 = K9.n6_inner(rhd, F['V'][pte])
        c2, aip2, ok2 = K9.n6_corr(ip2, F['V'][pte], F['mk'][pte], F['has'][pte] & hasd, ch['p'])
        sc2 = K9.gate_nan(aip2, ok2)
        gi2, ga2 = W.gated(Q.corr_gain(Rout[te], c2), sc2, ch['tau'])
        incM2[te], actM2[te] = gi2, ga2
        if observe is not None:
            observe('m_fold', outer=a, test=te, n6_chosen=ch,
                    m1_acted=on6, m1_correction=cM1,
                    m2_score=sc2, m2_acted=ga2, m2_correction=c2)
    TOT['M1'], INC['M1'], ACT['M1'] = Gc + incM1, incM1, actM1
    TOT['M2'], INC['M2'], ACT['M2'] = Gc + incM2, incM2, actM2
    chk['M1_acted_with_g_rhat_0_kept_c6'] = n_m1_g0
    chk['M2_windows_without_donor'] = n_m2_nodonor
    if _debug is not None:
        _debug.update(BASEB=BASEB, fields=fields, act6=act6, c6_out=c6_out, n6=n6, Rout=Rout, donor=donor, pos_r=pos_r)
    else:
        del fcache
    rss_check('end', chk)
    return SimpleNamespace(baseline=Gc, external=ext_gain, totals=TOT, increments=INC, acted=ACT, per_fold=PF,
                           s_choice=jS, donor_choice=jD, checks=chk)
