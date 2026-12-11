"""CL245 driver (241): SPEC_CL245_v1_0.md (097348a2...) section 3.

Subcommands
  replay  - no truth: CL244's stored per-window C-med (P10) gains through this script's "never-acting S-PI-c" total
            and aggregation; U and band compared with CL244 SUMMARY.json bit for bit (brief step 1, third test).
  run     - one process, three systems.  Pass 1 reads the truth once per system (H5Truth, check_split first) and the
            ledger S0 rows; corrections etilde (C-med P10, exclusion sets of size 1-3), residuals, R-mean / R-learn
            priors and the C-c selections are built in memory; pass 2 reads only the ledger and computes section A
            (CL240 analyze_window with the truth replaced by y + etilde, also once with etilde = 0 as a check against
            CL240) and scores every replaceable window for S-PI-c (full and cheap).

Reuses unchanged: cl240_core / cl240_run (CL240 frozen), cl243_core (CL243 frozen), cl244_core / cl244_run (CL244 frozen).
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

N_FOLDS = 5
PRIORS = ('Rmean', 'Rrep', 'Rall')
TOL_LABEL_MM = 1e-6
TOL_G_MM = 1e-9


def sha256_file(path):
    return R244.sha256_file(path)


# ================================================================================================ replay (no truth)
def replay(cfg, out_dir, log):
    PC, RP, dev, lab, rep, checks = R244.load_env(cfg)
    S244 = json.load(open(cfg['cl244_summary'], encoding='utf-8'))['results']
    res = {}
    per = []
    for sysv in PC.SYSTEMS:
        with open(cfg['cl244_per_window'][str(sysv)], newline='', encoding='utf-8') as f:
            rows = list(csv.DictReader(f))
        if [r['window_id'] for r in rows] != list(dev.window_id):
            raise RuntimeError('CL244 per-window order')
        G = np.array([float(r['gain|C-med|P10']) for r in rows])
        q = {'1_U': rep.mean_q(Z.never_act_total(G))}
        per.append(q)
        res[str(sysv)] = R244.strip(q['1_U']) == S244['systems'][str(sysv)]['C-med|P10']['1_U']
    res['average'] = R244.strip(rep.average(per)['1_U']) == S244['average']['C-med|P10']['1_U']
    bad = sum(1 for v in res.values() if not v)
    os.makedirs(out_dir)
    with open(os.path.join(out_dir, 'REPLAY.json'), 'w', encoding='utf-8') as f:
        json.dump({'compared': len(res), 'not_identical': bad, 'detail': res, 'inputs': checks}, f, indent=1, sort_keys=True)
    log('[cl245 replay] compared %d, not identical %d' % (len(res), bad))
    return 0 if bad == 0 else 3


# ================================================================================================ helpers
def features(cfg, dev, FV, CB, Nw, Lw, S0S):
    """CL244 feature sets: 'all' (20 columns, every window) and 'rep' (36 columns, replaceable windows)."""
    n = dev.n
    x_o = np.load(os.path.join(cfg['features'], 'x_o.npy'), mmap_mode='r')
    ctx_pos = [FV.X_O_NAMES.index('ctx_' + nm) for nm in FV.CTX_NAMES]
    ctx = np.full((n, 18), np.nan)
    for k in np.flatnonzero(dev.repl):
        ctx[k] = np.asarray(x_o[int(dev.widx[k]) * C.K])[ctx_pos]
    _, crows = CB.cache_index(cfg['cache'])
    ego2 = np.empty((n, 2))
    for k, w in enumerate(dev.window_id):
        meta, z = CB.load_window(cfg['cache'], crows[w])
        p = np.asarray(z['s0_obj_trajs'][0])[:, 0:2].astype(np.float64)
        V = FV.valid_frames(np.asarray(z['s0_obj_trajs_mask'][0]).astype(bool))
        ego2[k] = [float(np.hypot(*FV.last2_velocity(p, V))) if len(V) >= 2 else 0.0, FV.path_length(p, V)]
    d = float(np.max(np.abs(ego2[dev.repl] - ctx[dev.repl][:, 16:18])))
    if d > 1e-9:
        raise RuntimeError('ego features differ from the feature table: %r' % d)
    return ({'all': np.column_stack([ego2, Nw / 100.0, Lw / 100.0, dev.v0, S0S]),
             'rep': np.column_stack([ctx, Nw / 100.0, Lw / 100.0, dev.v0, S0S])}, d)


def i0_of(cfg, dev):
    idx_oi = np.load(os.path.join(cfg['features'], 'index_oi.npy'), mmap_mode='r')
    i0 = np.full(dev.n, -1, dtype=np.int64)
    for k in np.flatnonzero(dev.repl):
        wi = int(dev.widx[k]); a0, Lk = int(dev.row_off[wi]), int(dev.L[k])
        rr = np.asarray(idx_oi[a0:a0 + Lk])
        if not (np.all(rr[:, 1] == 1) and np.array_equal(rr[:, 2], np.arange(Lk))) or int(rr[:, 3].min()) != C.K + 1:
            raise RuntimeError('index_oi layout / r_i')
        i0[k] = int(np.argmin(rr[:, 3]))
    return i0


def qblock(rep, total, inc, act, pred, delta, n):
    """Quantities of one version: total U (band), increment over C-med (band, = paired difference 1 for S-PI-c),
    action rate, shares among acted, predicted vs realized on acted windows."""
    out = {'1_U_total': rep.mean_q(total), '1_U_increment_over_Cmed': rep.mean_q(inc),
           '2_action_rate_count': {'value': float(act.sum()) / n, 'acted': int(act.sum()), 'windows': n},
           '2_action_rate_day_mean': rep.mean_q(act.astype(float), band=False)}
    real = np.where(act, inc, 0.0)
    for key_, ind in (('D<0', act & (real < 0)), ('D<-Delta', act & (real < -delta)), ('D>Delta', act & (real > delta))):
        out['5_share_of_acted_' + key_] = {'value': float(ind.sum()) / float(act.sum()) if act.any() else math.nan}
    if act.any() and pred is not None:
        out['9_pred_mean_acted'] = rep.mean_q(np.where(act, pred, 0.0), act)
        out['9_real_mean_acted'] = rep.mean_q(real, act)
        out['9_pred_minus_real_acted'] = rep.mean_q(np.where(act, pred - real, 0.0), act)
    return out


# ================================================================================================ run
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
    dry = cfg.get('dryrun')
    checks = {'inputs': fchecks, 'systems': {}}
    n = dev.n
    wids = list(dev.window_id)
    fold, day, rec, v0, repl = dev.fold, dev.day, dev.rec, dev.v0, dev.repl
    # CL240 aggregation objects (section A, so that etilde = 0 reproduces CL240 exactly)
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
    meta = {w: (wq0[w]['vehicle_day'], wq0[w]['recording_id']) for w in wids}
    A240 = R240.Agg(ES, SI240, city, meta)
    tiers = [C.speed_tier(float(wq0[w]['v0_mps'])) for w in wids]
    days240 = [meta[w][0] for w in wids]
    Lw240 = [int(wq0[w]['L_w']) for w in wids]
    if Lw240 != [int(x) for x in dev.L]:
        raise RuntimeError('L_w differs between the window table and the feature table')
    repl240 = [k for k in range(n) if Lw240[k] >= 1]
    with open(os.path.join(cfg['features'], 'eval_windows.csv'), newline='', encoding='utf-8') as f:
        ev = {r['window_id']: r for r in csv.DictReader(f)}
    Nw = np.array([int(ev[w]['N_w']) for w in wids], dtype=np.float64)
    Lw = dev.L.astype(np.float64)
    i0 = i0_of(cfg, dev)
    keys = Z.all_keys(3)
    allowed = {K: ~np.isin(fold, sorted(K)) for K in keys}
    elig = {K: repl & allowed[K] for K in keys}
    out = {'systems': {}, 'average': {}, 'per_fold': {}, 'A': {}, 'A_etilde0': {}}
    rowsA, rowsA0, Eall, Rall_, DswA, DswA0 = {}, {}, {}, {}, {}, {}
    store = {}
    ydig = None
    S0S_by = {}
    for si, sysv in enumerate(PC.SYSTEMS):
        sd = [x for x in cfg['seeds'] if int(x['system']) == sysv][0]
        lrows = L._ledger_rows(sd['ledger'])
        if sorted(lrows) != wids:
            raise RuntimeError('ledger windows')
        # ---------------- pass 1
        log('[cl245] %d pass 1' % sysv)
        truth = None
        if not dry:
            with open(sd['unlock'], encoding='utf-8') as f:
                truth = SC.H5Truth('dev', cfg['h5'], cfg['cache'], 'scoring', json.load(f))
        E = np.empty((n, 30, 2)); J0 = np.empty(n); Y0 = np.empty((n, 30, 2)); S0S = np.empty((n, 15))
        hy = hashlib.sha256()
        t0 = time.time()
        for k, w in enumerate(wids):
            arrays, side = L.load_shard(sd['ledger'], lrows[w])
            kind = np.asarray(arrays['a_type']).astype(np.int64)
            s0 = int(np.flatnonzero(kind == C.A_S0)[0])
            yy, _ = C.top1_xy(arrays['traj'][s0:s0 + 1], arrays['probs'][s0:s0 + 1])
            Y0[k] = yy[0]
            S0S[k] = Q.s0_summary(arrays['traj'][s0], arrays['probs'][s0])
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
        gate = {'dryrun': True} if dry else truth.gate
        del truth
        if ydig is None:
            ydig = hy.hexdigest()
        elif hy.hexdigest() != ydig and not dry:
            raise RuntimeError('truth differs across systems')
        chk = {'truth_gate': gate, 'pass1_seconds': round(time.time() - t0, 1), 'truth_identical_to_first': hy.hexdigest() == ydig}
        Ytruth = Y0 - E                                                   # y (in memory only)
        # ---------------- corrections etilde (C-med P10, CL244 code path) for every exclusion set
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
        G_of = {K: Q.corr_gain(E, np.stack([et(K, k) for k in range(n)])) for K in keys if len(K) <= 2}
        Rout = np.stack([R_of[frozenset({int(fold[k])})][k] for k in range(n)])
        Etil = np.stack([MED[frozenset({int(fold[k])})][k] for k in range(n)])
        Gc = Q.corr_gain(E, Etil)                                         # = CL244 C-med (P10)
        # ---------------- priors for section B
        mkeys = [K for K in keys if len(K) <= 2]
        PM = {}
        fbm = 0
        for K in mkeys:
            p = P.build_prior(R_of[K], v0, day, rec, elig[K], 'P10')
            p3 = P.build_prior(R_of[K], v0, day, rec, elig[K], 'P3')
            arr = np.empty((n, 30, 2))
            for k in range(n):
                v_, used = Z.lookup(p['prior'], p['strata'], k, lambda kk: p3['prior'][int(p3['strata'][kk])])
                arr[k] = v_; fbm += used
            PM[K] = arr
        chk['rmean_empty_layer_fallbacks'] = fbm
        X, dfeat = features(cfg, dev, FV, CB, Nw, Lw, S0S)
        chk['ego_features_vs_feature_table_max_abs_diff'] = dfeat
        dom = {'Rrep': repl.copy(), 'Rall': np.ones(n, dtype=bool), 'Rmean': np.ones(n, dtype=bool)}
        Xv = {'Rrep': X['rep'], 'Rall': X['all']}
        fits = {}

        def fit(pr, K, alpha):
            key = (pr, K, alpha)
            if key not in fits:
                m = allowed[K] & dom[pr]
                fits[key] = Q.Ridge(Xv[pr][m], R_of[K][m].reshape(-1, 60), alpha)
            return fits[key]

        def prior_vals(pr, K, alpha, idx):
            if pr == 'Rmean':
                return PM[K][idx]
            return fit(pr, K, alpha).predict(Xv[pr][idx]).reshape(-1, 30, 2)
        # C-c selection (lambda; alpha for R-learn) and S-PI-c priors per outer fold
        Cinc = {}
        SP = {pr: {a: np.zeros((n, 30, 2)) for a in range(N_FOLDS)} for pr in PRIORS}
        per_fold = {}
        for pr in PRIORS:
            inc_out = np.zeros(n); sel = []
            alphas = (None,) if pr == 'Rmean' else Q.ALPHAS
            for a in range(N_FOLDS):
                train_days = set(range(len(dev.day_names))) - dev.fold_days(a)
                keep = dev.days_mask(train_days)
                tr = np.flatnonzero((fold != a) & dom[pr])
                Rtr = np.stack([R_of[Z.model_key(a, fold[k])][k] for k in tr])
                cands = []
                for alpha in alphas:
                    ph = np.empty((len(tr), 30, 2))
                    for b in range(N_FOLDS):
                        if b == a:
                            continue
                        mb = fold[tr] == b
                        ph[mb] = prior_vals(pr, Z.model_key(a, b), alpha, tr[mb])
                    for lam in Q.LAMBDAS:
                        inc = np.zeros(n); inc[tr] = Q.corr_gain(Rtr, lam * ph)
                        cands.append({'lam': lam, 'alpha': alpha, 'U': PC.agg3(dev, inc, keep)['mean']})
                ch = Q.select_lam_alpha(cands)
                te = np.flatnonzero((fold == a) & dom[pr])
                inc_out[te] = Q.corr_gain(Rout[te], ch['lam'] * prior_vals(pr, frozenset({a}), ch['alpha'], te))
                for g_ in range(N_FOLDS):
                    m = np.flatnonzero((fold == g_) & repl)
                    v_ = prior_vals(pr, Z.model_key(a, g_), ch['alpha'], m)
                    SP[pr][a][m] = v_ if pr == 'Rmean' else ch['lam'] * v_     # R-mean: unscaled prior (as CL243 S-PI)
                sel.append({'outer_fold': a, 'lam': ch['lam'], 'alpha': ch['alpha'], 'inner_U': ch['U'], 'candidates': cands})
            Cinc[pr] = inc_out
            per_fold['C-c|' + pr] = sel
        # ---------------- pass 2 (ledger only)
        log('[cl245] %d pass 2' % sysv)
        pools_r = C.donor_pools(tiers, days240, [float(C.ade_mm(Y0[k], Ytruth[k] + Etil[k])) for k in range(n)], wids)
        pools_0 = C.donor_pools(tiers, days240, list(J0), wids)
        SC_ = {(m, pr, a): (np.full(n, np.nan), np.full(n, -1, dtype=np.int64), np.full(n, np.nan))
               for m in ('full', 'cheap') for pr in PRIORS for a in range(N_FOLDS)}
        rA, rA0, dA, dA0 = [], [], [], []
        pooledA = {'D': [], 'g': [], 'cos': [], 'mabs': []}; pooledA0 = {'D': [], 'g': [], 'cos': [], 'mabs': []}
        mx = {'label_D': 0.0}
        t0 = time.time()
        for k, w in enumerate(wids):
            arrays, side = L.load_shard(sd['ledger'], lrows[w])
            kind = np.asarray(arrays['a_type']).astype(np.int64)
            s0 = int(np.flatnonzero(kind == C.A_S0)[0])
            Y, _ = C.top1_xy(arrays['traj'], arrays['probs'])
            sw = kind == C.A_REP
            for tag, ycur, pools, Ed, rows_, dsw_, pooled in (
                    ('A', Ytruth[k] + Etil[k], pools_r, Rout, rA, dA, pooledA),
                    ('A0', Ytruth[k] + 0.0, pools_0, E - 0.0, rA0, dA0, pooledA0)):
                o_, D_, per_, _ = C.analyze_window(kind, arrays['o_slot'], arrays['i_index'], Y, s0, ycur, Lw240[k], si + 1, k,
                                                   lambda idx, Ed=Ed: Ed[idx], None, pools[k])
                o_.update(window_id=w, tier=tiers[k], pool_size=len(pools[k]))
                rows_.append(o_); dsw_.append(D_[sw].copy())
                for key_ in pooled:
                    if per_:
                        pooled[key_].append(per_[key_])
            if not repl[k]:
                continue
            wi = int(dev.widx[k]); a0, M = int(dev.row_off[wi]), int(dev.n_rows[wi]); Lk = int(dev.L[k])
            o_l = np.asarray(arrays['o_slot'])[sw].astype(np.int64); i_l = np.asarray(arrays['i_index'])[sw].astype(np.int64)
            if int(sw.sum()) != M or not (np.array_equal(o_l, dev.row_o[a0:a0 + M]) and np.array_equal(i_l, dev.row_i[a0:a0 + M])):
                raise RuntimeError('%s: swaps vs x_oi rows' % w)
            Draw = C.gains(Y, s0, Ytruth[k])
            mx['label_D'] = max(mx['label_D'], float(np.max(np.abs(Draw[sw] - lab['D'][si, 0, a0:a0 + M]))))
            g = int(fold[k])
            Ks = [Z.model_key(a, g) for a in range(N_FOLDS)]
            Dc = C.gains(Y, s0, np.stack([Y[s0] - R_of[K][k] for K in Ks]))[:, sw]       # (5, M) realized D_c per outer fold
            Yc = Q.cheap_Y(Y, sw, s0, Lk, C.K - 1, int(i0[k]))
            for m, YY in (('full', Y), ('cheap', Yc)):
                idx = [(pr, a) for pr in PRIORS for a in range(N_FOLDS)]
                dh = P.dhat(YY, s0, np.stack([SP[pr][a][k] for pr, a in idx]))
                for p_, (pr, a) in enumerate(idx):
                    j, val = P.best_first(dh[p_][sw])
                    s_, b_, u_ = SC_[(m, pr, a)]
                    s_[k], b_[k], u_[k] = val, a0 + j, Dc[a, j]
            if (k + 1) % 500 == 0:
                log('[cl245]   pass 2 %d windows %.0f s' % (k + 1, time.time() - t0))
        chk.update(pass2_seconds=round(time.time() - t0, 1), max_abs_diff=mx)
        if not dry and mx['label_D'] > TOL_LABEL_MM:
            raise RuntimeError('label reconciliation %r' % mx)
        rowsA[sysv], rowsA0[sysv] = {'rows': rA, 'pooled': {k_: np.concatenate(v) for k_, v in pooledA.items()}}, \
            {'rows': rA0, 'pooled': {k_: np.concatenate(v) for k_, v in pooledA0.items()}}
        DswA[sysv], DswA0[sysv] = dA, dA0
        Rall_[sysv], Eall[sysv] = Rout, E
        # ---------------- S-PI-c nested selection
        Rsys = {}
        r_idx = np.flatnonzero(repl)
        Rsys['C-med|P10 (baseline)'] = {'1_U_total': rep.mean_q(Gc)}
        Rsys['S-PI-c never acts (= baseline)'] = {'1_U_total': rep.mean_q(Z.never_act_total(Gc))}
        UW = {}
        for m in ('full', 'cheap'):
            for pr in PRIORS:
                act = np.zeros(n, dtype=bool); inc = np.zeros(n); pred = np.zeros(n); bst = np.full(n, -1, dtype=np.int64)
                sels = []
                for a in range(N_FOLDS):
                    train_days = set(range(len(dev.day_names))) - dev.fold_days(a)
                    keep = dev.days_mask(train_days)
                    tr = r_idx[fold[r_idx] != a]; te = r_idx[fold[r_idx] == a]
                    s_, b_, u_ = SC_[(m, pr, a)]
                    cands = Z.grid_candidates(PC, dev, s_[tr], u_[tr], tr, keep)
                    ch = PC.select_candidate(cands)
                    on = te[np.isfinite(s_[te]) & (s_[te] > ch['tau'])]
                    act[on] = True; inc[on] = u_[on]; pred[on] = s_[on]; bst[on] = b_[on]
                    sels.append({'outer_fold': a, 'chosen': ch})
                total = Z.total_with_action(Gc, act, inc)
                nm = 'S-PI-c|%s|%s' % (m, pr)
                res = qblock(rep, total, np.where(act, inc, 0.0), act, pred, rep.delta, n)
                res['x_selections'] = sels
                Rsys[nm] = res
                UW[nm] = total
                store.setdefault(sysv, {})[nm + '|act'] = (act, bst)
        for pr in PRIORS:
            nm = 'C-c|' + pr
            total = Gc + Cinc[pr]
            res = {'1_U_total': rep.mean_q(total), '1_U_increment_over_Cmed': rep.mean_q(Cinc[pr]),
                   '2_action_rate_count': {'value': 1.0, 'acted': n, 'windows': n}}
            for key_, ind in (('D<0', Cinc[pr] < 0), ('D<-Delta', Cinc[pr] < -rep.delta), ('D>Delta', Cinc[pr] > rep.delta)):
                res['5_share_of_acted_' + key_] = {'value': float(ind.mean())}
            Rsys[nm] = res
            UW[nm] = total
        for pr in PRIORS:
            same = (store[sysv]['S-PI-c|cheap|%s|act' % pr][1] == store[sysv]['S-PI-c|full|%s|act' % pr][1])
            both = store[sysv]['S-PI-c|cheap|%s|act' % pr][0] & store[sysv]['S-PI-c|full|%s|act' % pr][0]
            Rsys['S-PI-c|cheap|%s' % pr]['x_same_action_as_full_share_of_both_acted'] = {
                'value': float(same[both].mean()) if both.any() else math.nan, 'both_acted': int(both.sum())}
        Rsys['forwards'] = {k_: {'median_all': float(np.median(v)), 'mean_all': float(v.mean())} for k_, v in (
            ('baseline / C-c', np.ones(n)), ('S-PI-c full', np.where(repl, 1 + C.K * Lw, 1.0)),
            ('S-PI-c cheap', np.where(repl, 28 + Lw, 1.0)))}
        # paired differences
        pairs = {}
        for m in ('full', 'cheap'):
            for pr in PRIORS:
                pairs['1: S-PI-c(%s,%s) - C-med(P10)' % (m, pr)] = R244.paired(rep, UW['S-PI-c|%s|%s' % (m, pr)], Gc)
                pairs['2: S-PI-c(%s,%s) - C-c(%s)' % (m, pr, pr)] = R244.paired(rep, UW['S-PI-c|%s|%s' % (m, pr)], UW['C-c|' + pr])
        for pr in PRIORS:
            pairs['3: C-c(%s) - C-med(P10)' % pr] = R244.paired(rep, UW['C-c|' + pr], Gc)
        Rsys['_pairs'] = pairs
        # CL244 reproduction of the baseline
        with open(cfg['cl244_per_window'][str(sysv)], newline='', encoding='utf-8') as f:
            g244 = np.array([float(r['gain|C-med|P10']) for r in csv.DictReader(f)])
        chk['Cmed_P10_vs_CL244_max_abs_diff'] = float(np.max(np.abs(Gc - g244)))
        chk['Cmed_P10_vs_CL244_bitwise'] = bool(np.array_equal(Gc, g244))
        if not dry and chk['Cmed_P10_vs_CL244_max_abs_diff'] > TOL_G_MM:
            raise RuntimeError('baseline differs from CL244 C-med P10')
        out['systems'][str(sysv)] = Rsys
        out['per_fold'][str(sysv)] = per_fold
        checks['systems'][str(sysv)] = chk
        del E, Ytruth, R_of, Rout
    # ---------------- three-system averages
    names = [k for k, v in out['systems'][str(PC.SYSTEMS[0])].items() if isinstance(v, dict) and '1_U_total' in v]
    for nm in names:
        per = [out['systems'][str(s)][nm] for s in PC.SYSTEMS]
        out['average'][nm] = rep.average([{k: v for k, v in p_.items() if isinstance(v, dict) and 'value' in v} for p_ in per])
    out['pairs'] = {'systems': {str(s): out['systems'][str(s)].pop('_pairs') for s in PC.SYSTEMS}}
    out['pairs']['average'] = {k: rep.average([out['pairs']['systems'][str(s)][k] for s in PC.SYSTEMS])
                               for k in out['pairs']['systems'][str(PC.SYSTEMS[0])]}
    # ---------------- section A (CL240 summarize on the residual), and etilde = 0 vs CL240
    seeds240 = [{'system': s} for s in PC.SYSTEMS]
    chkA, chkA0 = {}, {}
    SA = R240.summarize(A240, wids, rowsA, seeds240, repl240, Rall_, DswA, chkA, {'dryrun': True})
    SA0 = R240.summarize(A240, wids, rowsA0, seeds240, repl240, Eall, DswA0, chkA0, {'dryrun': True})
    SA['pt4'].pop('per_window'); SA0['pt4'].pop('per_window')
    out['A'], out['A_etilde0'] = SA, SA0
    ref = json.load(open(cfg['cl240_summary'], encoding='utf-8'))['summary']
    got0 = json.loads(json.dumps(R240.strip(SA0), sort_keys=True, allow_nan=False))
    diffs = []

    def cmp(a, b, path):
        if isinstance(a, dict) and isinstance(b, dict):
            for k in sorted(set(a) | set(b)):
                cmp(a.get(k), b.get(k), path + '/' + str(k))
        elif isinstance(a, list) and isinstance(b, list) and len(a) == len(b):
            for i_, (x, y) in enumerate(zip(a, b)):
                cmp(x, y, '%s[%d]' % (path, i_))
        elif a != b:
            diffs.append(path)
    cmp(got0, ref, '')
    checks['A_etilde0_vs_CL240_summary'] = {'identical': not diffs, 'n_differing_leaves': len(diffs), 'first_differing': diffs[:20]}
    pwdiff = {}
    for si, sysv in enumerate(PC.SYSTEMS):
        with open(cfg['cl240_per_window'][str(sysv)], newline='', encoding='utf-8') as f:
            ref_rows = list(csv.DictReader(f))
        nd = 0
        for r_, o_ in zip(ref_rows, rowsA0[sysv]['rows']):
            for c in ref_rows[0]:
                x = o_[c]
                xs = '' if x is None else (repr(float(x)) if isinstance(x, float) else str(x))
                nd += (xs != r_[c])
        pwdiff[str(sysv)] = nd
    checks['A_etilde0_vs_CL240_per_window_differing_cells'] = pwdiff
    # ---------------- outputs
    os.makedirs(out_dir)
    m_ = {'started': started, 'finished': time.strftime('%Y-%m-%d %H:%M:%S %z'), 'numpy': np.__version__,
          'script_sha256': {f: sha256_file(os.path.join(HERE, f)) for f in
                            ('cl245_run.py', 'cl245_core.py', 'cl244_run.py', 'cl244_core.py', 'cl243_core.py', 'cl240_run.py', 'cl240_core.py')},
          'spec_sha256': cfg['spec_sha256'], 'delta_mm': rep.delta}
    with open(os.path.join(out_dir, 'SUMMARY.json'), 'w', encoding='utf-8') as f:
        json.dump(R244.strip({'meta': m_, 'results': out}), f, indent=1, sort_keys=True)
    with open(os.path.join(out_dir, 'RUN_CHECKS.json'), 'w', encoding='utf-8') as f:
        json.dump(R244.strip(checks), f, indent=1, sort_keys=True)
    for sysv in PC.SYSTEMS:
        cols = ['window_id', 'H', 'W', 'Hdel', 'Wdel', 'Hp_donor', 'Hp_sign', 'Hp_rot', 'Wp_donor', 'pt1_spearman']
        with open(os.path.join(out_dir, 'PER_WINDOW_A_s%d.csv' % sysv), 'w', newline='', encoding='utf-8') as f:
            w = csv.writer(f, lineterminator='\n')
            w.writerow(cols)
            for o_ in rowsA[sysv]['rows']:
                w.writerow(['' if o_[c] is None else (repr(float(o_[c])) if isinstance(o_[c], float) else o_[c]) for c in cols])
    return 0


def main(argv=None):
    ap = argparse.ArgumentParser()
    sub = ap.add_subparsers(dest='cmd', required=True)
    for c in ('run', 'replay'):
        r = sub.add_parser(c)
        r.add_argument('--config', required=True)
        r.add_argument('--out', required=True)
    a = ap.parse_args(argv)
    with open(a.config, encoding='utf-8') as f:
        cfg = json.load(f)
    lg = lambda s: print(s, file=sys.stderr, flush=True)  # noqa: E731
    return (run if a.cmd == 'run' else replay)(cfg, a.out, lg)


if __name__ == '__main__':
    sys.exit(main())
