"""CL248 driver (241): SPEC_CL248_v1_1.md (c9493dc0...) section 3 with AMENDMENT_01 (decoupled tuning).

One process, three systems.  Pass 1 reads the truth once per system (H5Truth, check_split first) and every ledger
shard (S0 summary, F1 block, F2 / F3 offset statistics - feature functions get no truth); the C-med (P10) correction
for every exclusion set, the residuals (CL245 rule), the ridge fits per feature set, the C / CG selections are built in
memory; pass 2 reads the ledger only and scores every replaceable window for S(Fj).

Arms: C(Fj), CG(Fj), S(Fj) for Fj in F0..F3 (alpha grid of the spec), plus the check arms C / S on F0 with CL245's
alpha grid ('F0@245'), compared bit for bit with CL245 (real run: CL245 real SUMMARY; dry run: CL245 dry SUMMARY,
same stand-in truth).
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

N_FOLDS = 5
FSETS = ('F0', 'F1', 'F2', 'F3')
CHECK = 'F0@245'
ALL_SETS = FSETS + (CHECK,)
TOL_LABEL_MM = 1e-6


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
    with open(os.path.join(cfg['features'], 'eval_windows.csv'), newline='', encoding='utf-8') as f:
        ev = {r['window_id']: r for r in csv.DictReader(f)}
    Nw = np.array([int(ev[w]['N_w']) for w in wids], dtype=np.float64)
    Lw = dev.L.astype(np.float64)
    i0 = R245.i0_of(cfg, dev)
    keys = Z.all_keys(3)
    allowed = {K: ~np.isin(fold, sorted(K)) for K in keys}
    elig = {K: repl & allowed[K] for K in keys}
    out = {'systems': {}, 'average': {}, 'per_fold': {}}
    totals = {}
    ydig = None
    for si, sysv in enumerate(PC.SYSTEMS):
        sd = [x for x in cfg['seeds'] if int(x['system']) == sysv][0]
        lrows = L._ledger_rows(sd['ledger'])
        if sorted(lrows) != wids:
            raise RuntimeError('ledger windows')
        # ---------------- pass 1: truth + every shard (features take no truth)
        log('[cl248] %d pass 1' % sysv)
        truth = None
        if not dry:
            with open(sd['unlock'], encoding='utf-8') as f:
                truth = SC.H5Truth('dev', cfg['h5'], cfg['cache'], 'scoring', json.load(f))
        E = np.empty((n, 30, 2)); J0 = np.empty(n); Y0 = np.empty((n, 30, 2)); S0S = np.empty((n, 15))
        F1X = np.empty((n, 122)); F2X = np.full((n, 120), np.nan); F3X = np.full((n, 120), np.nan)
        ncheap_bad = 0
        hy = hashlib.sha256()
        t0 = time.time()
        for k, w in enumerate(wids):
            arrays, side = L.load_shard(sd['ledger'], lrows[w])
            kind = np.asarray(arrays['a_type']).astype(np.int64)
            s0 = int(np.flatnonzero(kind == C.A_S0)[0])
            yy, _ = C.top1_xy(arrays['traj'][s0:s0 + 1], arrays['probs'][s0:s0 + 1])
            Y0[k] = yy[0]
            S0S[k] = Q.s0_summary(arrays['traj'][s0], arrays['probs'][s0])
            F1X[k] = W.f1_extra(arrays['traj'][s0], arrays['probs'][s0])
            if repl[k]:
                Y, _ = C.top1_xy(arrays['traj'], arrays['probs'])
                sw = kind == C.A_REP
                Lk = int(dev.L[k])
                o_l = np.asarray(arrays['o_slot'])[sw].astype(np.int64); i_l = np.asarray(arrays['i_index'])[sw].astype(np.int64)
                if not (np.array_equal(o_l, np.repeat(np.arange(1, C.K + 1), Lk)) and np.array_equal(i_l, np.tile(np.arange(Lk), C.K))):
                    raise RuntimeError('%s: swap order' % w)
                d = Y[sw] - Y[s0][None]
                cs = W.cheap_set(Lk, C.K, C.K - 1, int(i0[k]))
                ncheap_bad += int(len(cs) != Lk + C.K - 1)
                F2X[k] = W.delta_stats(d[cs])
                F3X[k] = W.delta_stats(d)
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
        if ncheap_bad:
            raise RuntimeError('cheap set size differs from L_w + 13 in %d windows' % ncheap_bad)
        chk = {'truth_gate': gate, 'pass1_seconds': round(time.time() - t0, 1), 'truth_identical_to_first': hy.hexdigest() == ydig,
               'cheap_set_size_is_Lw_plus_13_in_every_replaceable_window': True}
        # ---------------- etilde (C-med P10) for every exclusion set, residuals (CL245 code path)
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
        # ---------------- feature sets
        Xb, dfeat = R245.features(cfg, dev, FV, CB, Nw, Lw, S0S)
        F0 = Xb['rep']
        X = {'F0': F0, 'F1': np.column_stack([F0, F1X]), 'F2': np.column_stack([F0, F1X, F2X]),
             'F3': np.column_stack([F0, F1X, F3X]), CHECK: F0}
        chk['n_features'] = {k_: int(v_.shape[1]) for k_, v_ in X.items()}
        chk['ego_features_vs_feature_table_max_abs_diff'] = dfeat
        grids = {k_: (Q.ALPHAS if k_ == CHECK else W.ALPHAS) for k_ in ALL_SETS}
        fits = {}

        def fit(fs, K, alpha):
            key = (fs, K, alpha)
            if key not in fits:
                m = allowed[K] & repl
                fits[key] = Q.Ridge(X[fs][m], R_of[K][m].reshape(-1, 60), alpha)
            return fits[key]

        def pred(fs, K, alpha, idx):
            return fit(fs, K, alpha).predict(X[fs][idx]).reshape(-1, 30, 2)
        r_idx = np.flatnonzero(repl)
        per_fold = {}

        def keep_of(a):
            return dev.days_mask(set(range(len(dev.day_names))) - dev.fold_days(a))
        # ================= coupled tuning (CL245 C-c): F0 only, CL245 alpha grid; arms Cc / CGc / Sc
        Cinc_c = np.zeros(n); PRc = {a: np.zeros((n, 30, 2)) for a in range(N_FOLDS)}; sel = []
        for a in range(N_FOLDS):
            keep = keep_of(a)
            tr = np.flatnonzero((fold != a) & repl)
            Rtr = np.stack([R_of[Z.model_key(a, fold[k])][k] for k in tr])
            cands = []
            for alpha in grids[CHECK]:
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
            sel.append({'outer_fold': a, 'lam': ch['lam'], 'alpha': ch['alpha'], 'inner_U': ch['U'], 'candidates': cands})
        per_fold['coupled|lam_alpha|F0'] = sel
        cg_c_inc = np.zeros(n); cg_c_act = np.zeros(n, dtype=bool); cg_c_sc = np.full(n, np.nan); sels = []
        tau_inf_ok = True
        for a in range(N_FOLDS):
            keep = keep_of(a)
            tr = r_idx[fold[r_idx] != a]; te = r_idx[fold[r_idx] == a]
            sc = W.gate_score(PRc[a])
            u = np.zeros(n)
            for k in r_idx:
                u[k] = Q.corr_gain(R_of[Z.model_key(a, fold[k])][k], PRc[a][k])
            ch = PC.select_candidate(Z.grid_candidates(PC, dev, sc[tr], u[tr], tr, keep))
            gi, ga = W.gated(u[te], sc[te], ch['tau'])
            cg_c_inc[te], cg_c_act[te], cg_c_sc[te] = gi, ga, sc[te]
            tau_inf_ok &= bool(np.array_equal(W.gated(u[te], sc[te], -math.inf)[0], Cinc_c[te]))
            sels.append({'outer_fold': a, 'chosen': ch})
        per_fold['coupled|tau|CG|F0'] = sels
        chk['coupled_CG_tau_minus_inf_equals_C'] = tau_inf_ok
        # ================= decoupled tuning (v1.1)
        BASE, Cinc, Clam, CGinc, CGact, CGscore = {}, {}, {}, {}, {}, {}
        dec_ok = True
        for fs in FSETS:
            BASE[fs] = {a: np.zeros((n, 30, 2)) for a in range(N_FOLDS)}
            Cinc[fs] = np.zeros(n); Clam[fs] = {}
            CGinc[fs] = np.zeros(n); CGact[fs] = np.zeros(n, dtype=bool); CGscore[fs] = np.full(n, np.nan)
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
                    BASE[fs][a][m] = ph[fold[tr] == g_] if g_ != a else pred(fs, frozenset({a}), al, m)
                # C: lambda in {0, ..., 1}
                cC = []
                for lam in Q.LAMBDAS:
                    inc = np.zeros(n); inc[tr] = Q.corr_gain(Rtr, lam * ph)
                    cC.append({'lam': lam, 'alpha': None, 'U': PC.agg3(dev, inc, keep)['mean']})
                chC = Q.select_lam_alpha(cC)
                Cinc[fs][te] = Q.corr_gain(Rout[te], chC['lam'] * BASE[fs][a][te])
                Clam[fs][a] = chC['lam']
                # check: single lambda grid {lam_C}, tau = -inf -> CG equals C window by window
                pC = chC['lam'] * BASE[fs][a][te]
                dec_ok &= bool(np.array_equal(W.gated(Q.corr_gain(Rout[te], pC), W.gate_score(pC), -math.inf)[0], Cinc[fs][te]))
                # CG: (lambda, tau) jointly
                cG = []
                for lam in W.LAM_GATED:
                    p = lam * ph
                    for c in Z.grid_candidates(PC, dev, W.gate_score(p), Q.corr_gain(Rtr, p), tr, keep):
                        c['lam'] = lam
                        cG.append(c)
                chG = W.select_joint(cG, PC.SEL_TOL_MM)
                p = chG['lam'] * BASE[fs][a][te]
                sc = W.gate_score(p)
                gi, ga = W.gated(Q.corr_gain(Rout[te], p), sc, chG['tau'])
                CGinc[fs][te], CGact[fs][te], CGscore[fs][te] = gi, ga, sc
                sel.append({'outer_fold': a, 'alpha': al, 'alpha_errors': errs, 'C_lam': chC['lam'], 'C_inner_U': chC['U'],
                            'C_candidates': cC, 'CG_chosen': chG})
            per_fold['decoupled|' + fs] = sel
        chk['decoupled_single_lambda_tau_minus_inf_CG_equals_C'] = dec_ok
        if not (tau_inf_ok and dec_ok):
            raise RuntimeError('CG / C identity check failed')
        # ---------------- pass 2: S scoring (ledger only); decoupled 4 x 5 x 12 priors + coupled 5
        log('[cl248] %d pass 2' % sysv)
        idx = [(fs, a, lam) for fs in FSETS for a in range(N_FOLDS) for lam in W.LAM_GATED] + [('coupled', a, None) for a in range(N_FOLDS)]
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
            pri = np.stack([(PRc[a][k] if fs == 'coupled' else lam * BASE[fs][a][k]) for fs, a, lam in idx])
            for c0 in range(0, len(idx), CH):
                dh = P.dhat(Y, s0, pri[c0:c0 + CH])
                for p_, x in enumerate(idx[c0:c0 + CH]):
                    j, val = P.best_first(dh[p_][sw])
                    s_, b_, u_ = SS[x]
                    s_[k], b_[k], u_[k] = val, a0 + j, Dc[x[1], j]
            if (cnt + 1) % 500 == 0:
                log('[cl248]   pass 2 %d windows %.0f s' % (cnt + 1, time.time() - t0))
        chk.update(pass2_seconds=round(time.time() - t0, 1), max_abs_diff=mx)
        if not dry and mx['label_D'] > TOL_LABEL_MM:
            raise RuntimeError('label reconciliation %r' % mx)
        # ---------------- S thresholds: decoupled (lambda, tau) jointly; coupled tau only (CL245)
        Rsys = {'C-med|P10 (baseline)': {'1_U_total': rep.mean_q(Gc)}}
        TOT = {'baseline': Gc}

        def s_arm(keys_of_a, joint):
            act = np.zeros(n, dtype=bool); inc = np.zeros(n); prd = np.zeros(n); sels = []
            for a in range(N_FOLDS):
                keep = keep_of(a)
                tr = r_idx[fold[r_idx] != a]; te = r_idx[fold[r_idx] == a]
                cands = []
                for x in keys_of_a(a):
                    s_, b_, u_ = SS[x]
                    for c in Z.grid_candidates(PC, dev, s_[tr], u_[tr], tr, keep):
                        c['lam'] = x[2]
                        c['_x'] = x
                        cands.append(c)
                ch = W.select_joint(cands, PC.SEL_TOL_MM) if joint else PC.select_candidate(cands)
                s_, b_, u_ = SS[ch['_x']]
                on = te[np.isfinite(s_[te]) & (s_[te] > ch['tau'])]
                act[on] = True; inc[on] = u_[on]; prd[on] = s_[on]
                sels.append({'outer_fold': a, 'chosen': {k_: v_ for k_, v_ in ch.items() if k_ != '_x'}})
            return act, inc, prd, sels
        for fs in FSETS:
            act, inc, prd, sels = s_arm(lambda a, fs=fs: [(fs, a, lam) for lam in W.LAM_GATED], True)
            tot = Z.total_with_action(Gc, act, inc)
            Rsys['S|' + fs] = R245.qblock(rep, tot, np.where(act, inc, 0.0), act, prd, rep.delta, n)
            TOT['S|' + fs] = tot
            per_fold['decoupled|S|' + fs] = sels
        act, inc, prd, sels = s_arm(lambda a: [('coupled', a, None)], False)
        tot = Z.total_with_action(Gc, act, inc)
        Rsys['Sc|F0'] = R245.qblock(rep, tot, np.where(act, inc, 0.0), act, prd, rep.delta, n)
        TOT['Sc|F0'] = tot
        per_fold['coupled|tau|S|F0'] = sels
        for fs in FSETS:
            pc = np.stack([Clam[fs][int(fold[k])] * BASE[fs][int(fold[k])][k] for k in range(n)])
            tot = Gc + Cinc[fs]
            Rsys['C|' + fs] = R245.qblock(rep, tot, Cinc[fs], repl.copy(), W.gate_score(pc), rep.delta, n)
            TOT['C|' + fs] = tot
            tot = Gc + CGinc[fs]
            Rsys['CG|' + fs] = R245.qblock(rep, tot, CGinc[fs], CGact[fs], CGscore[fs], rep.delta, n)
            TOT['CG|' + fs] = tot
        pc = np.stack([PRc[int(fold[k])][k] for k in range(n)])
        Rsys['Cc|F0'] = R245.qblock(rep, Gc + Cinc_c, Cinc_c, repl.copy(), W.gate_score(pc), rep.delta, n)
        TOT['Cc|F0'] = Gc + Cinc_c
        Rsys['CGc|F0'] = R245.qblock(rep, Gc + cg_c_inc, cg_c_inc, cg_c_act, cg_c_sc, rep.delta, n)
        TOT['CGc|F0'] = Gc + cg_c_inc
        fw = {'F0': np.ones(n), 'F1': np.ones(n), 'F2': np.where(repl, 28 + Lw, 1.0), 'F3': np.where(repl, 1 + C.K * Lw, 1.0)}
        full = np.where(repl, 1 + C.K * Lw, 1.0)
        Rsys['forwards'] = {}

        def fwd(v_):
            return {'median_all': float(np.median(v_)), 'mean_all': float(v_.mean()),
                    'median_replaceable': float(np.median(v_[repl])), 'mean_replaceable': float(v_[repl].mean())}
        for fs in FSETS:
            for arm, v_ in (('C', fw[fs]), ('CG', fw[fs]), ('S', np.maximum(fw[fs], full))):
                Rsys['forwards']['%s|%s' % (arm, fs)] = fwd(v_)
        for arm, v_ in (('Cc', fw['F0']), ('CGc', fw['F0']), ('Sc', full)):
            Rsys['forwards']['%s|F0' % arm] = fwd(v_)
        pairs = {}
        for j in ('F1', 'F2', 'F3'):
            for u in ('C', 'CG', 'S'):
                pairs['1: %s(%s) - %s(F0)' % (u, j, u)] = R244.paired(rep, TOT['%s|%s' % (u, j)], TOT['%s|F0' % u])
        for j in FSETS:
            pairs['2: CG(%s) - C(%s)' % (j, j)] = R244.paired(rep, TOT['CG|' + j], TOT['C|' + j])
            pairs['2: S(%s) - CG(%s)' % (j, j)] = R244.paired(rep, TOT['S|' + j], TOT['CG|' + j])
        for j in FSETS:
            for u in ('C', 'CG', 'S'):
                pairs['3: %s(%s) - C-med(P10)' % (u, j)] = R244.paired(rep, TOT['%s|%s' % (u, j)], Gc)
        for u in ('C', 'CG', 'S'):
            pairs['coupled: %sc(F0) - C-med(P10)' % u] = R244.paired(rep, TOT['%sc|F0' % u], Gc)
            pairs['coupling: %s(F0) - %sc(F0)' % (u, u)] = R244.paired(rep, TOT['%s|F0' % u], TOT['%sc|F0' % u])
        Rsys['_pairs'] = pairs
        # CL244 baseline reproduction
        with open(cfg['cl244_per_window'][str(sysv)], newline='', encoding='utf-8') as f:
            g244 = np.array([float(r['gain|C-med|P10']) for r in csv.DictReader(f)])
        chk['Cmed_P10_vs_CL244_bitwise'] = bool(np.array_equal(Gc, g244))
        if not dry and not chk['Cmed_P10_vs_CL244_bitwise']:
            raise RuntimeError('baseline differs from CL244')
        out['systems'][str(sysv)] = Rsys
        out['per_fold'][str(sysv)] = per_fold
        checks['systems'][str(sysv)] = chk
        totals[sysv] = TOT
        del E, Ytruth, R_of, Rout
    # ---------------- averages
    names = [k for k, v in out['systems'][str(PC.SYSTEMS[0])].items() if isinstance(v, dict) and '1_U_total' in v]
    for nm in names:
        per = [out['systems'][str(s)][nm] for s in PC.SYSTEMS]
        out['average'][nm] = rep.average([{k: v for k, v in p_.items() if isinstance(v, dict) and 'value' in v} for p_ in per])
    out['pairs'] = {'systems': {str(s): out['systems'][str(s)].pop('_pairs') for s in PC.SYSTEMS}}
    out['pairs']['average'] = {k: rep.average([out['pairs']['systems'][str(s)][k] for s in PC.SYSTEMS])
                               for k in out['pairs']['systems'][str(PC.SYSTEMS[0])]}
    # ---------------- check arms vs CL245 (same alpha grid, same code path)
    ref = json.load(open(cfg['cl245_summary_dry' if dry else 'cl245_summary'], encoding='utf-8'))['results']
    cmp = {}
    for mine, theirs in (('Cc|F0', 'C-c|Rrep'), ('Sc|F0', 'S-PI-c|full|Rrep')):
        for key in ('1_U_total', '1_U_increment_over_Cmed', '2_action_rate_count'):
            for s in PC.SYSTEMS:
                a_ = R244.strip(out['systems'][str(s)][mine][key])
                b_ = ref['systems'][str(s)][theirs][key]
                if key == '2_action_rate_count' and mine.startswith('Cc|'):
                    continue                                          # CL245 C-c reports rate 1 (all windows); here repl share
                cmp['%s|%s|%s' % (mine, key, s)] = a_ == b_
            if key != '2_action_rate_count':
                cmp['%s|%s|average' % (mine, key)] = R244.strip(out['average'][mine][key]) == ref['average'][theirs][key]
    for s in PC.SYSTEMS:
        la = [(x['lam'], x['alpha']) for x in out['per_fold'][str(s)]['coupled|lam_alpha|F0']]
        lb = [(x['lam'], x['alpha']) for x in ref['per_fold'][str(s)]['C-c|Rrep']]
        cmp['lam_alpha|%s' % s] = la == lb
    n_bad = sum(1 for v in cmp.values() if not v)
    checks['F0_cl245_grid_vs_CL245'] = {'compared': len(cmp), 'not_identical': n_bad, 'detail': cmp,
                                        'reference': 'CL245 dry_out SUMMARY.json' if dry else 'CL245 real SUMMARY.json'}
    # ---------------- outputs
    os.makedirs(out_dir)
    m_ = {'started': started, 'finished': time.strftime('%Y-%m-%d %H:%M:%S %z'), 'numpy': np.__version__,
          'script_sha256': {f: R244.sha256_file(os.path.join(HERE, f)) for f in
                            ('cl248_run.py', 'cl248_core.py', 'cl245_run.py', 'cl245_core.py', 'cl244_run.py', 'cl244_core.py',
                             'cl243_core.py', 'cl240_run.py', 'cl240_core.py')},
          'spec_sha256': cfg['spec_sha256'], 'delta_mm': rep.delta}
    with open(os.path.join(out_dir, 'SUMMARY.json'), 'w', encoding='utf-8') as f:
        json.dump(R244.strip({'meta': m_, 'results': out}), f, indent=1, sort_keys=True)
    with open(os.path.join(out_dir, 'RUN_CHECKS.json'), 'w', encoding='utf-8') as f:
        json.dump(R244.strip(checks), f, indent=1, sort_keys=True)
    for s in PC.SYSTEMS:
        cols = sorted(totals[s])
        with open(os.path.join(out_dir, 'PER_WINDOW_TOTALS_s%d.csv' % s), 'w', newline='', encoding='utf-8') as f:
            w = csv.writer(f, lineterminator='\n')
            w.writerow(['window_id'] + cols)
            for k, wid in enumerate(wids):
                w.writerow([wid] + [repr(float(totals[s][c][k])) for c in cols])
    if not dry and n_bad:
        return 3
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
    return run(cfg, a.out, lambda s: print(s, file=sys.stderr, flush=True))


if __name__ == '__main__':
    sys.exit(main())
