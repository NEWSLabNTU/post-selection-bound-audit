"""CL253 driver (241): SPEC_CL253_v1_1.md (722f9ac2...) sections 1-6.  Extends cl248_run.py (c599b5e1...).

One process, three systems.  Per system:
  pass 1  truth once (H5Truth, check_split first) + every ledger shard: S0 Top-1, S0 summary, F1 block, F3 offset
          statistics, the six native modes and probabilities, and the votes of all legal swaps (label-free functions).
  memory  C-med (P10) correction, residuals (CL245 rule), ridge fits; the CL248 v1.1 mode (coupled F0 arms, decoupled F1
          arms) for the section-1 regression; section 3 (B) C / CG selections; section 5 (D) native placebo bounds.
  pass 2  ledger only: S-PI-c scores for the CL248-mode priors and for the 3 x 5 x 5 x 8 section-3 priors; the swap donor
          placebo bound H (CL240 donors) for the donor identity check.
Section-1 regression is checked per system before any new quantity of that system is aggregated; nothing is written
unless all three systems pass.  e, r and truth coordinates stay in memory.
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
import cl240_run as R240  # noqa: E402
import cl243_core as P  # noqa: E402
import cl244_core as Q  # noqa: E402
import cl244_run as R244  # noqa: E402
import cl245_core as Z  # noqa: E402
import cl245_run as R245  # noqa: E402
import cl247_core as N7  # noqa: E402
import cl248_core as W  # noqa: E402
import cl253_core as K5  # noqa: E402

N_FOLDS = 5
CHECK = 'F0@245'
TOL_LABEL_MM = 1e-6
REG_COLS = ('C|F1', 'CG|F1', 'S|F1', 'CGc|F0', 'Sc|F0')
REG_EARLY = ('C|F1', 'CG|F1', 'CGc|F0')
BOUND = ('cl248_run.py', 'cl248_core.py', 'cl245_run.py', 'cl245_core.py', 'cl244_run.py', 'cl244_core.py',
         'cl243_core.py', 'cl240_core.py', 'cl240_run.py', 'cl247_core.py')


class RegressionStop(RuntimeError):
    pass


def avg_tree(rep, per):
    """Three-system average of a result tree: mean-quantity dicts ({'value': ...}) through Reporter.average (band on the
    day-wise average series when available); plain numbers -> arithmetic mean; anything else dropped."""
    v0 = per[0]
    if isinstance(v0, dict):
        if 'value' in v0:
            return rep.average([{'x': p_} for p_ in per])['x']
        return {k: avg_tree(rep, [p_[k] for p_ in per]) for k in v0 if all(isinstance(p_, dict) and k in p_ for p_ in per)}
    if isinstance(v0, bool) or not isinstance(v0, (int, float, np.integer, np.floating)):
        return None
    return float(np.mean([float(p_) for p_ in per]))


def blk(rep, PC, dev, act, inc, n_rep, drop=False):
    """Quantities of one acted set: counts, increment over C-med (zero-extended three-level mean, band), and
    window-equal statistics on the acted windows."""
    act = np.asarray(act, dtype=bool)
    gi = np.where(act, inc, 0.0)
    na = int(act.sum())
    g = gi[act]
    o = {'acted': na, 'days': int(len(set(dev.day[act].tolist()))),
         'rate_of_all_windows': {'value': na / float(dev.n)}, 'rate_of_replaceable': {'value': na / float(n_rep)},
         'increment_over_Cmed': rep.mean_q(gi),
         'mean_gain_on_acted': {'value': float(g.mean()) if na else math.nan},
         'win_rate_on_acted': {'value': float((g > 0).mean()) if na else math.nan},
         'share_gain_gt_Delta': {'value': float((g > rep.delta).mean()) if na else math.nan},
         'share_gain_lt_minus_Delta': {'value': float((g < -rep.delta).mean()) if na else math.nan}}
    if drop:
        o.update(K5.drop_top_days(PC, dev, gi))
    return o


def bval(q):
    """(value, band low, band high) of a mean quantity; None where missing / unusable."""
    b = q.get('band') or {}
    ok = bool(b.get('usable'))
    return q.get('value'), (b.get('low') if ok else None), (b.get('high') if ok else None)


def endpoint(q, delta):
    v, lo, hi = bval(q)
    return {'value': v, 'low': lo, 'high': hi, 'state': K5.state(v, lo, hi, delta)}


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
    checks = {'inputs': fchecks, 'systems': {}}
    n = dev.n
    wids = list(dev.window_id)
    fold, day, rec, v0, repl = dev.fold, dev.day, dev.rec, dev.v0, dev.repl
    r_idx = np.flatnonzero(repl)
    n_rep = int(len(r_idx))
    with open(os.path.join(cfg['features'], 'eval_windows.csv'), newline='', encoding='utf-8') as f:
        ev = {r['window_id']: r for r in csv.DictReader(f)}
    Nw = np.array([int(ev[w]['N_w']) for w in wids], dtype=np.float64)
    Lw = dev.L.astype(np.float64)
    keys = Z.all_keys(3)
    allowed = {K: ~np.isin(fold, sorted(K)) for K in keys}
    elig = {K: repl & allowed[K] for K in keys}
    tier_p3 = P.stratum_p3(v0)
    # ---------------- CL240 aggregation objects and donor inputs (as cl245_run.py section A)
    ES = SC.load_ego_scorer(cfg['scorer_dir'])
    SI240 = R240.load_module(cfg['stat_inference_240'], 'stat_inference_f102a34b_240', cfg['stat_inference_sha256'])
    city = {}
    with open(cfg['city_csv'], newline='', encoding='utf-8') as f:
        for r in csv.DictReader(f):
            city.setdefault(r['vehicle_day'], r['city'])
    WQ = {s['system']: R240.read_wq(s['wq']) for s in cfg['seeds']}
    wq0 = WQ[cfg['seeds'][0]['system']]
    if sorted(wq0) != wids:
        raise RuntimeError('window table ids')
    meta240 = {w: (wq0[w]['vehicle_day'], wq0[w]['recording_id']) for w in wids}
    A240 = R240.Agg(ES, SI240, city, meta240)
    tiers240 = [C.speed_tier(float(wq0[w]['v0_mps'])) for w in wids]
    days240 = [meta240[w][0] for w in wids]
    Lw240 = [int(wq0[w]['L_w']) for w in wids]
    if Lw240 != [int(x) for x in dev.L]:
        raise RuntimeError('L_w differs between the window table and the feature table')
    with open(cfg['cl240_config'], encoding='utf-8') as f:
        seed_no = {int(s['system']): int(s['no']) for s in json.load(f)['seeds']}
    checks['cl240_seed_no'] = {str(k): v for k, v in seed_no.items()}
    # ---------------- stored references for the section-1 regression
    ref_tot = {}
    for sysv in PC.SYSTEMS:
        with open(cfg['cl248_totals'][str(sysv)], newline='', encoding='utf-8') as f:
            rows = list(csv.DictReader(f))
        if [r['window_id'] for r in rows] != wids:
            raise RuntimeError('CL248 per-window totals: window order')
        ref_tot[sysv] = {c: np.array([float(r[c]) for r in rows]) for c in rows[0] if c != 'window_id'}
    ref248 = json.load(open(cfg['cl248_summary'], encoding='utf-8'))['results']
    regression = {'reference': 'CL248 v2 dry_out' if dry else 'CL248 real out', 'systems': {}}

    out = {'systems': {}, 'average': {}, 'per_fold': {}}
    keep_sys = {}
    ydig = None
    for si, sysv in enumerate(PC.SYSTEMS):
        sd = [x for x in cfg['seeds'] if int(x['system']) == sysv][0]
        lrows = L._ledger_rows(sd['ledger'])
        if sorted(lrows) != wids:
            raise RuntimeError('ledger windows')
        # ================================================================ pass 1: truth + every shard
        log('[cl253] %d pass 1' % sysv)
        truth = None
        if not dry:
            with open(sd['unlock'], encoding='utf-8') as f:
                truth = SC.H5Truth('dev', cfg['h5'], cfg['cache'], 'scoring', json.load(f))
        E = np.empty((n, 30, 2)); J0 = np.empty(n); Y0 = np.empty((n, 30, 2)); S0S = np.empty((n, 15))
        F1X = np.empty((n, 122)); F3X = np.full((n, 120), np.nan)
        M6 = np.empty((n, 6, 30, 2)); K0 = np.empty(n, dtype=np.int64); Dn = np.empty((n, 6))
        VOT = np.zeros((n, 6), dtype=np.int64); Fw = np.full(n, np.nan); MV = np.full(n, -1, dtype=np.int64)
        GSW = np.full(n, np.nan); K2 = np.full(n, -1, dtype=np.int64); GAP = np.full(n, np.nan)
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
            K2[k], GAP[k] = K5.gap_second(arrays['probs'][s0])
            if repl[k]:
                Y, _ = C.top1_xy(arrays['traj'], arrays['probs'])
                sw = kind == C.A_REP
                Lk = int(dev.L[k])
                o_l = np.asarray(arrays['o_slot'])[sw].astype(np.int64); i_l = np.asarray(arrays['i_index'])[sw].astype(np.int64)
                if not (np.array_equal(o_l, np.repeat(np.arange(1, C.K + 1), Lk)) and np.array_equal(i_l, np.tile(np.arange(Lk), C.K))):
                    raise RuntimeError('%s: swap order' % w)
                F3X[k] = W.delta_stats(Y[sw] - Y[s0][None])
                VOT[k], Fw[k], MV[k], GSW[k] = K5.votes(Y[sw], Y[s0], Mk, k0)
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
            J0[k] = float(C.ade_mm(Y0[k], y))
            Dn[k] = N7.native_gains(Mk, k0, y)
        gate = {'dryrun': True} if dry else truth.gate
        del truth
        if ydig is None:
            ydig = hy.hexdigest()
        elif hy.hexdigest() != ydig and not dry:
            raise RuntimeError('truth differs across systems')
        chk = {'truth_gate': gate, 'pass1_seconds': round(time.time() - t0, 1), 'truth_identical_to_first': hy.hexdigest() == ydig}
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
        # ---------------- baseline vs CL244 (section 1)
        with open(cfg['cl244_per_window'][str(sysv)], newline='', encoding='utf-8') as f:
            g244 = np.array([float(r['gain|C-med|P10']) for r in csv.DictReader(f)])
        reg = {'Gc_vs_CL244_gain|C-med|P10_bitwise': bool(np.array_equal(Gc, g244)),
               'Gc_vs_CL248_baseline_bitwise': bool(np.array_equal(Gc, ref_tot[sysv]['baseline']))}
        regression['systems'][str(sysv)] = reg
        if not reg['Gc_vs_CL248_baseline_bitwise'] or (not dry and not reg['Gc_vs_CL244_gain|C-med|P10_bitwise']):
            raise RegressionStop(json.dumps(regression, sort_keys=True))
        # ================================================================ feature sets, ridge fits
        Xb, dfeat = R245.features(cfg, dev, FV, CB, Nw, Lw, S0S)
        F0 = Xb['rep']
        X = {'F0': F0, 'F1': np.column_stack([F0, F1X]), 'F3': np.column_stack([F0, F1X, F3X]), CHECK: F0}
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
        # ================================================================ CL248 v1.1 mode (copied code path)
        # ---- coupled tuning (CL245 C-c): F0, CL245 alpha grid; arms Cc / CGc / Sc
        Cinc_c = np.zeros(n); PRc = {a: np.zeros((n, 30, 2)) for a in range(N_FOLDS)}; sel = []
        for a in range(N_FOLDS):
            keep = keep_of(a)
            tr = np.flatnonzero((fold != a) & repl)
            Rtr = np.stack([R_of[Z.model_key(a, fold[k])][k] for k in tr])
            cands = []
            for alpha in Q.ALPHAS:
                ph = np.empty((len(tr), 30, 2))
                for b in range(N_FOLDS):
                    if b == a:
                        continue
                    mb = fold[tr] == b
                    ph[mb] = pred(CHECK, Z.model_key(a, b), alpha, tr[mb])
                for lam in Q.LAMBDAS:
                    inc = np.zeros(n); inc[tr] = Q.corr_gain(Rtr, lam * ph)
                    cands.append({'lam': lam, 'alpha': alpha, 'U': PC.agg3(dev, inc, keep)['mean']})
            ch = Q.select_lam_alpha(cands)
            te = np.flatnonzero((fold == a) & repl)
            Cinc_c[te] = Q.corr_gain(Rout[te], ch['lam'] * pred(CHECK, frozenset({a}), ch['alpha'], te))
            for g_ in range(N_FOLDS):
                m = np.flatnonzero((fold == g_) & repl)
                PRc[a][m] = ch['lam'] * pred(CHECK, Z.model_key(a, g_), ch['alpha'], m)
            sel.append({'outer_fold': a, 'lam': ch['lam'], 'alpha': ch['alpha'], 'inner_U': ch['U']})
        per_fold['cl248mode|coupled|lam_alpha|F0'] = sel
        cg_c_inc = np.zeros(n); sels = []
        for a in range(N_FOLDS):
            keep = keep_of(a)
            tr = r_idx[fold[r_idx] != a]; te = r_idx[fold[r_idx] == a]
            sc = W.gate_score(PRc[a])
            u = np.zeros(n)
            for k in r_idx:
                u[k] = Q.corr_gain(R_of[Z.model_key(a, fold[k])][k], PRc[a][k])
            ch = PC.select_candidate(Z.grid_candidates(PC, dev, sc[tr], u[tr], tr, keep))
            gi, ga = W.gated(u[te], sc[te], ch['tau'])
            cg_c_inc[te] = gi
            sels.append({'outer_fold': a, 'chosen': ch})
        per_fold['cl248mode|coupled|tau|CG|F0'] = sels
        # ---- decoupled tuning (CL248 v1.1), F1 only
        fs = 'F1'
        BASE1 = {a: np.zeros((n, 30, 2)) for a in range(N_FOLDS)}
        Cinc1 = np.zeros(n); CGinc1 = np.zeros(n); CGact1 = np.zeros(n, dtype=bool); CGscore1 = np.full(n, np.nan)
        CGlam1 = np.full(n, np.nan)
        sel = []
        for a in range(N_FOLDS):
            keep = keep_of(a)
            tr = np.flatnonzero((fold != a) & repl); te = np.flatnonzero((fold == a) & repl)
            Rtr = np.stack([R_of[Z.model_key(a, fold[k])][k] for k in tr])
            errs, phs = [], {}
            for alpha in W.ALPHAS:
                ph = np.empty((len(tr), 30, 2))
                for b in range(N_FOLDS):
                    if b == a:
                        continue
                    mb = fold[tr] == b
                    ph[mb] = pred(fs, Z.model_key(a, b), alpha, tr[mb])
                errs.append((alpha, W.pred_error(Rtr, ph))); phs[alpha] = ph
            al = W.alpha_by_error(errs)
            ph = phs[al]
            for g_ in range(N_FOLDS):
                m = np.flatnonzero((fold == g_) & repl)
                BASE1[a][m] = ph[fold[tr] == g_] if g_ != a else pred(fs, frozenset({a}), al, m)
            cC = []
            for lam in Q.LAMBDAS:
                inc = np.zeros(n); inc[tr] = Q.corr_gain(Rtr, lam * ph)
                cC.append({'lam': lam, 'alpha': None, 'U': PC.agg3(dev, inc, keep)['mean']})
            chC = Q.select_lam_alpha(cC)
            Cinc1[te] = Q.corr_gain(Rout[te], chC['lam'] * BASE1[a][te])
            cG = []
            for lam in W.LAM_GATED:
                p = lam * ph
                for c in Z.grid_candidates(PC, dev, W.gate_score(p), Q.corr_gain(Rtr, p), tr, keep):
                    c['lam'] = lam
                    cG.append(c)
            chG = W.select_joint(cG, PC.SEL_TOL_MM)
            p = chG['lam'] * BASE1[a][te]
            sc = W.gate_score(p)
            gi, ga = W.gated(Q.corr_gain(Rout[te], p), sc, chG['tau'])
            CGinc1[te], CGact1[te], CGscore1[te] = gi, ga, sc
            CGlam1[te] = chG['lam']
            sel.append({'outer_fold': a, 'alpha': al, 'C_lam': chC['lam'], 'C_inner_U': chC['U'], 'CG_chosen': chG})
        per_fold['cl248mode|decoupled|F1'] = sel
        # ---- section 1, part 1 (before pass 2): C|F1, CG|F1, CGc|F0 and the per-fold choices
        TOT248 = {'C|F1': Gc + Cinc1, 'CG|F1': Gc + CGinc1, 'CGc|F0': Gc + cg_c_inc}
        for c in REG_EARLY:
            reg['total|%s_bitwise' % c] = bool(np.array_equal(TOT248[c], ref_tot[sysv][c]))
        mine = R244.strip([{k_: x[k_] for k_ in ('outer_fold', 'alpha', 'C_lam')} for x in sel])
        theirs = [{k_: x[k_] for k_ in ('outer_fold', 'alpha', 'C_lam')} for x in ref248['per_fold'][str(sysv)]['decoupled|F1']]
        reg['per_fold_alpha_C_lam|F1_identical'] = mine == theirs
        reg['per_fold_CG_lam_tau|F1_identical'] = R244.strip([[x['CG_chosen']['lam'], x['CG_chosen']['tau']] for x in sel]) == \
            [[x['CG_chosen']['lam'], x['CG_chosen']['tau']] for x in ref248['per_fold'][str(sysv)]['decoupled|F1']]
        if not all(reg[k_] for k_ in reg if k_ != 'Gc_vs_CL244_gain|C-med|P10_bitwise'):
            raise RegressionStop(json.dumps(regression, sort_keys=True))
        # ================================================================ section 3 (B): C and CG, own (alpha, lambda[, tau])
        BASEB, CincB, CGB, selB = {}, {}, {}, {}
        b_ok = True
        for fs in K5.FSETS_B:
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
                    for lam in K5.LAM_C_B:
                        inc = np.zeros(n); inc[tr] = K5.c_outer(Rtr, ph, lam)
                        cC.append({'lam': lam, 'alpha': alpha, 'U': PC.agg3(dev, inc, keep)['mean']})
                    for lam in K5.LAM_GATED_B:
                        p = lam * ph
                        for c in Z.grid_candidates(PC, dev, W.gate_score(p), Q.corr_gain(Rtr, p), tr, keep):
                            c['lam'] = lam; c['alpha'] = alpha
                            cG.append(c)
                chC = Q.select_lam_alpha(cC)
                base_te = BASEB[(fs, chC['alpha'])][a][te]
                CincB[fs][te] = K5.c_outer(Rout[te], base_te, chC['lam'])
                Cpred[te] = chC['lam'] * base_te
                # check: this (alpha, lambda) alone with tau = -inf -> CG equals C window by window
                b_ok &= bool(np.array_equal(K5.cg_outer(Rout[te], base_te, chC['lam'], -math.inf)[0], CincB[fs][te]))
                chG = K5.select_joint3(cG, PC.SEL_TOL_MM)
                gi, ga, sc = K5.cg_outer(Rout[te], BASEB[(fs, chG['alpha'])][a][te], chG['lam'], chG['tau'])
                CGB[fs]['inc'][te], CGB[fs]['act'][te], CGB[fs]['score'][te] = gi, ga, sc
                selB[fs].append({'outer_fold': a, 'C': {'alpha': chC['alpha'], 'lam': chC['lam'], 'inner_U': chC['U']}, 'CG': chG})
            CGB[fs]['Cscore'] = W.gate_score(Cpred)
        chk['B_single_alpha_lambda_tau_minus_inf_CG_equals_C'] = b_ok
        if not b_ok:
            raise RuntimeError('section 3: CG / C identity check failed')
        # ================================================================ section 5 (D): donors (CL240), native placebo bounds
        pools0 = C.donor_pools(tiers240, days240, J0, wids)
        Hnat = np.maximum(0.0, Dn.max(axis=1))
        HP = {p_: np.full(n, np.nan) for p_ in K5.PLACEBOS}
        EPd = {}
        id_diff, id_max = 0, 0.0
        for k in range(n):
            hid = K5.hnat_placebo(M6[k], K0[k], E[k])
            id_diff += int(hid != Hnat[k]); id_max = max(id_max, abs(hid - Hnat[k]))
            HP['sign'][k] = K5.hnat_placebo(M6[k], K0[k], -E[k])
            HP['rot'][k] = float(np.mean(K5.hnat_placebo(M6[k], K0[k], np.stack([C.rot(E[k], 1), C.rot(E[k], 3)]))))
            if len(pools0[k]):
                dons = K5.donor_draw(seed_no[sysv], k, pools0[k])
                J0w = float(C.ade_mm(Y0[k], Y0[k] - E[k]))                       # CL240 pass 2: y = Y[s0] - E[k]
                ep = C.scaled_donor_fields(E[dons], J0w)
                HP['donor'][k] = float(np.mean(K5.hnat_placebo(M6[k], K0[k], ep)))
                if repl[k]:
                    EPd[k] = ep
        chk['D_identity_e_prime_eq_e'] = {'windows_not_bitwise': id_diff, 'max_abs_diff_mm': id_max}
        chk['D_donor_pool_empty_windows'] = int(sum(1 for p_ in pools0 if len(p_) == 0))
        Hsw_d = [None if len(pools0[k]) == 0 else 0.0 for k in range(n)]           # swap donor bound (pass 2 for L_w > 0)
        # ================================================================ pass 2: S scoring (ledger only)
        log('[cl253] %d pass 2' % sysv)
        idx = [('m', a, lam) for a in range(N_FOLDS) for lam in W.LAM_GATED] + [('c', a) for a in range(N_FOLDS)] + \
              [('B', a, fs, alpha, lam) for fs in K5.FSETS_B for a in range(N_FOLDS) for alpha in K5.ALPHAS_B for lam in K5.LAM_GATED_B]

        def prior_of(x, k):
            if x[0] == 'm':
                return x[2] * BASE1[x[1]][k]
            if x[0] == 'c':
                return PRc[x[1]][k]
            return x[4] * BASEB[(x[2], x[3])][x[1]][k]
        SS = {x: (np.full(n, np.nan), np.full(n, -1, dtype=np.int64), np.full(n, np.nan)) for x in idx}
        mx = {'label_D': 0.0}
        t0 = time.time()
        CH = 64
        for cnt, k in enumerate(r_idx):
            w = wids[k]
            arrays, side = L.load_shard(sd['ledger'], lrows[w])
            kind = np.asarray(arrays['a_type']).astype(np.int64)
            s0 = int(np.flatnonzero(kind == C.A_S0)[0])
            Y, _ = C.top1_xy(arrays['traj'], arrays['probs'])
            sw = kind == C.A_REP
            wi = int(dev.widx[k]); a0, M = int(dev.row_off[wi]), int(dev.n_rows[wi])
            Draw = C.gains(Y, s0, Ytruth[k])
            mx['label_D'] = max(mx['label_D'], float(np.max(np.abs(Draw[sw] - lab['D'][si, 0, a0:a0 + M]))))
            g = int(fold[k])
            Dc = C.gains(Y, s0, np.stack([Y[s0] - R_of[Z.model_key(a, g)][k] for a in range(N_FOLDS)]))[:, sw]
            pri = np.stack([prior_of(x, k) for x in idx])
            for c0 in range(0, len(idx), CH):
                dh = P.dhat(Y, s0, pri[c0:c0 + CH])
                for p_, x in enumerate(idx[c0:c0 + CH]):
                    j, val = P.best_first(dh[p_][sw])
                    s_, b_, u_ = SS[x]
                    s_[k], b_[k], u_[k] = val, a0 + j, Dc[x[1], j]
            if k in EPd:                                                          # CL240 donor bound on the swaps
                Dd = C.gains(Y, s0, Y[s0][None] - EPd[k])
                Hsw_d[k] = float(np.mean(C.window_hw(Dd, kind, Lw240[k])[0]))
            if (cnt + 1) % 500 == 0:
                log('[cl253]   pass 2 %d windows %.0f s' % (cnt + 1, time.time() - t0))
        chk.update(pass2_seconds=round(time.time() - t0, 1), max_abs_diff=mx, n_priors_scored=len(idx))
        if not dry and mx['label_D'] > TOL_LABEL_MM:
            raise RuntimeError('label reconciliation %r' % mx)

        def s_arm(keys_of_a, chooser, lam_of, alpha_of):
            act = np.zeros(n, dtype=bool); inc = np.zeros(n); prd = np.zeros(n); sels = []
            for a in range(N_FOLDS):
                keep = keep_of(a)
                tr = r_idx[fold[r_idx] != a]; te = r_idx[fold[r_idx] == a]
                cands = []
                for x in keys_of_a(a):
                    s_, b_, u_ = SS[x]
                    for c in Z.grid_candidates(PC, dev, s_[tr], u_[tr], tr, keep):
                        c['lam'] = lam_of(x); c['alpha'] = alpha_of(x)
                        c['_x'] = x
                        cands.append(c)
                ch = chooser(cands)
                s_, b_, u_ = SS[ch['_x']]
                on = te[np.isfinite(s_[te]) & (s_[te] > ch['tau'])]
                act[on] = True; inc[on] = u_[on]; prd[on] = s_[on]
                sels.append({'outer_fold': a, 'chosen': {k_: v_ for k_, v_ in ch.items() if k_ != '_x'}})
            return act, inc, prd, sels
        # ---- section 1, part 2: S|F1 and Sc|F0
        act, inc, prd, sels = s_arm(lambda a: [('m', a, lam) for lam in W.LAM_GATED], lambda cs: W.select_joint(cs, PC.SEL_TOL_MM),
                                    lambda x: x[2], lambda x: None)
        TOT248['S|F1'] = Z.total_with_action(Gc, act, inc)
        per_fold['cl248mode|decoupled|S|F1'] = sels
        act, inc, prd, sels = s_arm(lambda a: [('c', a)], PC.select_candidate, lambda x: None, lambda x: None)
        TOT248['Sc|F0'] = Z.total_with_action(Gc, act, inc)
        per_fold['cl248mode|coupled|tau|S|F0'] = sels
        for c in REG_COLS:
            reg['total|%s_bitwise' % c] = bool(np.array_equal(TOT248[c], ref_tot[sysv][c]))
        reg['all_identical'] = all(reg[k_] for k_ in reg if k_ != 'Gc_vs_CL244_gain|C-med|P10_bitwise') and \
            (dry or reg['Gc_vs_CL244_gain|C-med|P10_bitwise'])
        if not reg['all_identical']:
            raise RegressionStop(json.dumps(regression, sort_keys=True))
        log('[cl253] %d section-1 regression passed' % sysv)
        # ================================================================ new quantities of this system
        Rsys = {'C-med|P10 (baseline)': {'1_U_total': rep.mean_q(Gc)}}
        PW = {'fold': fold.astype(np.int64), 'replaceable': repl.astype(np.int64)}
        # ---------------- section 3 arms
        TOT = {'baseline': Gc}
        Barm = {}
        full_fw = np.where(repl, 1 + C.K * Lw, 1.0)
        fwB = {'F0': np.ones(n), 'F1': np.ones(n), 'F3': full_fw}

        def fwd(v_):
            return {'median_all': float(np.median(v_)), 'mean_all': float(v_.mean()),
                    'median_replaceable': float(np.median(v_[repl])), 'mean_replaceable': float(v_[repl].mean())}
        for fs in K5.FSETS_B:
            tot = Gc + CincB[fs]
            Barm['C|' + fs] = R245.qblock(rep, tot, CincB[fs], repl.copy(), CGB[fs]['Cscore'], rep.delta, n)
            Barm['C|' + fs]['forwards'] = fwd(fwB[fs])
            TOT['C|' + fs] = tot
            tot = Gc + CGB[fs]['inc']
            Barm['CG|' + fs] = R245.qblock(rep, tot, CGB[fs]['inc'], CGB[fs]['act'], CGB[fs]['score'], rep.delta, n)
            Barm['CG|' + fs]['forwards'] = fwd(fwB[fs])
            TOT['CG|' + fs] = tot
            act, inc, prd, sels = s_arm(lambda a, fs=fs: [('B', a, fs, alpha, lam) for alpha in K5.ALPHAS_B for lam in K5.LAM_GATED_B],
                                        lambda cs: K5.select_joint3(cs, PC.SEL_TOL_MM), lambda x: x[4], lambda x: x[3])
            tot = Z.total_with_action(Gc, act, inc)
            Barm['S|' + fs] = R245.qblock(rep, tot, np.where(act, inc, 0.0), act, prd, rep.delta, n)
            Barm['S|' + fs]['forwards'] = fwd(full_fw)
            TOT['S|' + fs] = tot
            for j_, a in enumerate(range(N_FOLDS)):
                selB[fs][j_]['S'] = sels[j_]['chosen']
            PW['B|CG|%s|act' % fs] = CGB[fs]['act'].astype(np.int64)
            PW['B|S|%s|act' % fs] = act.astype(np.int64)
        per_fold['B'] = selB
        for nm, v_ in TOT.items():
            PW['B|total|' + nm] = v_
        pairs = {'E1: S(F3) - S(F1)': R244.paired(rep, TOT['S|F3'], TOT['S|F1']),
                 'E2: CG(F3) - CG(F1)': R244.paired(rep, TOT['CG|F3'], TOT['CG|F1']),
                 'd: C(F3) - C(F1)': R244.paired(rep, TOT['C|F3'], TOT['C|F1'])}
        for u in ('C', 'CG', 'S'):
            pairs['d: %s(F1) - %s(F0)' % (u, u)] = R244.paired(rep, TOT['%s|F1' % u], TOT['%s|F0' % u])
        for j in ('F0', 'F1', 'F3'):
            pairs['d: CG(%s) - C(%s)' % (j, j)] = R244.paired(rep, TOT['CG|' + j], TOT['C|' + j])
            pairs['d: S(%s) - CG(%s)' % (j, j)] = R244.paired(rep, TOT['S|' + j], TOT['CG|' + j])
        for j in ('F0', 'F1', 'F3'):
            for u in ('C', 'CG', 'S'):
                nm = '%s|%s' % (u, j)
                pairs['d: %s(%s) - C-med(P10)' % (u, j)] = R244.paired(rep, TOT[nm], Gc)
                pairs['d: %s(%s) - CL248 %s(%s)' % (u, j, u, j)] = R244.paired(rep, TOT[nm], ref_tot[sysv][nm])
        Rsys['B'] = {'arms': Barm, 'pairs': pairs}
        # ---------------- section 2 (A)
        pw = np.stack([BASE1[int(fold[k])][k] for k in range(n)])                # p_w (0 outside replaceable windows)
        sA = np.where(repl, W.gate_score(pw), np.nan)
        incA = np.where(repl, Q.corr_gain(Rout, pw), 0.0)
        PW['A|s_w'] = sA; PW['A|inc_lam1'] = incA
        A1 = {'tau': {}, 'bins': {}}
        actA = {}
        for tau in K5.A1_TAUS:
            act = repl & np.isfinite(sA) & (sA > tau)
            actA[tau] = act
            A1['tau']['%g' % tau] = blk(rep, PC, dev, act, incA, n_rep, drop=True)
        bins = K5.score_bin(np.where(repl, sA, np.nan))
        for b in range(8):
            m = repl & (bins == b)
            g_ = incA[m]
            A1['bins'][str(b)] = {'windows': int(m.sum()), 'mean_gain': {'value': float(g_.mean()) if m.any() else math.nan},
                                  'win_rate': {'value': float((g_ > 0).mean()) if m.any() else math.nan}}
        # A2: donors by J_r among replaceable windows, all donors of the pool
        Jr = W.gate_score(Rout)
        pp = C.donor_pools([int(tier_p3[k]) for k in r_idx], [int(day[k]) for k in r_idx], [float(Jr[k]) for k in r_idx],
                           [wids[k] for k in r_idx])
        poolR = {int(k): r_idx[pp[j]] for j, k in enumerate(r_idx)}
        pool_n = np.zeros(n, dtype=np.int64)
        for k in r_idx:
            pool_n[k] = len(poolR[int(k)])
        PW['A2|pool_size'] = pool_n
        A2 = {}
        objs = [('i_CL248_CG(F1)', CGact1, np.where(repl, CGlam1, 0.0)[:, None, None] * pw, CGinc1)]
        for tau in K5.A2_TAUS:
            objs.append(('ii_tau%g_lam1' % tau, actA[tau], pw, np.where(actA[tau], incA, 0.0)))
        for nm, act, pcor, real in objs:
            gpl = np.zeros(n); has = np.zeros(n, dtype=bool)
            for k in np.flatnonzero(act):
                pl = poolR[int(k)]
                if len(pl):
                    has[k] = True
                    gpl[k] = K5.placebo_gain(Rout[pl], Jr[k], pcor[k])
            use = act & has
            re_ = np.where(use, real, 0.0); pl_ = np.where(use, gpl, 0.0)
            qr, qp = rep.mean_q(re_), rep.mean_q(pl_)
            A2[nm] = {'acted': int(act.sum()), 'acted_with_pool': int(use.sum()), 'acted_pool_empty': int((act & ~has).sum()),
                      'real_increment': qr, 'placebo_increment': qp, 'excess_real_minus_placebo': rep.mean_q(re_ - pl_),
                      'placebo_over_real': {'value': RP.ratio(qp['value'], qr['value'])}}
            PW['A2|%s|act' % nm] = act.astype(np.int64); PW['A2|%s|real' % nm] = re_; PW['A2|%s|placebo' % nm] = pl_
        # A3: no fitting
        dnat = K5.nat_direction(F1X)
        gnat = K5.g_nat(dnat)
        incA3 = {beta: K5.a3_inc(Rout, dnat, beta) for beta in K5.A3_BETA}
        PW['A3|g_nat'] = gnat
        for beta in K5.A3_BETA:
            PW['A3|inc_beta%g' % beta] = incA3[beta]
        A3 = {}
        actEH7 = None
        for pop, el in (('all', np.ones(n, dtype=bool)), ('replaceable', repl)):
            A3[pop] = {}
            for q in K5.A3_Q:
                sel_ = K5.top_q(gnat, el, K5.quota(q, int(el.sum())))
                act = np.zeros(n, dtype=bool); act[sel_] = True
                for beta in K5.A3_BETA:
                    main = (pop, q, beta) == K5.EH7_CELL
                    A3[pop]['q=%g|beta=%g' % (q, beta)] = blk(rep, PC, dev, act, incA3[beta], n_rep, drop=main)
                    if main:
                        actEH7 = act
        Rsys['A'] = {'A1': A1, 'A2': A2, 'A3': A3}
        # ---------------- section 4 (C)
        incV = np.zeros(n); incG = np.zeros(n)
        for k in r_idx:
            if MV[k] >= 0:
                incV[k] = K5.mode_switch_inc(Rout[k], M6[k], K0[k], MV[k])
            incG[k] = K5.mode_switch_inc(Rout[k], M6[k], K0[k], K2[k])
        incM = K5.a3_inc(Rout, dnat, K5.C2_BETA)
        sc2 = {nm: np.full(n, np.nan) for nm in K5.C2_SCORES}
        sc2['1_g_nat'][r_idx] = gnat[r_idx]
        sc2['2_g_sw'][r_idx] = GSW[r_idx]
        sc2['3_f'][r_idx] = Fw[r_idx]
        sc2['4_rank_g_nat_plus_rank_g_sw'][r_idx] = K5.rank_sum(gnat[r_idx], GSW[r_idx])
        sc2['5_rank_g_nat_plus_rank_f'][r_idx] = K5.rank_sum(gnat[r_idx], Fw[r_idx])
        C1, C2 = {}, {}
        for q in K5.C_Q:
            Qn = K5.quota(q, n_rep)
            aV = np.zeros(n, dtype=bool); aV[K5.top_q(np.where(repl, Fw, 0.0), repl & (Fw > 0), Qn)] = True
            aG = np.zeros(n, dtype=bool); aG[K5.top_q(np.where(repl, -GAP, 0.0), repl, Qn)] = True
            gV, gG = np.where(aV, incV, 0.0), np.where(aG, incG, 0.0)
            C1['q=%g' % q] = {'quota': Qn, 'V': blk(rep, PC, dev, aV, incV, n_rep), 'G': blk(rep, PC, dev, aG, incG, n_rep),
                              'jaccard_V_G': {'value': K5.jaccard(aV, aG)}, 'V_minus_G': rep.mean_q(gV - gG)}
            cell = {'quota': Qn, 'scores': {}, 'minus_score1': {}}
            g1 = None
            for nm in K5.C2_SCORES:
                a_ = np.zeros(n, dtype=bool); a_[K5.top_q(np.where(repl, sc2[nm], 0.0), repl, Qn)] = True
                cell['scores'][nm] = blk(rep, PC, dev, a_, incM, n_rep)
                gi = np.where(a_, incM, 0.0)
                if g1 is None:
                    g1 = gi
                else:
                    cell['minus_score1'][nm] = rep.mean_q(gi - g1)
                if q == K5.C_Q_MAIN:
                    PW['C2|%s|act_q0.05' % nm] = a_.astype(np.int64)
            C2['q=%g' % q] = cell
            if q == K5.C_Q_MAIN:
                PW['C1|V|act_q0.05'] = aV.astype(np.int64); PW['C1|G|act_q0.05'] = aG.astype(np.int64)
        Rsys['C'] = {'C1': C1, 'C2': C2,
                     'f_gt_0_windows': int(np.sum(repl & (Fw > 0))), 'f_eq_1_windows': int(np.sum(repl & (Fw == 1.0))),
                     'forwards_per_window': {'V': fwd(full_fw), 'G': fwd(np.ones(n))}}
        for j in range(6):
            PW['C|votes_%d' % j] = VOT[:, j]
        PW.update({'C|f': Fw, 'C|m_vote': MV, 'C|k0': K0, 'C|k2': K2, 'C|gap': GAP, 'C|g_sw': GSW, 'C|inc_vote_switch': incV,
                   'C|inc_gap_switch': incG})
        # ---------------- section 5 (D)
        Dsec = {}
        for pop, kp in (('all', np.ones(n, dtype=bool)), ('replaceable', repl.copy())):
            o = {'H_nat': rep.mean_q(Hnat, kp)}
            for p_ in K5.PLACEBOS:
                ok = kp & np.isfinite(HP[p_])
                v_ = np.where(np.isfinite(HP[p_]), HP[p_], 0.0)
                o['Hp_nat_' + p_] = rep.mean_q(v_, ok)
                o['diff_H_nat_minus_Hp_' + p_] = rep.mean_q(Hnat - v_, ok)
                o['rho_nat_' + p_] = RP.ratio(o['Hp_nat_' + p_]['value'], o['H_nat']['value'])
                o['n_windows_without_' + p_] = int((kp & ~np.isfinite(HP[p_])).sum())
            Dsec[pop] = o
        Rsys['D'] = Dsec
        PW['D|H_nat'] = Hnat
        for p_ in K5.PLACEBOS:
            PW['D|Hp_nat_' + p_] = HP[p_]
        PW['D|pool_size'] = np.array([len(p_) for p_ in pools0], dtype=np.int64)
        PW['D|H_swap_donor'] = np.array([np.nan if x is None else x for x in Hsw_d])
        out['systems'][str(sysv)] = Rsys
        out['per_fold'][str(sysv)] = per_fold
        checks['systems'][str(sysv)] = chk
        keep_sys[sysv] = {'PW': PW, 'actA': actA, 'actEH7': actEH7, 'Hsw_d': Hsw_d, 'Hnat': Hnat}
        del E, Ytruth, R_of, Rout, M6, BASEB, SS, fits, EPd
    # ==================================================================== three-system quantities
    S = list(PC.SYSTEMS)
    delta = rep.delta
    avg = avg_tree(rep, [out['systems'][str(s)] for s in S])
    # Jaccard between systems
    prs = [(S[a], S[b]) for a in range(3) for b in range(a + 1, 3)]
    jac = {'A1': {}, 'A3_EH7': {}}
    for tau in K5.A1_TAUS:
        jac['A1']['%g' % tau] = {'%d_%d' % (a, b): K5.jaccard(keep_sys[a]['actA'][tau], keep_sys[b]['actA'][tau]) for a, b in prs}
        jac['A1']['%g' % tau]['mean'] = float(np.mean(list(jac['A1']['%g' % tau].values())))
    jac['A3_EH7'] = {'%d_%d' % (a, b): K5.jaccard(keep_sys[a]['actEH7'], keep_sys[b]['actEH7']) for a, b in prs}
    jac['A3_EH7']['mean'] = float(np.mean(list(jac['A3_EH7'].values())))
    out['jaccard_between_systems'] = jac
    out['average'] = avg
    # D: ratios of the averages and comparisons with CL240
    for pop in ('all', 'replaceable'):
        for p_ in K5.PLACEBOS:
            avg['D'][pop]['rho_nat_%s_ratio_of_means' % p_] = RP.ratio(avg['D'][pop]['Hp_nat_' + p_]['value'], avg['D'][pop]['H_nat']['value'])
            avg['D'][pop]['rho_nat_%s_mean_of_ratios' % p_] = float(np.mean([out['systems'][str(s)]['D'][pop]['rho_nat_' + p_] for s in S]))
            avg['D'][pop].pop('rho_nat_' + p_, None)
    s240 = json.load(open(cfg['cl240_summary'], encoding='utf-8'))['summary']
    out['D_CL240_swap_ratios'] = {
        'three_seed': {k_: s240['three_seed'][k_] for k_ in sorted(s240['three_seed']) if k_.startswith('rho_H_') and '_Hdel' not in k_ and not k_.startswith('rho_Hdel')},
        'per_seed': {str(s): {k_: s240['per_seed'][str(s)][k_] for k_ in ('rho_H_donor', 'rho_H_sign', 'rho_H_rot')} for s in S}}
    # ---------------- readings (section 6), three-system average
    pa = avg['B']['pairs']
    ends = {'E1': endpoint(pa['E1: S(F3) - S(F1)']['1_U'], delta), 'E2': endpoint(pa['E2: CG(F3) - CG(F1)']['1_U'], delta),
            'E3': endpoint(avg['C']['C1']['q=%g' % K5.C_Q_MAIN]['V_minus_G'], delta),
            'E4': endpoint(avg['C']['C2']['q=%g' % K5.C_Q_MAIN]['minus_score1']['5_rank_g_nat_plus_rank_f'], delta),
            'E5': endpoint(avg['C']['C2']['q=%g' % K5.C_Q_MAIN]['minus_score1']['4_rank_g_nat_plus_rank_g_sw'], delta),
            'E_H7': endpoint(avg['A']['A3']['all']['q=%g|beta=%g' % K5.EH7_CELL[1:]]['increment_over_Cmed'], delta)}
    ends_sys = {}
    for s in S:
        r_ = out['systems'][str(s)]
        ends_sys[str(s)] = {
            'E1': endpoint(r_['B']['pairs']['E1: S(F3) - S(F1)']['1_U'], delta), 'E2': endpoint(r_['B']['pairs']['E2: CG(F3) - CG(F1)']['1_U'], delta),
            'E3': endpoint(r_['C']['C1']['q=%g' % K5.C_Q_MAIN]['V_minus_G'], delta),
            'E4': endpoint(r_['C']['C2']['q=%g' % K5.C_Q_MAIN]['minus_score1']['5_rank_g_nat_plus_rank_f'], delta),
            'E5': endpoint(r_['C']['C2']['q=%g' % K5.C_Q_MAIN]['minus_score1']['4_rank_g_nat_plus_rank_g_sw'], delta),
            'E_H7': endpoint(r_['A']['A3']['all']['q=%g|beta=%g' % K5.EH7_CELL[1:]]['increment_over_Cmed'], delta)}
    # A1 criteria
    bin_means, bin_empty = [], False
    for b in range(8):
        vals = [out['systems'][str(s)]['A']['A1']['bins'][str(b)]['mean_gain']['value'] for s in S
                if out['systems'][str(s)]['A']['A1']['bins'][str(b)]['windows'] > 0]
        if not vals:
            bin_empty = True
            bin_means.append(None)
        else:
            bin_means.append(float(np.mean(vals)))
    rho_bins = None if bin_empty else C.spearman(list(range(8)), bin_means)
    wr = [out['systems'][str(s)]['A']['A1']['tau']['200']['win_rate_on_acted']['value'] for s in S]
    wr_ok = all(out['systems'][str(s)]['A']['A1']['tau']['200']['acted'] > 0 for s in S)
    wr_mean = float(np.mean(wr)) if wr_ok else None
    npos = {str(s): int(sum(1 for tau in K5.A1_TAUS
                            if out['systems'][str(s)]['A']['A1']['tau']['%g' % tau]['increment_over_Cmed']['value'] > 0)) for s in S}
    jmean = jac['A1']['200']['mean']
    crit = {'1_spearman_bin_mean_gain_vs_bin_index': {'value': rho_bins, 'bin_means': bin_means, 'any_bin_empty_in_all_systems': bin_empty,
                                                      'met': bool(rho_bins is not None and rho_bins >= 0.7)},
            '2_win_rate_tau200_mean_of_systems': {'value': wr_mean, 'per_system': wr, 'met': bool(wr_mean is not None and wr_mean >= 0.6)},
            '3_taus_with_positive_increment_per_system': {'value': npos, 'met': bool(all(v >= 6 for v in npos.values()))},
            '4_mean_pairwise_jaccard_tau200': {'value': jmean, 'met': bool(jmean >= 0.25)}}
    nmet = int(sum(1 for c in crit.values() if c['met']))
    crit['n_met'] = nmet
    crit['reading'] = 'held' if nmet >= 3 else ('not_held' if nmet <= 1 else 'undetermined')
    a2r = {}
    for nm, q in avg['A']['A2'].items():
        v, lo, hi = bval(q['excess_real_minus_placebo'])
        a2r[nm] = {'excess': v, 'low': lo, 'high': hi,
                   'reading': None if lo is None else ('window_specific_component' if lo > 0 else ('shared_direction_explains' if hi >= 0 else 'below_donor_placebo'))}
    v, lo, hi = bval(pa['d: S(F0) - CG(F0)']['1_U'])
    r63 = {'S(F0)-CG(F0)': v, 'low': lo, 'high': hi, 'reading': None if lo is None else ('constrained_projection_regularizes' if lo > 0 else 'borrowed_tuning_asymmetry')}
    r64 = {pop: {'rho_nat_donor_ratio_of_means': avg['D'][pop]['rho_nat_donor_ratio_of_means'],
                 'ge_0.5': bool(avg['D'][pop]['rho_nat_donor_ratio_of_means'] >= 0.5)} for pop in ('all', 'replaceable')}
    out['readings'] = {'delta_mm': delta, 'endpoints_three_system_average': ends, 'endpoints_per_system_descriptive': ends_sys,
                       '6.1_overall': K5.overall_61([ends[k_]['state'] for k_ in ('E1', 'E2', 'E3', 'E4', 'E5')]),
                       '6.2_A1': crit, '6.2_A2': a2r, '6.3': r63, '6.4': r64}
    # per-fold choices at the grid ends (section 3)
    edge = {}
    for u in ('C', 'CG', 'S'):
        for fs in K5.FSETS_B:
            ch = [out['per_fold'][str(s)]['B'][fs][a][u] for s in S for a in range(N_FOLDS)]
            edge['%s|%s' % (u, fs)] = {'folds': len(ch), 'alpha=0.1': int(sum(1 for c in ch if c['alpha'] == 0.1)),
                                       'alpha=1e7': int(sum(1 for c in ch if c['alpha'] == 1e7)),
                                       'lam=2.0': int(sum(1 for c in ch if c['lam'] == 2.0)),
                                       'lam=0': int(sum(1 for c in ch if c['lam'] == 0.0))}
    out['B_grid_end_counts'] = edge
    # ---------------- section 5 checks: CL247 H_nat, CL240 donors
    # (comparisons are recorded, not fatal: a missing reference key is recorded as an error string)
    dchk = {}
    try:
        r247 = json.load(open(cfg['cl247_summary_dry' if dry else 'cl247_summary'], encoding='utf-8'))['results']['section2']
        c247 = {}
        for s in S:
            c247['%d|H_nat' % s] = R244.strip(out['systems'][str(s)]['D']['all']['H_nat']) == r247[str(s)].get('H_nat')
            c247['%d|H_nat_on_replaceable_windows' % s] = \
                R244.strip(out['systems'][str(s)]['D']['replaceable']['H_nat']) == r247[str(s)].get('H_nat_on_replaceable_windows')
        c247['average|H_nat'] = R244.strip(avg['D']['all']['H_nat']) == r247.get('average', {}).get('H_nat')
        c247['average|H_nat_on_replaceable_windows'] = \
            R244.strip(avg['D']['replaceable']['H_nat']) == r247.get('average', {}).get('H_nat_on_replaceable_windows')
        dchk['H_nat_vs_CL247'] = {'reference': 'CL247 v2 dry_out SUMMARY.json' if dry else 'CL247 real SUMMARY.json',
                                  'compared': len(c247), 'not_identical': int(sum(1 for v_ in c247.values() if not v_)), 'detail': c247}
    except Exception as ex:                                                       # noqa: BLE001
        dchk['H_nat_vs_CL247'] = {'error': repr(ex)}
    try:
        if dry:
            rsw = json.load(open(cfg['cl245_summary_dry'], encoding='utf-8'))['results']['A_etilde0']
            refname = 'CL245 dry_out SUMMARY.json A_etilde0 (same stand-in truth, CL240 code path)'
        else:
            rsw, refname = s240, 'CL240 real SUMMARY.json'
        csw, mine3 = {}, []
        for s in S:
            m_ = A240.mean(wids, keep_sys[s]['Hsw_d'])['value']
            mine3.append(m_)
            csw['%d|Hp_donor' % s] = {'mine': m_, 'reference': rsw['per_seed'][str(s)]['Hp_donor']['value'],
                                      'bitwise': m_ == rsw['per_seed'][str(s)]['Hp_donor']['value']}
        m3 = sum(mine3) / 3.0
        csw['three_seed|Hp_donor'] = {'mine': m3, 'reference': rsw['three_seed']['Hp_donor']['value'],
                                      'bitwise': m3 == rsw['three_seed']['Hp_donor']['value']}
        if not dry:
            for s in S:
                with open(cfg['cl240_per_window'][str(s)], newline='', encoding='utf-8') as f:
                    rr = list(csv.DictReader(f))
                nd = 0
                for r_, x in zip(rr, keep_sys[s]['Hsw_d']):
                    nd += (('' if x is None else repr(float(x))) != r_['Hp_donor'])
                csw['%d|per_window_Hp_donor_differing_cells' % s] = nd
        dchk['swap_donor_bound_vs_CL240'] = {'reference': refname, 'detail': csw,
                                             'all_bitwise': all((v_['bitwise'] if isinstance(v_, dict) else v_ == 0) for v_ in csw.values())}
    except Exception as ex:                                                       # noqa: BLE001
        dchk['swap_donor_bound_vs_CL240'] = {'error': repr(ex)}
    dchk['identity_e_prime_eq_e_all_bitwise'] = all(checks['systems'][str(s)]['D_identity_e_prime_eq_e']['windows_not_bitwise'] == 0 for s in S)
    checks['D'] = dchk
    checks['section1_regression'] = regression
    # ---------------- outputs
    os.makedirs(out_dir)
    m_ = {'started': started, 'finished': time.strftime('%Y-%m-%d %H:%M:%S %z'), 'numpy': np.__version__,
          'script_sha256': {f: R244.sha256_file(os.path.join(HERE, f)) for f in ('cl253_run.py', 'cl253_core.py') + BOUND},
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
        lg('[cl253] STOP: section-1 regression failed')
        return 4


if __name__ == '__main__':
    sys.exit(main())
