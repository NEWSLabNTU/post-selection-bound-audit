"""CL259 driver (241): SPEC_CL259_v1_2.md (bcb272bb...) sections 1-6.  Based on cl253_run.py (d3890ade...).

One process, three systems.  Per system:
  pass 1  truth once (H5Truth, check_split first) + every ledger shard: S0 Top-1, S0 summary, F1 block, the six native
          modes; the Top-1 trajectories of all actions of every replaceable window are kept in memory (float64, as
          cl240_core.top1_xy returns them) for pass 2 and for the donor menus of S_donor.
  memory  C-med (P10) correction, residuals (CL245 rule), ridge fits, the CL253 section-3 C / CG selections for F0
          (same code lines as cl253_run.py) -> section-1 regression part 1.
  pass 2  no file access: swap scores of every replaceable window (cl259_core.window_scores) and realized gains.
          -> S(F0) as in CL253 -> section-1 regression part 2.
  then    N1-N6 (F0), N1 / N4 (F1), S+, S_dir, S+_cheap, S_donor, S_perm, S_rand58, aggregation, readings.
Nothing is written unless the regression passes for all three systems.  e, r and truth coordinates stay in memory.
"""
import argparse
import csv
import hashlib
import json
import math
import os
import sys
import time

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import cl240_core as C  # noqa: E402
import cl243_core as P  # noqa: E402
import cl244_core as Q  # noqa: E402
import cl244_run as R244  # noqa: E402
import cl245_core as Z  # noqa: E402
import cl245_run as R245  # noqa: E402
import cl248_core as W  # noqa: E402
import cl253_core as K5  # noqa: E402
import cl253_run as R253  # noqa: E402
import cl259_core as K9  # noqa: E402

N_FOLDS = 5
TOL_LABEL_MM = 1e-6
RSS_LIMIT_GB = 12.0
REG_COLS = ('baseline', 'C|F0', 'CG|F0', 'S|F0')
BOUND = ('cl248_run.py', 'cl248_core.py', 'cl245_run.py', 'cl245_core.py', 'cl244_run.py', 'cl244_core.py',
         'cl243_core.py', 'cl240_core.py', 'cl240_run.py', 'cl247_core.py', 'cl253_run.py', 'cl253_core.py')
HOOKS = ('donor_self', 'perm_identity', 'rand_full', 'splus_grid8')
S_ARMS = ('S+|F0', 'Sdir|F0', 'S+cheap|F0', 'Sdonor|F0', 'Sperm|F0', 'Srand58|F0')
N_F0 = tuple('%s|F0' % nm for nm in K9.N_ARMS)
N_F1 = ('N1|F1', 'N4|F1')


class RegressionStop(RuntimeError):
    pass


def rss_gb():
    """Resident set size of this process in GB (Linux /proc); None where unavailable."""
    try:
        with open('/proc/self/status') as f:
            for line in f:
                if line.startswith('VmRSS:'):
                    return float(line.split()[1]) / 1048576.0
    except OSError:
        return None
    return None


def lam_out(v):
    return 'dir' if v == K9.DIR else v


