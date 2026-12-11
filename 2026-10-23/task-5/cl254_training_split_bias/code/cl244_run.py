"""CL244 driver (241): SPEC_CL244_v1_0.md (7f650e9e...) section 5 with RULING_CL244_STOP_01 (36e82f8b...).

Subcommands
  replay  - no truth: replays CL243's stored actions / C-PI gains through this script's paired-difference code and
            compares every CL243 'diff|...' quantity bit for bit (brief step 1, last test).
  run     - one process, three systems.  Per system pass 1 reads the truth once (H5Truth, check_split first) plus the S0
            row of every ledger shard; corrections and the learned priors are fitted from e in memory; pass 2 reads the
            ledger only and scores every action (full) and the additive approximation (cheap).  The three-seed ensemble
            uses the three systems' S0 outputs and the same truth in the same process.

Nesting (CL243 implementation detail 6): outer fold a; the held-out windows of inner fold b (b != a) are scored with a
model / prior fitted on the days whose fold is not in {a, b}; the outer fold's windows with one fitted on the days not
in {a}.  Selection of lambda / alpha: maximum U over the training days' windows (zero extension, day-equal, agg3),
exact ties -> smaller lambda, then larger alpha.  Thresholds for the S-PI versions: v1.2 candidate_table /
select_candidate on the held-out scores, as CL243.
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

N_FOLDS = 5
STRATS = ('P3', 'P10')
LVARS = ('rep', 'all')
FULL_SRC = ('P3', 'P10', 'Lrep', 'Lall')
CHEAP_SRC = ('P10', 'Lrep', 'Lall')
TOL_LABEL_MM = 1e-6
TOL_CL243_MM = 1e-9


def sha256_file(path):
    h = hashlib.sha256()
    with open(path, 'rb') as f:
        for b in iter(lambda: f.read(1 << 22), b''):
            h.update(b)
    return h.hexdigest()


def strip(o):
    if isinstance(o, dict):
        return {str(k): strip(v) for k, v in o.items() if not str(k).startswith('_')}
    if isinstance(o, (list, tuple)):
        return [strip(v) for v in o]
    if isinstance(o, np.floating):
        return float(o)
    if isinstance(o, np.integer):
        return int(o)
    if isinstance(o, np.ndarray):
        return o.tolist()
    if isinstance(o, float) and not math.isfinite(o):
        return repr(o)
    return o


def load_env(cfg):
    sys.path.insert(0, cfg['v12_code'])
    from cl162 import core as PC
    from cl162 import labels as LB
    from cl162 import report as RP
    checks = {}
    for name, (path, want) in cfg['files'].items():
        got = sha256_file(path)
        checks[name] = got
        if got != want:
            raise RuntimeError('%s SHA %s != %s' % (name, got, want))
    dev = PC.Dev(cfg['features'], verify=True, load_x=False)
    lab = LB.open_label_table(cfg['table'], cfg['features'], real_unlock=cfg['label_unlock'])
    SI = RP.load_stat_inference(cfg['stat_inference'])
    rep = RP.Reporter(dev, lab, float(cfg['delta']), SI, RP.Options())
    return PC, RP, dev, lab, rep, checks


def paired(rep, ua, ub):
    """Paired difference (per window ua - ub, three-level aggregation, day series, nominal band) - CL243 code path."""
    return {'1_U': rep.mean_q(np.asarray(ua, dtype=np.float64) - np.asarray(ub, dtype=np.float64))}


def read_cl243_actions(path):
    with open(path, newline='', encoding='utf-8') as f:
        return list(csv.DictReader(f))


def acts_from_cl243(PC, dev, rows, name, kind):
    a = PC.Actions(dev, kind)
    for k, r in enumerate(rows):
        if r['window_id'] != dev.window_id[k]:
            raise RuntimeError('CL243 actions order')
        if int(r[name + '|act']):
            a.g[k] = True
            b = int(r[name + '|best'])
            if kind == 'swap':
                a.row[k] = b
                a.o[k] = int(dev.row_o[b])
            else:
                a.o[k] = b
    return a


# ================================================================================================ replay (no truth)
def replay(cfg, out_dir, log):
    PC, RP, dev, lab, rep, checks = load_env(cfg)
    S243 = json.load(open(cfg['cl243_summary'], encoding='utf-8'))['results']
    res, worst = {}, 0
    collect = {}
    for si, sysv in enumerate(PC.SYSTEMS):
        rows = read_cl243_actions(cfg['cl243_actions'][str(sysv)])
        R = {}
        for st in STRATS:
            for pol, kind in (('S', 'swap'), ('D', 'del')):
                for v in ('nested', 'always', 'positive'):
                    nm = '%s-PI|%s|%s' % (pol, st, v)
                    uw = PC.window_values(dev, lab, si, acts_from_cl243(PC, dev, rows, nm, kind))
                    for c in ('full', 'x'):
                        g = np.array([float(r['C-PI|%s|%s|gain' % (st, c)]) for r in rows])
                        R['diff|%s - C-PI|%s' % (nm, c)] = paired(rep, uw, g)
        collect[sysv] = R
    for sysv, R in collect.items():
        for k, q in R.items():
            ref = S243['systems'][str(sysv)][k]['1_U']
            got = strip(q['1_U'])
            same = got == ref
            res['%s|%s' % (sysv, k)] = same
            worst += (not same)
    names = list(collect[PC.SYSTEMS[0]])
    for k in names:
        got = strip(rep.average([collect[s][k] for s in PC.SYSTEMS])['1_U'])
        same = got == S243['average'][k]['1_U']
        res['average|%s' % k] = same
        worst += (not same)
    os.makedirs(out_dir)
    with open(os.path.join(out_dir, 'REPLAY.json'), 'w', encoding='utf-8') as f:
        json.dump({'quantities_compared': len(res), 'not_identical': worst, 'detail': res, 'inputs': checks}, f, indent=1, sort_keys=True)
    log('[cl244 replay] compared %d, not identical %d' % (len(res), worst))
    return 0 if worst == 0 else 3


# ================================================================================================ run
def run(cfg, out_dir, log):
    from cl131 import ledger as L
    from cl131 import scoring as SC
    from cl131 import cache_build as CB
    from cl131.common import tools_sha256
    started = time.strftime('%Y-%m-%d %H:%M:%S %z')
    if os.path.exists(out_dir):
        raise SystemExit('%s exists' % out_dir)
    PC, RP, dev, lab, rep, fchecks = load_env(cfg)
    from cl162 import features_v1 as FV
    if tools_sha256() != cfg['tools_sha256']:
        raise RuntimeError('tools_sha256')
    checks = {'inputs': fchecks, 'systems': {}}
    n = dev.n
    wids = list(dev.window_id)
    fold, day, rec, v0, repl = dev.fold, dev.day, dev.rec, dev.v0, dev.repl
    dry = cfg.get('dryrun')
    with open(os.path.join(cfg['features'], 'eval_windows.csv'), newline='', encoding='utf-8') as f:
        ev = {r['window_id']: r for r in csv.DictReader(f)}
    Nw = np.array([int(ev[w]['N_w']) for w in wids], dtype=np.float64)
    Lw = dev.L.astype(np.float64)
    # ---------------- window-level decision-time features
    x_o = np.load(os.path.join(cfg['features'], 'x_o.npy'), mmap_mode='r')
    ctx_pos = [FV.X_O_NAMES.index('ctx_' + nm) for nm in FV.CTX_NAMES]
    ctx = np.full((n, 18), np.nan)
    for k in np.flatnonzero(repl):
        ctx[k] = np.asarray(x_o[int(dev.widx[k]) * C.K])[ctx_pos]
    _, crows = CB.cache_index(cfg['cache'])
    ego2 = np.empty((n, 2))
    for k, w in enumerate(wids):
        meta, z = CB.load_window(cfg['cache'], crows[w])
        p = np.asarray(z['s0_obj_trajs'][0])[:, 0:2].astype(np.float64)
        V = FV.valid_frames(np.asarray(z['s0_obj_trajs_mask'][0]).astype(bool))
        ego2[k] = [float(np.hypot(*FV.last2_velocity(p, V))) if len(V) >= 2 else 0.0, FV.path_length(p, V)]
    d_ego = float(np.max(np.abs(ego2[repl] - ctx[repl][:, 16:18])))
    checks['ego_features_vs_feature_table_max_abs_diff'] = d_ego
    if d_ego > 1e-9:
        raise RuntimeError('recomputed ego speed / path length differ from the feature table: %r' % d_ego)
    # ---------------- i0 / o0 for S-PI-cheap
    idx_oi = np.load(os.path.join(cfg['features'], 'index_oi.npy'), mmap_mode='r')
    i0 = np.full(n, -1, dtype=np.int64)
    for k in np.flatnonzero(repl):
        wi = int(dev.widx[k]); a0, Lk = int(dev.row_off[wi]), int(dev.L[k])
        rr = np.asarray(idx_oi[a0:a0 + Lk])           # o = 1 rows: i = 0..L-1
        if not (np.all(rr[:, 1] == 1) and np.array_equal(rr[:, 2], np.arange(Lk))):
            raise RuntimeError('index_oi layout')
        i0[k] = int(np.argmin(rr[:, 3]))
        if int(rr[i0[k], 3]) != C.K + 1:
            raise RuntimeError('%s: min r_i is not 15' % wids[k])
    O0 = C.K - 1                                         # o0 = slot 14 (0-based row 13)
    folds_k = [np.flatnonzero(fold == a) for a in range(N_FOLDS)]
    keys = [frozenset({a}) for a in range(N_FOLDS)] + [frozenset({a, b}) for a in range(N_FOLDS) for b in range(a + 1, N_FOLDS)]
    allowed = {K: ~np.isin(fold, sorted(K)) for K in keys}
    elig = {K: repl & allowed[K] for K in keys}

    def key_of(a, g):
        return frozenset({a, g})                         # g == a -> {a}

    out = {'systems': {}, 'average': {}, 'per_fold': {}}
    store = {}
    Y0s, y_ref, ydig = {}, None, None
    for si, sysv in enumerate(PC.SYSTEMS):
        sd = [x for x in cfg['seeds'] if int(x['system']) == sysv][0]
        lrows = L._ledger_rows(sd['ledger'])
        if sorted(lrows) != sorted(wids):
            raise RuntimeError('ledger windows')
        log('[cl244] %d pass 1' % sysv)
        if dry:
            truth = None
        else:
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
                y = np.round(Y0[k], 0) + tt * np.array([0.4 + 0.01 * (k % 7), -0.3])     # same for every system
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
            ydig, y_ref = hy.hexdigest(), Y0 - E
        elif hy.hexdigest() != ydig and not dry:
            raise RuntimeError('truth differs across systems')
        Y0s[sysv] = Y0
        chk = {'truth_gate': gate, 'pass1_seconds': round(time.time() - t0, 1), 'truth_identical_to_first': hy.hexdigest() == ydig}
        # ---------------- strata priors (CL243) and per-key prior / median arrays
        pri = {st: {K: P.build_prior(E, v0, day, rec, elig[K], st) for K in keys} for st in STRATS}
        EB, MED = {}, {}
        fb = 0
        for st in STRATS:
            for K in keys:
                p = pri[st][K]
                arr = np.empty((n, 30, 2)); med = np.empty((n, 30, 2))
                meds = {s: Q.stratum_median(E, np.flatnonzero(elig[K] & (p['strata'] == s))) for s in p['prior']}
                for k in range(n):
                    s = int(p['strata'][k])
                    if s not in p['prior']:
                        fb += 1
                        q = pri['P3'][K]; s3 = int(q['strata'][k])
                        arr[k], med[k] = q['prior'][s3], Q.stratum_median(E, np.flatnonzero(elig[K] & (q['strata'] == s3)))
                    else:
                        arr[k], med[k] = p['prior'][s], meds[s]
                EB[(st, K)], MED[(st, K)] = arr, med
        chk['empty_layer_fallbacks'] = fb
        # ---------------- corrections
        R, G, PRED = {}, {}, {}
        per_fold = {}
        outer_arr = lambda D_: np.stack([D_[key_of(int(fold[k]), int(fold[k]))][k] for k in range(n)])  # noqa: E731
        for st in STRATS:
            eb_o = np.stack([EB[(st, frozenset({int(fold[k])}))][k] for k in range(n)])
            md_o = np.stack([MED[(st, frozenset({int(fold[k])}))][k] for k in range(n)])
            G['C-mean|%s' % st] = Q.corr_gain(E, eb_o)
            G['C-med|%s' % st] = Q.corr_gain(E, md_o)
            # C-shrink: lambda per outer fold from inner held-out windows
            gsh = np.empty(n); sel = []
            for a in range(N_FOLDS):
                train_days = set(range(len(dev.day_names))) - dev.fold_days(a)
                keep = dev.days_mask(train_days)
                tr = np.flatnonzero(fold != a)
                eb_in = np.stack([EB[(st, key_of(a, int(fold[k])))][k] for k in tr])
                cands = []
                for lam in Q.LAMBDAS:
                    g = np.zeros(n); g[tr] = Q.corr_gain(E[tr], lam * eb_in)
                    cands.append({'lam': lam, 'alpha': None, 'U': PC.agg3(dev, g, keep)['mean']})
                ch = Q.select_lam_alpha(cands)
                te = folds_k[a]
                gsh[te] = Q.corr_gain(E[te], ch['lam'] * eb_o[te])
                sel.append({'outer_fold': a, 'lam': ch['lam'], 'inner_U': ch['U'], 'candidates': cands})
            G['C-shrink|%s' % st] = gsh
            per_fold['C-shrink|%s' % st] = sel
        # C-learn (two feature sets / domains)
        X = {'all': np.column_stack([ego2, Nw / 100.0, Lw / 100.0, v0, S0S]),
             'rep': np.column_stack([ctx, Nw / 100.0, Lw / 100.0, v0, S0S])}
        dom = {'all': np.ones(n, dtype=bool), 'rep': repl.copy()}
        Ef = E.reshape(n, 60)
        Lprior = {}
        for var in LVARS:
            Xv, D_ = X[var], dom[var]
            gl = np.zeros(n); sel = []
            PL = {a: np.zeros((n, 30, 2)) for a in range(N_FOLDS)}      # S-PI-L priors per outer fold
            fits = {}

            def fit(K, alpha):
                key = (K, alpha)
                if key not in fits:
                    m = allowed[K] & D_
                    fits[key] = Q.Ridge(Xv[m], Ef[m], alpha)
                return fits[key]
            for a in range(N_FOLDS):
                train_days = set(range(len(dev.day_names))) - dev.fold_days(a)
                keep = dev.days_mask(train_days)
                tr = np.flatnonzero((fold != a) & D_)
                cands = []
                for alpha in Q.ALPHAS:
                    pred = np.empty((len(tr), 30, 2))
                    for b in range(N_FOLDS):
                        if b == a:
                            continue
                        mb = fold[tr] == b
                        pred[mb] = fit(key_of(a, b), alpha).predict(Xv[tr[mb]]).reshape(-1, 30, 2)
                    for lam in Q.LAMBDAS:
                        g = np.zeros(n); g[tr] = Q.corr_gain(E[tr], lam * pred)
                        cands.append({'lam': lam, 'alpha': alpha, 'U': PC.agg3(dev, g, keep)['mean']})
                ch = Q.select_lam_alpha(cands)
                te = np.flatnonzero((fold == a) & D_)
                pte = fit(frozenset({a}), ch['alpha']).predict(Xv[te]).reshape(-1, 30, 2)
                gl[te] = Q.corr_gain(E[te], ch['lam'] * pte)
                # S-PI-L priors for outer fold a: lam* x ridge(alpha*) fitted without {a, g}
                for g_ in range(N_FOLDS):
                    m = np.flatnonzero((fold == g_) & repl)
                    PL[a][m] = ch['lam'] * fit(key_of(a, g_), ch['alpha']).predict(Xv[m]).reshape(-1, 30, 2)
                sel.append({'outer_fold': a, 'lam': ch['lam'], 'alpha': ch['alpha'], 'inner_U': ch['U'], 'candidates': cands})
            G['C-learn-%s' % var] = gl
            per_fold['C-learn-%s' % var] = sel
            Lprior['L' + var] = PL
        for nm, g in G.items():
            res = {'1_U': rep.mean_q(g), '2_action_rate_count': {'value': 1.0, 'acted': n, 'windows': n},
                   '1_U_replaceable_only_zero_extended': rep.mean_q(np.where(repl, g, 0.0))}
            for key_, ind in (('D<0', g < 0), ('D<-Delta', g < -rep.delta), ('D>Delta', g > rep.delta)):
                res['5_share_of_acted_' + key_] = {'value': float(ind.mean())}
                res['5_ind_' + key_] = rep.mean_q(ind.astype(float), band=False)
            R[nm] = res
        # ---------------- pass 2: score all actions (full) and the additive approximation (cheap)
        log('[cl244] %d pass 2' % sysv)
        SC_ = {(m, src, a): (np.full(n, np.nan), np.full(n, -1, dtype=np.int64))
               for m, srcs in (('full', FULL_SRC), ('cheap', CHEAP_SRC)) for src in srcs for a in range(N_FOLDS)}
        r2 = np.full(n, np.nan)
        mx = {'label_D': 0.0}
        t0 = time.time()
        for k, w in enumerate(wids):
            if not repl[k]:
                continue
            arrays, side = L.load_shard(sd['ledger'], lrows[w])
            kind = np.asarray(arrays['a_type']).astype(np.int64)
            s0 = int(np.flatnonzero(kind == C.A_S0)[0])
            Y, _ = C.top1_xy(arrays['traj'], arrays['probs'])
            sw = kind == C.A_REP
            wi = int(dev.widx[k]); a0, M = int(dev.row_off[wi]), int(dev.n_rows[wi]); Lk = int(dev.L[k])
            o_l = np.asarray(arrays['o_slot'])[sw].astype(np.int64); i_l = np.asarray(arrays['i_index'])[sw].astype(np.int64)
            if int(sw.sum()) != M or not (np.array_equal(o_l, dev.row_o[a0:a0 + M]) and np.array_equal(i_l, dev.row_i[a0:a0 + M])):
                raise RuntimeError('%s: swaps vs x_oi rows' % w)
            D = C.gains(Y, s0, Y[s0] - E[k])
            mx['label_D'] = max(mx['label_D'], float(np.max(np.abs(D[sw] - lab['D'][si, 0, a0:a0 + M]))))
            g = int(fold[k])
            Yc = Q.cheap_Y(Y, sw, s0, Lk, O0, int(i0[k]))
            r2[k] = Q.r2_flat(Yc[sw] - Yc[s0], Y[sw] - Y[s0])
            pri_of = {}
            for a in range(N_FOLDS):
                for st in STRATS:
                    pri_of[(st, a)] = EB[(st, key_of(a, g))][k]
                for var in LVARS:
                    pri_of[('L' + var, a)] = Lprior['L' + var][a][k]
            for m, srcs, YY in (('full', FULL_SRC, Y), ('cheap', CHEAP_SRC, Yc)):
                idx = [(src, a) for src in srcs for a in range(N_FOLDS)]
                dh = P.dhat(YY, s0, np.stack([pri_of[x] for x in idx]))
                for p_, (src, a) in enumerate(idx):
                    j, val = P.best_first(dh[p_][sw])
                    SC_[(m, src, a)][0][k], SC_[(m, src, a)][1][k] = val, a0 + j
            if (k + 1) % 500 == 0:
                log('[cl244]   pass 2 %d windows %.0f s' % (k + 1, time.time() - t0))
        chk.update(pass2_seconds=round(time.time() - t0, 1), max_abs_diff=mx)
        if not dry and mx['label_D'] > TOL_LABEL_MM:
            raise RuntimeError('label reconciliation %r' % mx)
        # ---------------- nested selection of the S-PI versions
        r_idx = np.flatnonzero(repl)
        acts_all, UW = {}, {}
        for m, srcs in (('full', FULL_SRC), ('cheap', CHEAP_SRC)):
            for src in srcs:
                parts, sels = [], []
                for a in range(N_FOLDS):
                    train_days = set(range(len(dev.day_names))) - dev.fold_days(a)
                    tr = r_idx[fold[r_idx] != a]; te = r_idx[fold[r_idx] == a]
                    sc, bst = SC_[(m, src, a)]
                    cands = PC.candidate_table(dev, lab, si, 'swap', train_days, {None: (tr, sc[tr], bst[tr], sc[tr])})
                    ch = PC.select_candidate(cands)
                    parts.append(PC.apply_threshold(dev, 'swap', sc[te], bst[te], ch['tau'], te, pred=sc[te]))
                    sels.append({'outer_fold': a, 'chosen': ch})
                acts = PC.merge(parts, dev)
                nm = 'S-PI-%s|%s' % (m, src)
                res, _ = rep.policy(si, acts, nm, 'swap')
                res.update(rep.item9(si, acts))
                res['x_selections'] = sels
                R[nm] = res
                acts_all[nm] = acts
                UW[nm] = PC.window_values(dev, lab, si, acts)
                # argmax of the outer-fold scores (always-act choice)
                acts_all[nm + '|argmax'] = np.array([SC_[(m, src, int(fold[k]))][1][k] if repl[k] else -1 for k in range(n)])
        for src in CHEAP_SRC:
            same = acts_all['S-PI-cheap|%s|argmax' % src][r_idx] == acts_all['S-PI-full|%s|argmax' % src][r_idx]
            a_c, a_f = acts_all['S-PI-cheap|%s' % src], acts_all['S-PI-full|%s' % src]
            both = a_c.g & a_f.g
            R['S-PI-cheap|%s' % src]['x_same_argmax_as_full_share_of_replaceable'] = {'value': float(same.mean()), 'same': int(same.sum()), 'windows': int(len(r_idx))}
            R['S-PI-cheap|%s' % src]['x_same_action_as_full_share_of_both_acted'] = {
                'value': float((a_c.row[both] == a_f.row[both]).mean()) if both.any() else math.nan, 'both_acted': int(both.sum())}
        fin = np.isfinite(r2)
        R['cheap_R2'] = {'window_distribution': C.quantiles(r2[fin]), 'n_undefined': int((~fin & repl).sum()),
                         'day_equal_mean': rep.mean_q(np.where(fin, r2, 0.0), fin, band=False)}
        # forward counts per window (all 2,915 windows)
        fw = {'correction': np.ones(n), 'S-PI-full': np.where(repl, 1 + C.K * Lw, 1.0),
              'S-PI-cheap': np.where(repl, 28 + Lw, 1.0), 'ensemble': np.full(n, 3.0)}
        R['forwards'] = {k_: {'median_all': float(np.median(v)), 'mean_all': float(v.mean()),
                              'median_replaceable': float(np.median(v[repl])), 'mean_replaceable': float(v[repl].mean())}
                         for k_, v in fw.items()}
        store[sysv] = {'G': G, 'UW': UW, 'acts': acts_all, 'r2': r2}
        out['systems'][str(sysv)] = R
        out['per_fold'][str(sysv)] = per_fold
        checks['systems'][str(sysv)] = chk
        del E
    # ---------------- ensemble (same truth for every system)
    y = y_ref
    Yens = Q.ensemble(np.stack([Y0s[s] for s in PC.SYSTEMS]))
    for si, sysv in enumerate(PC.SYSTEMS):
        g = Q.ens_gain(Y0s[sysv], Yens, y)
        store[sysv]['G']['ensemble'] = g
        res = {'1_U': rep.mean_q(g), '2_action_rate_count': {'value': 1.0, 'acted': n, 'windows': n}}
        for key_, ind in (('D<0', g < 0), ('D<-Delta', g < -rep.delta), ('D>Delta', g > rep.delta)):
            res['5_share_of_acted_' + key_] = {'value': float(ind.mean())}
        out['systems'][str(sysv)]['ensemble'] = res
    del y, y_ref
    # ---------------- three-system averages, C-best, paired differences
    done = list(PC.SYSTEMS)
    names = [k for k in out['systems'][str(done[0])] if isinstance(out['systems'][str(done[0])][k], dict) and '1_U' in out['systems'][str(done[0])][k]]
    for nm in names:
        out['average'][nm] = rep.average([out['systems'][str(s)][nm] for s in done])
    corr_names = ['C-mean|P3', 'C-mean|P10', 'C-med|P3', 'C-med|P10', 'C-shrink|P3', 'C-shrink|P10', 'C-learn-all', 'C-learn-rep']
    cb = max(corr_names, key=lambda c: (out['average'][c]['1_U']['value'], -corr_names.index(c)))
    out['C_best'] = {'chosen': cb, 'candidates_three_system_U': {c: out['average'][c]['1_U']['value'] for c in corr_names}}
    pairs = [('1: S-PI(P10) - C-best', 'S-PI-full|P10', ('G', cb)),
             ('2a: S-PI-L(rep) - C-learn-rep', 'S-PI-full|Lrep', ('G', 'C-learn-rep')),
             ('2b: S-PI-L(all) - C-learn-all', 'S-PI-full|Lall', ('G', 'C-learn-all')),
             ('3a: S-PI-L(rep) - S-PI(P10)', 'S-PI-full|Lrep', ('UW', 'S-PI-full|P10')),
             ('3b: S-PI-L(all) - S-PI(P10)', 'S-PI-full|Lall', ('UW', 'S-PI-full|P10')),
             ('4: S-PI-cheap(P10) - S-PI(P10)', 'S-PI-cheap|P10', ('UW', 'S-PI-full|P10')),
             ('5: S-PI(P10) - ensemble', 'S-PI-full|P10', ('G', 'ensemble'))]
    out['paired'] = {'systems': {}, 'average': {}}
    for lab_, a_nm, (bk, b_nm) in pairs:
        per = []
        for s in done:
            q = paired(rep, store[s]['UW'][a_nm], store[s][bk][b_nm])
            out['paired']['systems'].setdefault(str(s), {})[lab_] = q
            per.append(q)
        out['paired']['average'][lab_] = rep.average(per)
    # ---------------- CL243 reproduction checks (S-PI P3 / P10 nested actions and C-mean gains)
    c243 = {}
    for s in done:
        rows = read_cl243_actions(cfg['cl243_actions'][str(s)])
        for st in STRATS:
            a = store[s]['acts']['S-PI-full|%s' % st]
            g_ok = all(int(rows[k]['S-PI|%s|nested|act' % st]) == int(a.g[k]) for k in range(n))
            r_ok = all((not a.g[k]) or int(rows[k]['S-PI|%s|nested|best' % st]) == int(a.row[k]) for k in range(n))
            gd = max(abs(float(rows[k]['C-PI|%s|full|gain' % st]) - store[s]['G']['C-mean|%s' % st][k]) for k in range(n))
            c243['%s|%s' % (s, st)] = {'S-PI nested actions identical': bool(g_ok and r_ok), 'C-mean vs C-PI max abs diff': gd}
            if not dry and (not (g_ok and r_ok) or gd > TOL_CL243_MM):
                raise RuntimeError('CL243 reproduction failed %s %s' % (s, st))
    checks['cl243_reproduction'] = c243
    # ---------------- outputs
    os.makedirs(out_dir)
    meta = {'started': started, 'finished': time.strftime('%Y-%m-%d %H:%M:%S %z'), 'numpy': np.__version__,
            'script_sha256': {f: sha256_file(os.path.join(HERE, f)) for f in ('cl244_run.py', 'cl244_core.py', 'cl243_core.py', 'cl240_core.py')},
            'spec_sha256': cfg['spec_sha256'], 'ruling_sha256': cfg['ruling_sha256'], 'delta_mm': rep.delta}
    with open(os.path.join(out_dir, 'SUMMARY.json'), 'w', encoding='utf-8') as f:
        json.dump(strip({'meta': meta, 'results': out}), f, indent=1, sort_keys=True)
    with open(os.path.join(out_dir, 'RUN_CHECKS.json'), 'w', encoding='utf-8') as f:
        json.dump(strip(checks), f, indent=1, sort_keys=True)
    for s in done:
        st_ = store[s]
        gn = sorted(st_['G']); an = sorted(k for k in st_['acts'] if not k.endswith('|argmax'))
        with open(os.path.join(out_dir, 'PER_WINDOW_s%d.csv' % s), 'w', newline='', encoding='utf-8') as f:
            w = csv.writer(f, lineterminator='\n')
            w.writerow(['window_id', 'fold', 'cheap_R2'] + ['gain|' + k for k in gn] +
                       ['%s|%s' % (k, c) for k in an for c in ('act', 'best', 'score', 'tau', 'U_w')])
            for k, wid in enumerate(wids):
                row = [wid, int(fold[k]), '' if not np.isfinite(st_['r2'][k]) else repr(float(st_['r2'][k]))]
                row += [repr(float(st_['G'][g][k])) for g in gn]
                for nm in an:
                    a = st_['acts'][nm]
                    row += [int(a.g[k]), int(a.row[k]) if a.g[k] else '', repr(float(a.score[k])), repr(float(a.tau[k])),
                            repr(float(st_['UW'][nm][k]))]
                w.writerow(row)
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