def run(cfg, out_dir, log):
    from cl131 import ledger as L
    from cl131 import scoring as SC
    from cl131 import cache_build as CB
    from cl131.common import tools_sha256
    started = time.strftime('%Y-%m-%d %H:%M:%S %z')
    if os.path.exists(out_dir):
        raise SystemExit('%s exists' % out_dir)
    PC, RP, dev, lab, rep, fchecks = R244.load_env(cfg)
    from cl162 import features_v1 as FV
    if tools_sha256() != cfg['tools_sha256']:
        raise RuntimeError('tools_sha256')
    for f, want in cfg['bound_code_sha256'].items():
        if R244.sha256_file(os.path.join(HERE, f)) != want:
            raise RuntimeError('bound code %s differs from the spec table' % f)
    dry = cfg.get('dryrun')
    hooks = {h: bool(cfg.get('test_hooks', {}).get(h)) for h in HOOKS}
    if any(hooks.values()) and not cfg.get('synthetic_test'):
        raise RuntimeError('test hooks are for the synthetic-data test only')
    checks = {'inputs': fchecks, 'systems': {}, 'test_hooks': hooks}
    n = dev.n
    wids = list(dev.window_id)
    fold, day, rec, v0, repl = dev.fold, dev.day, dev.rec, dev.v0, dev.repl
    r_idx = np.flatnonzero(repl)
    n_rep = int(len(r_idx))
    pos_r = np.full(n, -1, dtype=np.int64); pos_r[r_idx] = np.arange(n_rep)
    with open(os.path.join(cfg['features'], 'eval_windows.csv'), newline='', encoding='utf-8') as f:
        ev = {r['window_id']: r for r in csv.DictReader(f)}
    Nw = np.array([int(ev[w]['N_w']) for w in wids], dtype=np.float64)
    Lw = dev.L.astype(np.float64)
    keys = Z.all_keys(3)
    allowed = {K: ~np.isin(fold, sorted(K)) for K in keys}
    elig = {K: repl & allowed[K] for K in keys}
    tier_p3 = P.stratum_p3(v0)
    # ---------------- label-free pairings (the same for the three systems)
    i0 = R245.i0_of(cfg, dev)
    donor = K9.first_donor(tier_p3, day, v0, wids, repl)
    partner = K9.perm_partner(fold, tier_p3, repl)
    subset = {int(k): K9.rand_subset(int(k), C.K * int(dev.L[k])) for k in r_idx}
    if hooks['donor_self']:
        donor[r_idx] = r_idx
    if hooks['perm_identity']:
        partner[r_idx] = r_idx
    if hooks['rand_full']:
        subset = {int(k): np.arange(C.K * int(dev.L[k]), dtype=np.int64) for k in r_idx}
    n_sub = np.zeros(n, dtype=np.int64)
    for k in r_idx:
        n_sub[k] = len(subset[int(k)])
    counts = {'replaceable_windows': n_rep, 'S_donor_empty_pool_windows': int(np.sum(repl & (donor < 0))),
              'S_perm_list_length_1_windows': int(np.sum(repl & (partner < 0))),
              'S_rand58_windows_with_all_swaps': int(np.sum(repl & (n_sub == C.K * dev.L))),
              'S_rand58_subset_size': {'min': int(n_sub[r_idx].min()), 'max': int(n_sub[r_idx].max()),
                                       'mean': float(n_sub[r_idx].mean())}}
    # ---------------- stored references for the section-1 regression
    ref_tot = {}
    for sysv in PC.SYSTEMS:
        with open(cfg['cl253_per_window'][str(sysv)], newline='', encoding='utf-8') as f:
            rows = list(csv.DictReader(f))
        if [r['window_id'] for r in rows] != wids:
            raise RuntimeError('CL253 per-window file: window order')
        ref_tot[sysv] = {c: np.array([float(r['B|total|' + c]) for r in rows]) for c in REG_COLS}
    regression = {'reference': 'CL253 v1 dry_out' if dry else 'CL253 real out', 'systems': {}}

    AB = [(a, alpha) for a in range(N_FOLDS) for alpha in K9.ALPHAS]           # the 25 (outer fold, alpha) settings
    ab_pos = {x: j for j, x in enumerate(AB)}
    a_of = np.array([a for a, _ in AB], dtype=np.int64)
    NL, N8 = len(K9.LAM_PLUS), len(K9.LAM8)
    full_fw = np.where(repl, 1 + C.K * Lw, 1.0)
    FW = {'one': np.ones(n), 'full': full_fw, 'cheap': np.where(repl, 28 + Lw, 1.0),
          'rand': np.where(repl, 1.0 + n_sub, 1.0)}

    def fwd(v_):
        return {'median_all': float(np.median(v_)), 'mean_all': float(v_.mean()),
                'median_replaceable': float(np.median(v_[repl])), 'mean_replaceable': float(v_[repl].mean())}

    out = {'systems': {}, 'average': {}, 'per_fold': {}}
    keep_sys = {}
    ydig = None
    for si, sysv in enumerate(PC.SYSTEMS):
        sd = [x for x in cfg['seeds'] if int(x['system']) == sysv][0]
        lrows = L._ledger_rows(sd['ledger'])
        if sorted(lrows) != wids:
            raise RuntimeError('ledger windows')
        # ================================================================ pass 1: truth + every shard
        log('[cl259] %d pass 1' % sysv)
        truth = None
        if not dry:
            with open(sd['unlock'], encoding='utf-8') as f:
                truth = SC.H5Truth('dev', cfg['h5'], cfg['cache'], 'scoring', json.load(f))
        E = np.empty((n, 30, 2)); Y0 = np.empty((n, 30, 2)); S0S = np.empty((n, 15))
        F1X = np.empty((n, 122))
        M6 = np.empty((n, 6, 30, 2)); K0 = np.empty(n, dtype=np.int64)
        YALL, KIND = {}, {}
        n_act_kept = 0
        hy = hashlib.sha256()
        t0 = time.time()
        for k, w in enumerate(wids):
            arrays, side = L.load_shard(sd['ledger'], lrows[w])
            kind = np.asarray(arrays['a_type']).astype(np.int64)
            s0 = int(np.flatnonzero(kind == C.A_S0)[0])
            yy, kk = C.top1_xy(arrays['traj'][s0:s0 + 1], arrays['probs'][s0:s0 + 1])
            Y0[k] = yy[0]
            S0S[k] = Q.s0_summary(arrays['traj'][s0], arrays['probs'][s0])
            F1X[k] = W.f1_extra(arrays['traj'][s0], arrays['probs'][s0])
            Mk = np.asarray(arrays['traj'][s0])[:, :30, :2].astype(np.float64)
            k0 = int(kk[0])
            if not np.array_equal(yy[0], Mk[k0]):
                raise RuntimeError('%s: S0 Top-1 trajectory differs from native mode k0' % w)
            M6[k], K0[k] = Mk, k0
            if repl[k]:
                Y, _ = C.top1_xy(arrays['traj'], arrays['probs'])
                sw = kind == C.A_REP
                Lk = int(dev.L[k])
                o_l = np.asarray(arrays['o_slot'])[sw].astype(np.int64); i_l = np.asarray(arrays['i_index'])[sw].astype(np.int64)
                if not (np.array_equal(o_l, np.repeat(np.arange(1, C.K + 1), Lk)) and np.array_equal(i_l, np.tile(np.arange(Lk), C.K))):
                    raise RuntimeError('%s: swap order' % w)
                if not np.array_equal(Y[s0], Y0[k]):
                    raise RuntimeError('%s: S0 row' % w)
                YALL[k], KIND[k] = Y, kind
                n_act_kept += len(Y)
            if dry:
                tt = np.arange(1, 31)[:, None] / 30.0
                y = np.round(Y0[k], 0) + tt * np.array([0.4 + 0.01 * (k % 7), -0.3])
            else:
                gt, mask = truth.get(w)
                if not np.asarray(mask)[:30].astype(bool).all():
                    raise RuntimeError('scoring frames')
                y = np.asarray(gt, dtype=np.float64)[:30, :2]
            hy.update(np.ascontiguousarray(y).tobytes())
            E[k] = Y0[k] - y
        gate = {'dryrun': True} if dry else truth.gate
        del truth
        if ydig is None:
            ydig = hy.hexdigest()
        elif hy.hexdigest() != ydig and not dry:
            raise RuntimeError('truth differs across systems')
        rss1 = rss_gb()
        chk = {'truth_gate': gate, 'pass1_seconds': round(time.time() - t0, 1), 'truth_identical_to_first': hy.hexdigest() == ydig,
               'actions_kept_in_memory': n_act_kept, 'kept_top1_gb': n_act_kept * 480 / 2.0 ** 30, 'rss_gb_after_pass1': rss1}
        if rss1 is not None and rss1 > RSS_LIMIT_GB:
            raise RuntimeError('resident memory %.1f GB exceeds %.0f GB' % (rss1, RSS_LIMIT_GB))
        # ================================================================ etilde (C-med P10), residuals (CL245 code path)
        pri10 = {K: P.build_prior(E, v0, day, rec, elig[K], 'P10') for K in keys}
        pri3 = {K: P.build_prior(E, v0, day, rec, elig[K], 'P3') for K in keys}
        MED = {}
        fb = 0
        for K in keys:
            p = pri10[K]
            meds = {s: Q.stratum_median(E, np.flatnonzero(elig[K] & (p['strata'] == s))) for s in p['prior']}
            arr = np.empty((n, 30, 2))
            for k in range(n):
                s = int(p['strata'][k])
                if s in p['prior']:
                    arr[k] = meds[s]
                else:
                    fb += 1
                    q = pri3[K]; s3 = int(q['strata'][k])
                    arr[k] = Q.stratum_median(E, np.flatnonzero(elig[K] & (q['strata'] == s3)))
            MED[K] = arr
        chk['etilde_empty_layer_fallbacks'] = fb

        def et(K, k):
            return MED[Z.resid_key(K, fold[k])][k]
        R_of = {K: np.stack([E[k] - et(K, k) for k in range(n)]) for K in keys if len(K) <= 2}
        Rout = np.stack([R_of[frozenset({int(fold[k])})][k] for k in range(n)])
        Etil = np.stack([MED[frozenset({int(fold[k])})][k] for k in range(n)])
        Gc = Q.corr_gain(E, Etil)
        Ytruth = Y0 - E
        # ---------------- baseline vs CL244 and CL253 (section 1)
        with open(cfg['cl244_per_window'][str(sysv)], newline='', encoding='utf-8') as f:
            g244 = np.array([float(r['gain|C-med|P10']) for r in csv.DictReader(f)])
        reg = {'Gc_vs_CL244_gain|C-med|P10_bitwise': bool(np.array_equal(Gc, g244)),
               'total|baseline_bitwise': bool(np.array_equal(Gc, ref_tot[sysv]['baseline']))}
        regression['systems'][str(sysv)] = reg
        if not reg['total|baseline_bitwise'] or (not dry and not reg['Gc_vs_CL244_gain|C-med|P10_bitwise']):
            raise RegressionStop(json.dumps(regression, sort_keys=True))
        # ================================================================ feature sets, ridge fits
        Xb, dfeat = R245.features(cfg, dev, FV, CB, Nw, Lw, S0S)
        F0 = Xb['rep']
        X = {'F0': F0, 'F1': np.column_stack([F0, F1X])}
        chk['n_features'] = {k_: int(v_.shape[1]) for k_, v_ in X.items()}
        chk['ego_features_vs_feature_table_max_abs_diff'] = dfeat
        fits = {}

        def fit(fs, K, alpha):
            key = (fs, K, alpha)
            if key not in fits:
                m = allowed[K] & repl
                fits[key] = Q.Ridge(X[fs][m], R_of[K][m].reshape(-1, 60), alpha)
            return fits[key]

        def pred(fs, K, alpha, idx):
            return fit(fs, K, alpha).predict(X[fs][idx]).reshape(-1, 30, 2)
        per_fold = {}

        def keep_of(a):
            return dev.days_mask(set(range(len(dev.day_names))) - dev.fold_days(a))
        # ================================================================ CL253 section 3 (B): rhat for F0 and F1; C and CG for F0
        BASEB, CincB, CGB, selB = {}, {}, {}, {}
        b_ok = True
        for fs in ('F0', 'F1'):
            for alpha in K5.ALPHAS_B:
                BASEB[(fs, alpha)] = {a: np.zeros((n, 30, 2)) for a in range(N_FOLDS)}
            CincB[fs] = np.zeros(n)
            CGB[fs] = {'inc': np.zeros(n), 'act': np.zeros(n, dtype=bool), 'score': np.full(n, np.nan)}
            selB[fs] = []
            Cpred = np.zeros((n, 30, 2))
            for a in range(N_FOLDS):
                keep = keep_of(a)
                tr = np.flatnonzero((fold != a) & repl); te = np.flatnonzero((fold == a) & repl)
                Rtr = np.stack([R_of[Z.model_key(a, fold[k])][k] for k in tr])
                cC, cG = [], []
                for alpha in K5.ALPHAS_B:
                    ph = np.empty((len(tr), 30, 2))
                    for b in range(N_FOLDS):
                        if b == a:
                            continue
                        mb = fold[tr] == b
                        ph[mb] = pred(fs, Z.model_key(a, b), alpha, tr[mb])
                    for g_ in range(N_FOLDS):
                        m = np.flatnonzero((fold == g_) & repl)
                        BASEB[(fs, alpha)][a][m] = ph[fold[tr] == g_] if g_ != a else pred(fs, frozenset({a}), alpha, m)
                    if fs != 'F0':
                        continue
                    for lam in K5.LAM_C_B:
                        inc = np.zeros(n); inc[tr] = K5.c_outer(Rtr, ph, lam)
                        cC.append({'lam': lam, 'alpha': alpha, 'U': PC.agg3(dev, inc, keep)['mean']})
                    for lam in K5.LAM_GATED_B:
                        p = lam * ph
                        for c in Z.grid_candidates(PC, dev, W.gate_score(p), Q.corr_gain(Rtr, p), tr, keep):
                            c['lam'] = lam; c['alpha'] = alpha
                            cG.append(c)
                if fs != 'F0':
                    continue
                chC = Q.select_lam_alpha(cC)
                base_te = BASEB[(fs, chC['alpha'])][a][te]
                CincB[fs][te] = K5.c_outer(Rout[te], base_te, chC['lam'])
                Cpred[te] = chC['lam'] * base_te
                b_ok &= bool(np.array_equal(K5.cg_outer(Rout[te], base_te, chC['lam'], -math.inf)[0], CincB[fs][te]))
                chG = K5.select_joint3(cG, PC.SEL_TOL_MM)
                gi, ga, sc = K5.cg_outer(Rout[te], BASEB[(fs, chG['alpha'])][a][te], chG['lam'], chG['tau'])
                CGB[fs]['inc'][te], CGB[fs]['act'][te], CGB[fs]['score'][te] = gi, ga, sc
                selB[fs].append({'outer_fold': a, 'C': {'alpha': chC['alpha'], 'lam': chC['lam'], 'inner_U': chC['U']}, 'CG': chG})
            CGB[fs]['Cscore'] = W.gate_score(Cpred)
        chk['B_single_alpha_lambda_tau_minus_inf_CG_equals_C'] = b_ok
        if not b_ok:
            raise RuntimeError('section 3: CG / C identity check failed')
        # ---- section 1, part 1 (before pass 2): C|F0, CG|F0
        TOT = {'baseline': Gc, 'C|F0': Gc + CincB['F0'], 'CG|F0': Gc + CGB['F0']['inc']}
        for c in ('C|F0', 'CG|F0'):
            reg['total|%s_bitwise' % c] = bool(np.array_equal(TOT[c], ref_tot[sysv][c]))
        if not all(reg[k_] for k_ in reg if k_ != 'Gc_vs_CL244_gain|C-med|P10_bitwise'):
            raise RegressionStop(json.dumps(regression, sort_keys=True))
        # ================================================================ pass 2: swap scores (memory only)
        log('[cl259] %d pass 2' % sysv)

        def base_of(k):
            return np.stack([BASEB[('F0', alpha)][a][k] for a, alpha in AB])
        SH = {'S': NL, 'cheap': NL, 'rand': N8, 'donor': N8, 'perm': N8}
        SS = {nm: (np.full((len(AB), nl, n), np.nan), np.full((len(AB), nl, n), -1, dtype=np.int64), np.full((len(AB), nl, n), np.nan))
              for nm, nl in SH.items()}
        for nm in ('Sdir', 'cheapdir'):
            SS[nm] = (np.full((len(AB), 1, n), np.nan), np.full((len(AB), 1, n), -1, dtype=np.int64), np.full((len(AB), 1, n), np.nan))
        mx = {'label_D': 0.0}
        t0 = time.time()
        for cnt, k in enumerate(r_idx):
            k = int(k)
            Y, kind = YALL[k], KIND[k]
            s0 = int(np.flatnonzero(kind == C.A_S0)[0])
            sw = kind == C.A_REP
            wi = int(dev.widx[k]); a0, M = int(dev.row_off[wi]), int(dev.n_rows[wi])
            Draw = C.gains(Y, s0, Ytruth[k])
            mx['label_D'] = max(mx['label_D'], float(np.max(np.abs(Draw[sw] - lab['D'][si, 0, a0:a0 + M]))))
            g = int(fold[k])
            res5 = np.stack([R_of[Z.model_key(a, g)][k] for a in range(N_FOLDS)])
            Dc = K9.window_realized(Y, s0, sw, res5)                              # (5, m): realized D_c per outer fold
            Yc = Q.cheap_Y(Y, sw, s0, int(dev.L[k]), C.K - 1, int(i0[k]))
            dn = None
            if donor[k] >= 0:
                d = int(donor[k])
                kd = KIND[d]
                dn = (YALL[d], int(np.flatnonzero(kd == C.A_S0)[0]), kd == C.A_REP)
            pb = base_of(int(partner[k])) if partner[k] >= 0 else None
            sc = K9.window_scores(Y, s0, sw, base_of(k), subset[k], cheap=Yc, donor=dn, perm_base=pb)
            if dn is not None:
                Dd = K9.window_realized(dn[0], dn[1], dn[2], res5)                 # donor menu, this window's residual
            for nm, (s_, j_) in sc.items():
                if s_.ndim == 1:
                    s_, j_ = s_[:, None], j_[:, None]
                real = (Dd if nm == 'donor' else Dc)[a_of[:, None], j_]
                SS[nm][0][:, :, k], SS[nm][1][:, :, k], SS[nm][2][:, :, k] = s_, j_, real
            if (cnt + 1) % 500 == 0:
                log('[cl259]   pass 2 %d windows %.0f s' % (cnt + 1, time.time() - t0))
        chk.update(pass2_seconds=round(time.time() - t0, 1), max_abs_diff=mx, rss_gb_after_pass2=rss_gb(),
                   n_scores_per_window={nm: int(v_[0].shape[0] * v_[0].shape[1]) for nm, v_ in SS.items()})
        if not dry and mx['label_D'] > TOL_LABEL_MM:
            raise RuntimeError('label reconciliation %r' % mx)

        def s_arm(keys_of_a, chooser):
            """keys_of_a(a) -> [(store name, alpha, lam index or None for a direction store, lam value)]."""
            act = np.zeros(n, dtype=bool); inc = np.zeros(n); prd = np.zeros(n); jch = np.full(n, -1, dtype=np.int64); sels = []
            for a in range(N_FOLDS):
                keep = keep_of(a)
                tr = r_idx[fold[r_idx] != a]; te = r_idx[fold[r_idx] == a]
                cands = []
                for x in keys_of_a(a):
                    nm, alpha, li, lam = x
                    p_ = ab_pos[(a, alpha)]
                    s_, u_ = SS[nm][0][p_, li or 0], SS[nm][2][p_, li or 0]
                    for c in Z.grid_candidates(PC, dev, s_[tr], u_[tr], tr, keep):
                        c['lam'] = lam; c['alpha'] = alpha
                        c['_x'] = x
                        cands.append(c)
                ch = chooser(cands)
                nm, alpha, li, lam = ch['_x']
                p_ = ab_pos[(a, alpha)]
                s_, j_, u_ = (v_[p_, li or 0] for v_ in SS[nm])
                on = te[np.isfinite(s_[te]) & (s_[te] > ch['tau'])]
                act[on] = True; inc[on] = u_[on]; prd[on] = s_[on]; jch[on] = j_[on]
                o = {k_: v_ for k_, v_ in ch.items() if k_ != '_x'}
                o['lam'] = lam_out(o['lam'])
                sels.append({'outer_fold': a, 'chosen': o})
            return act, inc, prd, jch, sels

        def lam_keys(store, lams, dstore=None):
            def f(a):
                ks = [(store, alpha, li, lam) for alpha in K9.ALPHAS for li, lam in enumerate(lams)]
                if dstore is not None:
                    ks += [(dstore, alpha, None, K9.DIR) for alpha in K9.ALPHAS]
                return ks
            return f

        def choose_s(cs):
            return K9.select_s(cs, PC.SEL_TOL_MM)
        # ---- section 1, part 2: S|F0 exactly as CL253 (the 8 lambda values up to 2.0)
        actS, incS, prdS, jS, selsS = s_arm(lam_keys('S', K9.LAM8), lambda cs: K5.select_joint3(cs, PC.SEL_TOL_MM))
        TOT['S|F0'] = Z.total_with_action(Gc, actS, incS)
        for c in REG_COLS:
            reg['total|%s_bitwise' % c] = bool(np.array_equal(TOT[c], ref_tot[sysv][c]))
        reg['all_identical'] = bool(all(reg[k_] for k_ in reg if k_ != 'Gc_vs_CL244_gain|C-med|P10_bitwise') and
                                    (bool(dry) or reg['Gc_vs_CL244_gain|C-med|P10_bitwise']))
        if not reg['all_identical']:
            raise RegressionStop(json.dumps(regression, sort_keys=True))
        log('[cl259] %d section-1 regression passed' % sysv)
        # ================================================================ new quantities of this system
        ARM, ACT, PW = {}, {}, {'fold': fold.astype(np.int64), 'replaceable': repl.astype(np.int64)}

        def add_arm(nm, tot, inc, act, fw, pred_=None):
            g_ = inc[act]
            o = R245.qblock(rep, tot, inc, act, pred_, rep.delta, n)
            o['mean_gain_on_acted'] = {'value': float(g_.mean()) if act.any() else math.nan}
            o['win_rate_on_acted'] = {'value': float((g_ > 0).mean()) if act.any() else math.nan}
            o['rate_of_replaceable'] = {'value': float(act.sum()) / n_rep}
            o['forwards'] = fwd(FW[fw])
            ARM[nm], TOT[nm], ACT[nm] = o, tot, act
        add_arm('C|F0', TOT['C|F0'], CincB['F0'], repl.copy(), 'one', CGB['F0']['Cscore'])
        add_arm('CG|F0', TOT['CG|F0'], CGB['F0']['inc'], CGB['F0']['act'], 'one', CGB['F0']['score'])
        add_arm('S|F0', TOT['S|F0'], np.where(actS, incS, 0.0), actS, 'full', prdS)
        selsB = [dict(selB['F0'][a], S=selsS[a]['chosen']) for a in range(N_FOLDS)]
        per_fold['C|F0'] = [{'outer_fold': a, 'chosen': selsB[a]['C']} for a in range(N_FOLDS)]
        per_fold['CG|F0'] = [{'outer_fold': a, 'chosen': selsB[a]['CG']} for a in range(N_FOLDS)]
        per_fold['S|F0'] = selsS
        # ---------------- section 3: extended selection arms and controls
        lams_plus = K9.LAM8 if hooks['splus_grid8'] else K9.LAM_PLUS
        sdefs = {'S+|F0': (lam_keys('S', lams_plus, None if hooks['splus_grid8'] else 'Sdir'), 'full'),
                 'Sdir|F0': (lambda a: [('Sdir', alpha, None, K9.DIR) for alpha in K9.ALPHAS], 'full'),
                 'S+cheap|F0': (lam_keys('cheap', K9.LAM_PLUS, 'cheapdir'), 'cheap'),
                 'Sdonor|F0': (lam_keys('donor', K9.LAM8), 'one'),
                 'Sperm|F0': (lam_keys('perm', K9.LAM8), 'full'),
                 'Srand58|F0': (lam_keys('rand', K9.LAM8), 'rand')}
        JCH = {}
        for nm in S_ARMS:
            act, inc, prd, jch, sels = s_arm(sdefs[nm][0], choose_s)
            add_arm(nm, Z.total_with_action(Gc, act, inc), np.where(act, inc, 0.0), act, sdefs[nm][1])
            per_fold[nm] = sels
            JCH[nm] = jch
        outside = np.zeros(n, dtype=bool)
        for k in np.flatnonzero(ACT['S+cheap|F0']):
            outside[k] = not K9.in_cheap_set(JCH['S+cheap|F0'][k], dev.L[k], i0[k])
        na = int(ACT['S+cheap|F0'].sum())
        ARM['S+cheap|F0']['chosen_outside_sampled_row_and_column'] = {
            'acted': na, 'outside': int(outside.sum()), 'share_of_acted': {'value': float(outside.sum()) / na if na else math.nan}}
        PW['S+cheap|F0|chosen_outside'] = outside.astype(np.int64)
        idt = {}
        for h, nm in (('donor_self', 'Sdonor|F0'), ('perm_identity', 'Sperm|F0'), ('rand_full', 'Srand58|F0'), ('splus_grid8', 'S+|F0')):
            if hooks[h]:
                idt[h] = {'total_equals_S|F0_bitwise': bool(np.array_equal(TOT[nm], TOT['S|F0'])),
                          'acted_equal': bool(np.array_equal(ACT[nm], ACT['S|F0']))}
        chk['identity_tests'] = idt
        # ---------------- sections 2 and 5: one-forward controls
        n6fit = {K: K9.n6_fit(R_of[K][elig[K]], pri10[K]['strata'][elig[K]]) for K in keys if len(K) <= 2}
        chk['N6_layers_per_exclusion_set'] = {'min': int(min(len(v_) for v_ in n6fit.values())), 'max': int(max(len(v_) for v_ in n6fit.values()))}
        fcache = {}

        def fields(arm, fs, a, alpha):
            """Label-free per-window objects of one control on the replaceable windows (order r_idx)."""
            key = (arm, fs, a, alpha)
            if key not in fcache:
                rh = BASEB[(fs, alpha)][a][r_idx]
                if arm in ('N1', 'N3', 'N4'):
                    u = rh if arm == 'N1' else (K9.n3_field(rh) if arm == 'N3' else
                                                np.stack([K9.n4_field(rh[j], M6[k], K0[k]) for j, k in enumerate(r_idx)]))
                    fcache[key] = {'u': u, 'g': W.gate_score(rh)}
                elif arm in ('N2', 'N5'):
                    fcache[key] = {'rh': rh}
                else:
                    V = np.zeros((n_rep, 30, 2)); mk = np.zeros(n_rep); has = np.zeros(n_rep, dtype=bool)
                    for g_ in range(N_FOLDS):
                        K = Z.model_key(a, g_)
                        m = np.flatnonzero(fold[r_idx] == g_)
                        V[m], mk[m], has[m] = K9.n6_lookup(n6fit[K], pri10[K]['strata'][r_idx[m]])
                    fcache[key] = {'V': V, 'mk': mk, 'has': has, 'ip': K9.n6_inner(rh, V)}
            return fcache[key]

        def corr(arm, fs, a, alpha, prm, sel_):
            """(correction (m, 30, 2), gate score with forced non-acting windows as NaN) on the windows r_idx[sel_]."""
            F = fields(arm, fs, a, alpha)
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
        for full_nm in N_F0 + N_F1:
            arm, fs = full_nm.split('|')
            chooser = K9.select_n5 if arm == 'N5' else K9.select_step
            inc = np.zeros(n); act = np.zeros(n, dtype=bool); score = np.full(n, np.nan); sels = []; nforced = 0
            for a in range(N_FOLDS):
                keep = keep_of(a)
                tr = np.flatnonzero((fold != a) & repl); te = np.flatnonzero((fold == a) & repl)
                Rtr = np.stack([R_of[Z.model_key(a, fold[k])][k] for k in tr])
                ptr, pte = pos_r[tr], pos_r[te]
                cands = []
                for alpha in K9.ALPHAS:
                    for prm in grids[arm]:
                        c, sc = corr(arm, fs, a, alpha, prm, ptr)
                        for cd in Z.grid_candidates(PC, dev, sc, Q.corr_gain(Rtr, c), tr, keep):
                            cd['alpha'] = alpha
                            cd.update(prm)
                            cands.append(cd)
                ch = chooser(cands, PC.SEL_TOL_MM)
                c, sc = corr(arm, fs, a, ch['alpha'], ch, pte)
                gi, ga = W.gated(Q.corr_gain(Rout[te], c), sc, ch['tau'])
                inc[te], act[te], score[te] = gi, ga, sc
                nforced += int(np.sum(~np.isfinite(sc)))
                sels.append({'outer_fold': a, 'chosen': dict(ch)})
            add_arm(full_nm, Gc + inc, inc, act, 'one')
            per_fold[full_nm] = sels
            forced[full_nm] = nforced
            PW['%s|score' % full_nm] = score
        chk['N_forced_not_acting_outer_windows'] = forced
        del fcache
        # ---------------- per-window scalars
        for nm in TOT:
            PW['total|' + nm] = TOT[nm]
        for nm in ACT:
            PW['act|' + nm] = ACT[nm].astype(np.int64)
        PW['S_donor|donor_dev_index'] = donor; PW['S_perm|partner_dev_index'] = partner; PW['S_rand58|subset_size'] = n_sub
        # ---------------- paired differences
        pairs = {}
        for j in range(1, 7):
            pairs['K%d: S(F0) - N%d(F0)' % (j, j)] = R244.paired(rep, TOT['S|F0'], TOT['N%d|F0' % j])
            pairs['d: N%d(F0) - CG(F0)' % j] = R244.paired(rep, TOT['N%d|F0' % j], TOT['CG|F0'])
            pairs['d: S+(F0) - N%d(F0)' % j] = R244.paired(rep, TOT['S+|F0'], TOT['N%d|F0' % j])
        pairs['E7: S(F0) - S_donor(F0)'] = R244.paired(rep, TOT['S|F0'], TOT['Sdonor|F0'])
        pairs['d: S(F0) - S_perm(F0)'] = R244.paired(rep, TOT['S|F0'], TOT['Sperm|F0'])
        pairs['d: S+(F0) - S(F0)'] = R244.paired(rep, TOT['S+|F0'], TOT['S|F0'])
        pairs['d: S_dir(F0) - S(F0)'] = R244.paired(rep, TOT['Sdir|F0'], TOT['S|F0'])
        pairs['d: S+_cheap(F0) - S+(F0)'] = R244.paired(rep, TOT['S+cheap|F0'], TOT['S+|F0'])
        pairs['d: S(F0) - CG(F0)'] = R244.paired(rep, TOT['S|F0'], TOT['CG|F0'])
        pairs['d: S(F0) - N1(F1)'] = R244.paired(rep, TOT['S|F0'], TOT['N1|F1'])
        pairs['d: S(F0) - N4(F1)'] = R244.paired(rep, TOT['S|F0'], TOT['N4|F1'])
        for nm in TOT:
            if nm != 'baseline':
                pairs['inc: %s - C-med(P10)' % nm] = R244.paired(rep, TOT[nm], Gc)
        out['systems'][str(sysv)] = {'C-med|P10 (baseline)': {'1_U_total': rep.mean_q(Gc)}, 'arms': ARM, 'pairs': pairs}
        out['per_fold'][str(sysv)] = per_fold
        checks['systems'][str(sysv)] = chk
        keep_sys[sysv] = {'PW': PW}
        del E, Ytruth, R_of, Rout, M6, BASEB, SS, fits, YALL, KIND
    # ==================================================================== three-system quantities
    S = list(PC.SYSTEMS)
    delta = rep.delta
    avg = R253.avg_tree(rep, [out['systems'][str(s)] for s in S])
    out['average'] = avg
    out['counts'] = counts
    arms = list(out['systems'][str(S[0])]['arms'])

    def ends_of(tree):
        pa = tree['pairs']
        o = {'K%d' % j: R253.endpoint(pa['K%d: S(F0) - N%d(F0)' % (j, j)]['1_U'], delta) for j in range(1, 7)}
        o['E7'] = R253.endpoint(pa['E7: S(F0) - S_donor(F0)']['1_U'], delta)
        return o

    def inc_states(tree):
        return {nm: R253.endpoint(tree['pairs']['inc: %s - C-med(P10)' % nm]['1_U'], delta) for nm in arms}
    ends = ends_of(avg)
    pa = avg['pairs']

    def vlh(name):
        v, lo, hi = R253.bval(pa[name]['1_U'])
        return {'value': v, 'low': lo, 'high': hi}

    def inc_avg(nm):
        return pa['inc: %s - C-med(P10)' % nm]['1_U']['value']
    # 6.3
    plus_hi = int(sum(1 for s in S for x in out['per_fold'][str(s)]['S+|F0'] if x['chosen']['lam'] == 'dir' or x['chosen']['lam'] >= 3))
    d1 = vlh('d: S+(F0) - S(F0)')
    d1['reading'] = None if d1['low'] is None else ('truncated_by_grid_end_2.0' if d1['low'] > 0 else 'no_truncation_shown')
    d1['folds_Splus_at_lam_ge_3_or_direction'] = plus_hi
    d2 = vlh('d: S_dir(F0) - S(F0)')
    d2['reading'] = None if d2['low'] is None else ('direction_only_better' if d2['low'] > 0 else
                                                     ('magnitude_useful' if d2['high'] < 0 else 'no_detectable_difference'))
    d3a = vlh('d: S(F0) - S_perm(F0)')
    d3a['own_rhat_adds_gain'] = None if d3a['low'] is None else bool(d3a['low'] > 0)
    d3b = vlh('inc: Sperm|F0 - C-med(P10)')
    d3b['still_gains_with_other_window_rhat'] = None if d3b['low'] is None else bool(d3b['low'] > 0)
    r_rand = K9.retention(inc_avg('Srand58|F0'), inc_avg('S|F0'))
    r_rand['random_small_menu_basically_enough'] = r_rand['ge_0.8']
    r_cheap = K9.retention(inc_avg('S+cheap|F0'), inc_avg('S+|F0'))
    st_cheap = inc_states(avg)['S+cheap|F0']['state']
    r_cheap['S+cheap_minus_Cmed_state'] = st_cheap
    r_cheap['cheap_set_usable_as_second_round_configuration'] = \
        None if (r_cheap['ge_0.8'] is None or st_cheap is None) else bool(r_cheap['ge_0.8'] and st_cheap == 'jia')
    out['readings'] = {'delta_mm': delta, 'endpoints_three_system_average': ends,
                       'endpoints_per_system_descriptive': {str(s): ends_of(out['systems'][str(s)]) for s in S},
                       'increment_over_Cmed_states_three_system_average': inc_states(avg),
                       'increment_over_Cmed_states_per_system_descriptive': {str(s): inc_states(out['systems'][str(s)]) for s in S},
                       '6.2': K9.reading_62({k_: v_['state'] for k_, v_ in ends.items()}),
                       '6.3': {'S+(F0)-S(F0)': d1, 'S_dir(F0)-S(F0)': d2, 'S(F0)-S_perm(F0)': d3a, 'S_perm(F0)-C-med': d3b,
                               'S_rand58_retention': r_rand, 'S+cheap_retention': r_cheap}}
    # per-fold choices at the grid ends
    edge = {}
    for nm in arms:
        ch = [x['chosen'] for s in S for x in out['per_fold'][str(s)][nm]]
        e = {'folds': len(ch), 'alpha=0.1': int(sum(1 for c in ch if c.get('alpha') == 0.1)),
             'alpha=1e7': int(sum(1 for c in ch if c.get('alpha') == 1e7))}
        arm = nm.split('|')[0]
        if arm in ('N1', 'N2', 'N3', 'N4'):
            e['s=150'] = int(sum(1 for c in ch if c['p'] == 150.0)); e['s=5'] = int(sum(1 for c in ch if c['p'] == 5.0))
        elif arm == 'N5':
            e['b=150'] = int(sum(1 for c in ch if c['b'] == 150.0)); e['lam=2.0'] = int(sum(1 for c in ch if c['lam'] == 2.0))
        elif arm == 'N6':
            e['kappa=1.0'] = int(sum(1 for c in ch if c['p'] == 1.0))
        elif arm in ('S+', 'S+cheap'):
            e['lam=10'] = int(sum(1 for c in ch if c['lam'] == 10.0)); e['direction'] = int(sum(1 for c in ch if c['lam'] == 'dir'))
            e['lam>=3_or_direction'] = int(sum(1 for c in ch if c['lam'] == 'dir' or c['lam'] >= 3))
        elif arm != 'Sdir':
            e['lam=2.0'] = int(sum(1 for c in ch if c['lam'] == 2.0))
            if arm == 'C':
                e['lam=0'] = int(sum(1 for c in ch if c['lam'] == 0.0))
        edge[nm] = e
    out['grid_end_counts'] = edge
    tot_out = sum(out['systems'][str(s)]['arms']['S+cheap|F0']['chosen_outside_sampled_row_and_column']['outside'] for s in S)
    tot_act = sum(out['systems'][str(s)]['arms']['S+cheap|F0']['chosen_outside_sampled_row_and_column']['acted'] for s in S)
    out['S+cheap_chosen_outside_pooled'] = {'acted': tot_act, 'outside': tot_out, 'share_of_acted': tot_out / tot_act if tot_act else None}
    checks['section1_regression'] = regression
    # ---------------- outputs
    os.makedirs(out_dir)
    m_ = {'started': started, 'finished': time.strftime('%Y-%m-%d %H:%M:%S %z'), 'numpy': np.__version__,
          'script_sha256': {f: R244.sha256_file(os.path.join(HERE, f)) for f in ('cl259_run.py', 'cl259_core.py') + BOUND},
          'spec_sha256': cfg['spec_sha256'], 'delta_mm': rep.delta, 'n_windows': n, 'n_replaceable': n_rep}
    with open(os.path.join(out_dir, 'SUMMARY.json'), 'w', encoding='utf-8') as f:
        json.dump(R244.strip({'meta': m_, 'results': out}), f, indent=1, sort_keys=True)
    with open(os.path.join(out_dir, 'RUN_CHECKS.json'), 'w', encoding='utf-8') as f:
        json.dump(R244.strip(checks), f, indent=1, sort_keys=True)
    for s in S:
        PW = keep_sys[s]['PW']
        cols = list(PW)
        with open(os.path.join(out_dir, 'PER_WINDOW_s%d.csv' % s), 'w', newline='', encoding='utf-8') as f:
            w = csv.writer(f, lineterminator='\n')
            w.writerow(['window_id'] + cols)
            for k, wid in enumerate(wids):
                row = [wid]
                for c in cols:
                    x = PW[c][k]
                    row.append(int(x) if isinstance(x, (np.integer, int)) else ('' if not np.isfinite(x) else repr(float(x))))
                w.writerow(row)
    return 0


def main(argv=None):
    ap = argparse.ArgumentParser()
    sub = ap.add_subparsers(dest='cmd', required=True)
    r = sub.add_parser('run')
    r.add_argument('--config', required=True)
    r.add_argument('--out', required=True)
    a = ap.parse_args(argv)
    with open(a.config, encoding='utf-8') as f:
        cfg = json.load(f)
    lg = lambda s: print(s, file=sys.stderr, flush=True)  # noqa: E731
    try:
        return run(cfg, a.out, lg)
    except RegressionStop as e:
        # section 1 failed: stop, write only the regression comparison (no new quantity)
        os.makedirs(a.out)
        with open(os.path.join(a.out, 'REGRESSION_FAILED.json'), 'w', encoding='utf-8') as f:
            f.write(str(e))
        lg('[cl259] STOP: section-1 regression failed')
        return 4


if __name__ == '__main__':
    sys.exit(main())
