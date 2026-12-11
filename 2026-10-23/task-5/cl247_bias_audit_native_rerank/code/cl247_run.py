"""CL247 driver (241): SPEC_CL247_v1_0.md (310613e7...) sections 1-4.

Subcommands
  replay  - no truth: CL244's stored S-PI P10 actions and C-med (P10) gains (PER_WINDOW csv) go through this script's
            aggregation / paired-difference code and every CL244 quantity used here is compared bit for bit.
  run     - one process, three systems.  Per system pass 1 reads the truth once (H5Truth, check_split first) plus the S0
            row (all 6 modes + probabilities) of every ledger shard; priors, corrections, R-native, the mixture and the
            CV profiles are computed from memory; pass 2 reads the ledger only and scores every swap (S-PI versions) and
            decomposes the outer-fold argmax swap.  e, truth and CV predictions are never written.

Nesting, thresholds and aggregation are CL243 / CL244's (cl244_run.py 6a0f... code path): outer fold a, inner held-out
windows of fold b != a scored with priors built without days of folds {a, b}; outer windows with priors built without
{a}; S-PI thresholds via v1.2 candidate_table / select_candidate / apply_threshold; R-native thresholds via the same
12-point grid and selection rule on its own realized gains (cl247_core.grid_candidates, checked against the v1.2 path).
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
import cl247_core as Z  # noqa: E402

N_FOLDS = 5
SPI_SRC = ('mean', 'med', 'gmed', 'nc1', 'nc2')
SPI_NAME = {'mean': 'S-PI-mean', 'med': 'S-PI-med', 'gmed': 'S-PI(G-med)', 'nc1': 'S-PI(NC-1)', 'nc2': 'S-PI(NC-2)'}
COR_NAME = {'med': 'C-med(P10)', 'gmed': 'C-G-med', 'nc1': 'C-NC-1', 'nc2': 'C-NC-2'}
NAT_SRC = ('med', 'mean')
NAT_DOM = ('repl', 'all')
TOL_LABEL_MM = 1e-6
TOL_ID_MM = 1e-9
CL244_SPI, CL244_CMED, CL244_PAIR = 'S-PI-full|P10', 'C-med|P10', '1: S-PI(P10) - C-best'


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
        return strip(o.tolist())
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
    return {'1_U': rep.mean_q(np.asarray(ua, dtype=np.float64) - np.asarray(ub, dtype=np.float64))}


def read_cl244(cfg, sysv):
    with open(cfg['cl244_per_window'][str(sysv)], newline='', encoding='utf-8') as f:
        return list(csv.DictReader(f))


def acts_cl244(PC, dev, rows):
    a = PC.Actions(dev, 'swap')
    for k, r in enumerate(rows):
        if r['window_id'] != dev.window_id[k]:
            raise RuntimeError('CL244 per-window order')
        if int(r[CL244_SPI + '|act']):
            a.g[k] = True
            a.row[k] = int(r[CL244_SPI + '|best'])
            a.o[k] = int(dev.row_o[a.row[k]])
    return a


def qb(rep, U, act, pred, n):
    """Quantities of one non-ledger version (R-native, corrections, mixture): U (band), action rate, shares among acted,
    predicted vs realized on acted windows."""
    U = np.asarray(U, dtype=np.float64)
    out = {'1_U': rep.mean_q(U),
           '2_action_rate_count': {'value': float(act.sum()) / n, 'acted': int(act.sum()), 'windows': n},
           '2_action_rate_day_mean': rep.mean_q(act.astype(float), band=False)}
    for key_, ind in (('D<0', act & (U < 0)), ('D<-Delta', act & (U < -rep.delta)), ('D>Delta', act & (U > rep.delta))):
        out['5_share_of_acted_' + key_] = {'value': float(ind.sum()) / float(act.sum()) if act.any() else math.nan}
    if act.any() and pred is not None:
        out['9_pred_mean_acted'] = rep.mean_q(np.where(act, pred, 0.0), act)
        out['9_real_mean_acted'] = rep.mean_q(U, act)
        out['9_pred_minus_real_acted'] = rep.mean_q(np.where(act, pred - U, 0.0), act)
    return out


# ================================================================================================ replay (no truth)
def replay(cfg, out_dir, log):
    PC, RP, dev, lab, rep, checks = load_env(cfg)
    S244 = json.load(open(cfg['cl244_summary'], encoding='utf-8'))['results']
    res, worst, coll = {}, 0, {}
    for si, sysv in enumerate(PC.SYSTEMS):
        rows = read_cl244(cfg, sysv)
        a = acts_cl244(PC, dev, rows)
        uw = PC.window_values(dev, lab, si, a)
        g = np.array([float(r['gain|' + CL244_CMED]) for r in rows])
        pol, _ = rep.policy(si, a, 'S-PI-mean', 'swap')
        q = {'S-PI': pol['1_U'], 'C-med': rep.mean_q(g), 'pair': paired(rep, uw, g)['1_U'],
             'U_w_csv_vs_label': float(np.max(np.abs(uw - np.array([float(r[CL244_SPI + '|U_w']) for r in rows]))))}
        coll[sysv] = q
        for k_, ref in (('S-PI', S244['systems'][str(sysv)][CL244_SPI]['1_U']),
                        ('C-med', S244['systems'][str(sysv)][CL244_CMED]['1_U']),
                        ('pair', S244['paired']['systems'][str(sysv)][CL244_PAIR]['1_U'])):
            same = strip(q[k_]) == ref
            res['%s|%s' % (sysv, k_)] = same
            worst += (not same)
        same = q['U_w_csv_vs_label'] == 0.0
        res['%s|U_w' % sysv] = same
        worst += (not same)
    for k_, ref in (('S-PI', S244['average'][CL244_SPI]['1_U']), ('C-med', S244['average'][CL244_CMED]['1_U']),
                    ('pair', S244['paired']['average'][CL244_PAIR]['1_U'])):
        got = strip(rep.average([{'x': coll[s][k_]} for s in PC.SYSTEMS])['x'])
        same = got == ref
        res['average|%s' % k_] = same
        worst += (not same)
    os.makedirs(out_dir)
    with open(os.path.join(out_dir, 'REPLAY.json'), 'w', encoding='utf-8') as f:
        json.dump({'quantities_compared': len(res), 'not_identical': worst, 'detail': res, 'inputs': checks}, f,
                  indent=1, sort_keys=True)
    log('[cl247 replay] compared %d, not identical %d' % (len(res), worst))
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
    if tools_sha256() != cfg['tools_sha256']:
        raise RuntimeError('tools_sha256')
    checks = {'inputs': fchecks, 'systems': {}}
    dry = cfg.get('dryrun')
    n = dev.n
    wids = list(dev.window_id)
    fold, day, rec, v0, repl = dev.fold, dev.day, dev.rec, dev.v0, dev.repl
    # ---------------- ego history (label-free): CV extrapolation, a0
    _, crows = CB.cache_index(cfg['cache'])
    CV = np.empty((n, 30, 2)); a0 = np.full(n, np.nan); dtdev = 0.0; cv_none = 0
    for k, w in enumerate(wids):
        meta, z = CB.load_window(cfg['cache'], crows[w])
        t = np.asarray(z['s0_obj_trajs'][0], dtype=np.float64)
        m = np.asarray(z['s0_obj_trajs_mask'][0]).astype(bool)
        V = np.flatnonzero(m)
        if len(V) >= 2:
            dtdev = max(dtdev, float(np.max(np.abs(np.diff(t[V, 32]) / np.diff(V) - Z.DT_HIST))))
        cv = Z.cv_pred(t[:, 0:2], m)
        if cv is None:
            cv_none += 1
            cv = np.zeros((30, 2)) + t[V[-1], 0:2]
        CV[k] = cv
        x = Z.a0_est(t[:, 0], m)
        a0[k] = np.nan if x is None else x
    if dtdev > 1e-5:
        raise RuntimeError('history step differs from 0.1 s: %r' % dtdev)
    tier = np.array([Z.a0_tier(None if not np.isfinite(x) else x) for x in a0], dtype=np.int64)
    checks['history'] = {'max_abs_dt_minus_0.1': dtdev, 'cv_fewer_than_two_valid': cv_none,
                         'a0_not_estimable': int(np.sum(tier < 0)), 'a0_tier_counts': np.bincount(tier[tier >= 0], minlength=3).tolist()}
    # strata for section 3 (all dev windows)
    cuts_all = P.decile_cuts(v0)
    st10_all = P.stratum_p10(v0, cuts_all)
    st3_all = P.stratum_p3(v0)
    # ---------------- nesting keys
    folds_k = [np.flatnonzero(fold == a) for a in range(N_FOLDS)]
    keys = [frozenset({a}) for a in range(N_FOLDS)] + [frozenset({a, b}) for a in range(N_FOLDS) for b in range(a + 1, N_FOLDS)]
    allowed = {K: ~np.isin(fold, sorted(K)) for K in keys}
    elig = {K: repl & allowed[K] for K in keys}

    def key_of(a, g):
        return frozenset({a, g})

    out = {'systems': {}, 'average': {}, 'per_fold': {}, 'paired': {'systems': {}, 'average': {}},
           'section2': {}, 'section3': {}}
    store, prof_all, ydig = {}, {}, None
    for si, sysv in enumerate(PC.SYSTEMS):
        sd = [x for x in cfg['seeds'] if int(x['system']) == sysv][0]
        lrows = L._ledger_rows(sd['ledger'])
        if sorted(lrows) != sorted(wids):
            raise RuntimeError('ledger windows')
        log('[cl247] %d pass 1' % sysv)
        truth = None
        if not dry:
            with open(sd['unlock'], encoding='utf-8') as f:
                truth = SC.H5Truth('dev', cfg['h5'], cfg['cache'], 'scoring', json.load(f))
        M6 = np.empty((n, 6, 30, 2)); K0 = np.empty(n, dtype=np.int64); PR6 = np.empty((n, 6))
        E = np.empty((n, 30, 2)); J0 = np.empty(n); Ymix = np.empty((n, 30, 2)); Dn = np.empty((n, 6))
        Ytruth = np.empty((n, 30, 2))
        hy = hashlib.sha256(); t0 = time.time(); top1_chk = 0
        for k, w in enumerate(wids):
            arrays, side = L.load_shard(sd['ledger'], lrows[w])
            kind = np.asarray(arrays['a_type']).astype(np.int64)
            s0 = int(np.flatnonzero(kind == C.A_S0)[0])
            Mk = np.asarray(arrays['traj'][s0])[:, :30, :2].astype(np.float64)
            pk = np.asarray(arrays['probs'][s0], dtype=np.float64)
            yy, kk = C.top1_xy(arrays['traj'][s0:s0 + 1], arrays['probs'][s0:s0 + 1])
            k0 = int(kk[0])
            if not np.array_equal(yy[0], Mk[k0]) or k0 != int(arrays['top1'][s0]):
                top1_chk += 1
            if dry:
                tt = np.arange(1, 31)[:, None] / 30.0
                y = np.round(Mk[k0], 0) + tt * np.array([0.4 + 0.01 * (k % 7), -0.3])
            else:
                gt, mask = truth.get(w)
                if not np.asarray(mask)[:30].astype(bool).all():
                    raise RuntimeError('scoring frames')
                y = np.asarray(gt, dtype=np.float64)[:30, :2]
            hy.update(np.ascontiguousarray(y).tobytes())
            M6[k], K0[k], PR6[k], Ytruth[k] = Mk, k0, pk, y
            E[k] = Mk[k0] - y
            J0[k] = float(C.ade_mm(Mk[k0], y))
            Dn[k] = Z.native_gains(Mk, k0, y)
            Ymix[k] = Z.y_mix(Mk, pk)
        gate = {'dryrun': True} if dry else truth.gate
        del truth
        if ydig is None:
            ydig = hy.hexdigest()
        elif hy.hexdigest() != ydig and not dry:
            raise RuntimeError('truth differs across systems')
        if top1_chk:
            raise RuntimeError('Top-1 mode / stored top1 mismatch in %d windows' % top1_chk)
        chk = {'truth_gate': gate, 'pass1_seconds': round(time.time() - t0, 1), 'truth_identical_to_first': hy.hexdigest() == ydig,
               'probs_sum_range': [float(PR6.sum(axis=1).min()), float(PR6.sum(axis=1).max())],
               'native_D_k0_max_abs': float(np.max(np.abs(Dn[np.arange(n), K0])))}
        # ---------------- priors (P10, CL244 C-med window set: replaceable windows of the allowed days)
        PR = {s: {} for s in SPI_SRC}
        fb = {'mean_med': 0, 'nc1': 0}
        for K in keys:
            p10 = P.build_prior(E, v0, day, rec, elig[K], 'P10')
            p3 = P.build_prior(E, v0, day, rec, elig[K], 'P3')
            meds = {s: Q.stratum_median(E, np.flatnonzero(elig[K] & (p10['strata'] == s))) for s in p10['prior']}
            med3 = {s: Q.stratum_median(E, np.flatnonzero(elig[K] & (p3['strata'] == s))) for s in p3['prior']}
            gm = np.median(E[np.flatnonzero(elig[K])], axis=0)
            A_mean = np.empty((n, 30, 2)); A_med = np.empty((n, 30, 2)); A_nc1 = np.empty((n, 30, 2))
            for k in range(n):
                s = int(p10['strata'][k]); s3 = int(p3['strata'][k])
                if s in p10['prior']:
                    A_mean[k], A_med[k] = p10['prior'][s], meds[s]
                else:
                    fb['mean_med'] += 1
                    A_mean[k], A_med[k] = p3['prior'][s3], med3[s3]
                sw_ = Z.wrong_layer(s)
                if sw_ in meds:
                    A_nc1[k] = meds[sw_]
                else:
                    fb['nc1'] += 1
                    A_nc1[k] = med3[s3]
            PR['mean'][K], PR['med'][K], PR['nc1'][K] = A_mean, A_med, A_nc1
            PR['gmed'][K] = np.broadcast_to(gm, (n, 30, 2))
            PR['nc2'][K] = -A_med
        chk['empty_layer_fallbacks'] = fb

        def outer(src):
            return np.stack([PR[src][frozenset({int(fold[k])})][k] for k in range(n)])
        # ---------------- direct corrections (every window)
        G, GP = {}, {}
        for src, nm in COR_NAME.items():
            c = outer(src)
            G[nm] = Q.corr_gain(E, c)
            GP[nm] = 1000.0 * np.linalg.norm(c, axis=-1).mean(axis=-1)       # prior-predicted gain of y0 - c
        # ---------------- mixture, native hindsight
        G['mix'] = J0 - C.ade_mm(Ymix, Ytruth)
        Hnat = np.maximum(0.0, Dn.max(axis=1))
        R = {}
        for nm in COR_NAME.values():
            R[nm] = qb(rep, G[nm], np.ones(n, dtype=bool), GP[nm], n)
            R[nm]['1_U_replaceable_only_zero_extended'] = rep.mean_q(np.where(repl, G[nm], 0.0))
            R[nm]['forwards_per_window'] = {'mean': 1.0, 'median': 1.0}
        s2 = {'U_mix': rep.mean_q(G['mix']), 'U_mix_replaceable_only_zero_extended': rep.mean_q(np.where(repl, G['mix'], 0.0)),
              'U_mix_share_of_windows_D<0': {'value': float(np.mean(G['mix'] < 0))},
              'H_nat': rep.mean_q(Hnat), 'H_nat_replaceable_only_zero_extended': rep.mean_q(np.where(repl, Hnat, 0.0)),
              'H_swap': rep.mean_q(rep.H[si, 0]),
              'H_nat_on_replaceable_windows': rep.mean_q(Hnat, repl), 'H_swap_on_replaceable_windows': rep.mean_q(rep.H[si, 0], repl),
              'k0_not_best_native_share': {'value': float(np.mean(Dn.max(axis=1) > 0))}}
        # ---------------- R-native (only S0)
        per_fold = {}
        NS = {}
        for src in NAT_SRC:
            for a in range(N_FOLDS):
                sc = np.empty(n); ch = np.empty(n, dtype=np.int64)
                for k in range(n):
                    pr = PR[src][key_of(a, int(fold[k]))][k]
                    ch[k], sc[k] = Z.native_best(Z.native_dhat(M6[k], K0[k], pr), K0[k])
                NS[(src, a)] = (sc, ch)
        UW, ACT, NAT = {}, {}, {}
        for src in NAT_SRC:
            for dom in NAT_DOM:
                dmask = repl if dom == 'repl' else np.ones(n, dtype=bool)
                nm = 'R-native(%s)' % src + ('' if dom == 'repl' else '-all')
                act = np.zeros(n, dtype=bool); choice = np.full(n, -1, dtype=np.int64)
                score = np.full(n, np.nan); tau_w = np.full(n, np.nan); pred = np.zeros(n); sels = []
                for a in range(N_FOLDS):
                    train_days = set(range(len(dev.day_names))) - dev.fold_days(a)
                    keep = dev.days_mask(train_days)
                    tr = np.flatnonzero((fold != a) & dmask); te = np.flatnonzero((fold == a) & dmask)
                    sc, chs = NS[(src, a)]
                    u = Dn[tr, chs[tr]]
                    cands = Z.grid_candidates(PC, dev, sc[tr], u, tr, keep)
                    c_ = PC.select_candidate(cands)
                    on = te[np.isfinite(sc[te]) & (sc[te] > c_['tau'])]
                    act[on] = True; choice[on] = chs[on]; pred[on] = sc[on]
                    score[te], tau_w[te] = sc[te], c_['tau']
                    sels.append({'outer_fold': a, 'chosen': c_})
                U = np.where(act, Dn[np.arange(n), np.where(choice >= 0, choice, 0)], 0.0)
                R[nm] = qb(rep, U, act, pred, n)
                R[nm]['3_oracle_H_nat'] = s2['H_nat'] if dom == 'all' else s2['H_nat_replaceable_only_zero_extended']
                R[nm]['forwards_per_window'] = {'mean': 1.0, 'median': 1.0}
                per_fold[nm] = sels
                UW[nm], ACT[nm] = U, act
                NAT[nm] = {'choice': choice, 'score': score, 'tau': tau_w}
        # ---------------- pass 2: S-PI versions over the ledger
        log('[cl247] %d pass 2' % sysv)
        SC_ = {(src, a): (np.full(n, np.nan), np.full(n, -1, dtype=np.int64)) for src in SPI_SRC for a in range(N_FOLDS)}
        DEC = {src: {'m': np.full(n, -1, dtype=np.int64), 'dsw': np.zeros(n), 'din': np.zeros(n), 'dist': np.full(n, np.nan),
                     'row': np.full(n, -1, dtype=np.int64), 'D': np.zeros(n)} for src in ('mean', 'med')}
        mx = {'label_D': 0.0, 'decomp_identity_vs_label': 0.0, 'y0_vs_native_k0': 0.0}
        t0 = time.time()
        for k, w in enumerate(wids):
            if not repl[k]:
                continue
            arrays, side = L.load_shard(sd['ledger'], lrows[w])
            kind = np.asarray(arrays['a_type']).astype(np.int64)
            s0 = int(np.flatnonzero(kind == C.A_S0)[0])
            Y, _ = C.top1_xy(arrays['traj'], arrays['probs'])
            sw = kind == C.A_REP
            wi = int(dev.widx[k]); a0r, Mr = int(dev.row_off[wi]), int(dev.n_rows[wi])
            o_l = np.asarray(arrays['o_slot'])[sw].astype(np.int64); i_l = np.asarray(arrays['i_index'])[sw].astype(np.int64)
            if int(sw.sum()) != Mr or not (np.array_equal(o_l, dev.row_o[a0r:a0r + Mr]) and np.array_equal(i_l, dev.row_i[a0r:a0r + Mr])):
                raise RuntimeError('%s: swaps vs x_oi rows' % w)
            mx['y0_vs_native_k0'] = max(mx['y0_vs_native_k0'], float(np.max(np.abs(Y[s0] - M6[k, K0[k]]))))
            D = C.gains(Y, s0, Y[s0] - E[k])
            mx['label_D'] = max(mx['label_D'], float(np.max(np.abs(D[sw] - lab['D'][si, 0, a0r:a0r + Mr]))))
            g = int(fold[k])
            idx = [(src, a) for src in SPI_SRC for a in range(N_FOLDS)]
            dh = P.dhat(Y, s0, np.stack([PR[src][key_of(a, g)][k] for src, a in idx]))
            Ysw = Y[sw]
            for p_, (src, a) in enumerate(idx):
                j, val = P.best_first(dh[p_][sw])
                SC_[(src, a)][0][k], SC_[(src, a)][1][k] = val, a0r + j
                if a == g and src in DEC:
                    m_, dsw, din, dist = Z.decompose(Ysw[j], M6[k], Ytruth[k], J0[k])
                    d_ = DEC[src]
                    d_['m'][k], d_['dsw'][k], d_['din'][k], d_['dist'][k], d_['row'][k] = m_, dsw, din, dist, a0r + j
                    d_['D'][k] = float(D[sw][j])
                    mx['decomp_identity_vs_label'] = max(mx['decomp_identity_vs_label'],
                                                         abs(dsw + din - float(lab['D'][si, 0, a0r + j])))
            if (k + 1) % 500 == 0:
                log('[cl247]   pass 2 %d windows %.0f s' % (k + 1, time.time() - t0))
        chk.update(pass2_seconds=round(time.time() - t0, 1), max_abs_diff=mx)
        if not dry and mx['label_D'] > TOL_LABEL_MM:
            raise RuntimeError('label reconciliation %r' % mx)
        # ---------------- nested S-PI (v1.2 path, as CL243 / CL244) + generic-grid equivalence check
        r_idx = np.flatnonzero(repl)
        acts_all = {}
        gen_diff = 0.0
        for src in SPI_SRC:
            nm = SPI_NAME[src]
            parts, sels = [], []
            for a in range(N_FOLDS):
                train_days = set(range(len(dev.day_names))) - dev.fold_days(a)
                tr = r_idx[fold[r_idx] != a]; te = r_idx[fold[r_idx] == a]
                sc, bst = SC_[(src, a)]
                cands = PC.candidate_table(dev, lab, si, 'swap', train_days, {None: (tr, sc[tr], bst[tr], sc[tr])})
                ch = PC.select_candidate(cands)
                if src == 'mean':
                    gc = Z.grid_candidates(PC, dev, sc[tr], lab['D'][si, 0, bst[tr]], tr, dev.days_mask(train_days))
                    for c1, c2 in zip(cands, gc):
                        if c1['tau'] != c2['tau'] or c1['grid'] != c2['grid']:
                            raise RuntimeError('generic grid tau')
                        gen_diff = max(gen_diff, abs(c1['U'] - c2['U']), abs(c1['rate'] - c2['rate']))
                    if PC.select_candidate(gc)['grid'] != ch['grid']:
                        raise RuntimeError('generic grid selection differs from v1.2 path')
                parts.append(PC.apply_threshold(dev, 'swap', sc[te], bst[te], ch['tau'], te, pred=sc[te]))
                sels.append({'outer_fold': a, 'chosen': ch})
            acts = PC.merge(parts, dev)
            res, _ = rep.policy(si, acts, nm, 'swap')
            res.update(rep.item9(si, acts))
            res['forwards_per_window'] = {'mean': float(np.where(repl, 1 + C.K * dev.L, 1).mean()),
                                          'median': float(np.median(np.where(repl, 1 + C.K * dev.L, 1)))}
            R[nm] = res
            per_fold[nm] = sels
            acts_all[nm] = acts
            UW[nm] = PC.window_values(dev, lab, si, acts)
            ACT[nm] = acts.g.copy()
        chk['generic_grid_vs_v12_max_abs_diff'] = gen_diff
        # ---------------- decomposition (spec 2.1)
        for src in ('med', 'mean'):
            nm = SPI_NAME[src]; a_ = acts_all[nm]; d_ = DEC[src]; on = a_.g
            if not np.array_equal(a_.row[on], d_['row'][on]):
                raise RuntimeError('decomposition row differs from the acted swap')
            dsw = np.where(on, d_['dsw'], 0.0); din = np.where(on, d_['din'], 0.0)
            ident = float(np.max(np.abs(dsw + din - np.where(on, d_['D'], 0.0)))) if on.any() else 0.0
            ident_label = float(np.max(np.abs(dsw + din - UW[nm]))) if on.any() else 0.0
            sw_on = on & (d_['m'] != K0)
            Usw, Uin = rep.mean_q(dsw), rep.mean_q(din)
            out_d = {'acted': int(on.sum()), 'switch_share_of_acted': {'value': float(sw_on.sum()) / max(1, int(on.sum())), 'count': int(sw_on.sum())},
                     'U': R[nm]['1_U'], 'U_switch': Usw, 'U_within': Uin,
                     'switch_contribution_share_of_U': {'value': Usw['value'] / R[nm]['1_U']['value'] if R[nm]['1_U']['value'] else math.nan},
                     'within_contribution_share_of_U': {'value': Uin['value'] / R[nm]['1_U']['value'] if R[nm]['1_U']['value'] else math.nan},
                     'ADE_action_to_mode_m_mm': C.quantiles(d_['dist'][on]),
                     'identity_Dsw_plus_Din_minus_D_recomputed_max_abs': ident,
                     'identity_Dsw_plus_Din_minus_label_U_w_max_abs': ident_label,
                     'U_switch_on_switch_windows_only': rep.mean_q(np.where(sw_on, dsw, 0.0))}
            out_d['identity_ok'] = bool(ident <= TOL_ID_MM and (dry or ident_label <= TOL_LABEL_MM))   # recorded, not fatal
            s2['decomposition|' + nm] = out_d
        # ---------------- section 3 profiles (all dev windows, three-level weights)
        prof = {}
        for pname, EE in (('top1', E), ('mix', Ymix - Ytruth), ('cv', CV - Ytruth)):
            for sname, st, nl in (('P10', st10_all, 10), ('P3', st3_all, 3)):
                for l in range(nl):
                    msk = st == l
                    w = Z.weights3(day, rec, msk)
                    pf = Z.profile(EE, w)
                    prof[(pname, sname, l)] = {'mean': pf['mean'], 'median': pf['median'], 'windows': int(msk.sum()),
                                               'days': int(len(set(day[msk].tolist()))), 'v0_bar': float(np.dot(w, v0))}
        for pname, EE in (('top1', E), ('cv', CV - Ytruth)):
            for l in range(3):
                for tr_ in (-1, 0, 1, 2):
                    msk = (st3_all == l) & (tier == tr_)
                    if not msk.any():
                        prof[(pname, 'P3xA0', l, tr_)] = {'windows': 0, 'days': 0}
                        continue
                    w = Z.weights3(day, rec, msk)
                    pf = Z.profile(EE[:, :, :1], w)
                    prof[(pname, 'P3xA0', l, tr_)] = {'mean': pf['mean'][:, 0], 'median': pf['median'][:, 0],
                                                      'windows': int(msk.sum()), 'days': int(len(set(day[msk].tolist())))}
        # heterogeneity: Top-1 x at t = 30 (frame index 29), P3 layers 0 and 2
        het = {}
        ex30 = E[:, 29, 0]
        for l in (0, 2):
            msk = st3_all == l
            dv = {}
            for d in sorted(set(day[msk].tolist())):
                mm = msk & (day == d)
                dv[d] = float(np.dot(Z.weights3(day, rec, mm), ex30))
            cities = {}
            for d, cty in dev.day_city.items():
                cities.setdefault(cty, set()).add(d)
            cm = {}
            for cty in sorted(cities):
                mm = msk & np.isin(day, sorted(cities[cty]))
                cm[cty] = {'mean': float(np.dot(Z.weights3(day, rec, mm), ex30)) if mm.any() else math.nan,
                           'windows': int(mm.sum()), 'days': int(len(set(day[mm].tolist())))}
            het[l] = {'overall_mean': float(np.dot(Z.weights3(day, rec, msk), ex30)), 'day_values': dv, 'city': cm}
        prof_all[sysv] = {'prof': prof, 'het': het}
        out['section2'][str(sysv)] = s2
        out['systems'][str(sysv)] = R
        out['per_fold'][str(sysv)] = per_fold
        checks['systems'][str(sysv)] = chk
        store[sysv] = {'G': G, 'UW': UW, 'ACT': ACT, 'acts': acts_all, 'NAT': NAT, 'DEC': DEC, 'Dn': Dn, 'K0': K0,
                       'Hnat': Hnat, 'a0': a0, 'tier': tier}
        del E, Ytruth, Ymix, M6
    # ================================================================ averages, paired differences
    S = list(PC.SYSTEMS)
    names = list(out['systems'][str(S[0])])
    for nm in names:
        out['average'][nm] = rep.average([out['systems'][str(s)][nm] for s in S])
    s2keys = [k for k in out['section2'][str(S[0])] if not k.startswith('decomposition|')]
    out['section2']['average'] = rep.average([{k: out['section2'][str(s)][k] for k in s2keys} for s in S])
    for nm in ('S-PI-med', 'S-PI-mean'):
        out['section2']['average']['decomposition|' + nm] = rep.average([out['section2'][str(s)]['decomposition|' + nm] for s in S])

    def arr(s, nm):
        st_ = store[s]
        return st_['UW'][nm] if nm in st_['UW'] else st_['G'][nm]
    pairs = [('1: S-PI-med - C-med(P10)', 'S-PI-med', 'C-med(P10)'),
             ('2: S-PI-med - S-PI-mean', 'S-PI-med', 'S-PI-mean'),
             ('3a: R-native(med) - S-PI-med', 'R-native(med)', 'S-PI-med'),
             ('3b: R-native(mean) - S-PI-mean', 'R-native(mean)', 'S-PI-mean'),
             ('3a-all: R-native(med)-all - S-PI-med', 'R-native(med)-all', 'S-PI-med'),
             ('3b-all: R-native(mean)-all - S-PI-mean', 'R-native(mean)-all', 'S-PI-mean'),
             ('4: R-native(med) - C-med(P10)', 'R-native(med)', 'C-med(P10)'),
             ('4-all: R-native(med)-all - C-med(P10)', 'R-native(med)-all', 'C-med(P10)'),
             ('6a: S-PI-med - S-PI(G-med)', 'S-PI-med', 'S-PI(G-med)'),
             ('6b: C-med(P10) - C-G-med', 'C-med(P10)', 'C-G-med'),
             ('x: S-PI-mean - C-med(P10) (CL244 pair 1 reproduction)', 'S-PI-mean', 'C-med(P10)')]
    for lab_, an, bn in pairs:
        per = []
        for s in S:
            q = paired(rep, arr(s, an), arr(s, bn))
            out['paired']['systems'].setdefault(str(s), {})[lab_] = q
            per.append(q)
        out['paired']['average'][lab_] = rep.average(per)
    # ---------------- CL244 reproduction (S-PI-mean actions, C-med gains, pair 1)
    S244 = json.load(open(cfg['cl244_summary'], encoding='utf-8'))['results']
    rp = {}
    for s in S:
        rows = read_cl244(cfg, s)
        a = store[s]['acts']['S-PI-mean']
        g_ok = all(int(rows[k][CL244_SPI + '|act']) == int(a.g[k]) for k in range(n))
        r_ok = all((not a.g[k]) or (rows[k][CL244_SPI + '|best'] != '' and int(rows[k][CL244_SPI + '|best']) == int(a.row[k]))
                   for k in range(n))
        cm = np.array([float(r['gain|' + CL244_CMED]) for r in rows])
        gd = float(np.max(np.abs(cm - store[s]['G']['C-med(P10)'])))
        p_ok = strip(out['paired']['systems'][str(s)][pairs[-1][0]]['1_U']) == S244['paired']['systems'][str(s)][CL244_PAIR]['1_U']
        u_ok = strip(out['systems'][str(s)]['S-PI-mean']['1_U']) == S244['systems'][str(s)][CL244_SPI]['1_U']
        c_ok = strip(out['systems'][str(s)]['C-med(P10)']['1_U']) == S244['systems'][str(s)][CL244_CMED]['1_U']
        rp[str(s)] = {'S-PI-mean actions identical': bool(g_ok and r_ok), 'C-med gains max abs diff': gd,
                      'S-PI-mean U bitwise': bool(u_ok), 'C-med U bitwise': bool(c_ok), 'pair 1 bitwise': bool(p_ok)}
        rp[str(s)]['all_ok'] = bool(g_ok and r_ok and gd == 0.0 and u_ok and c_ok and p_ok)   # recorded, not fatal
    rp['average pair 1 bitwise'] = strip(out['paired']['average'][pairs[-1][0]]['1_U']) == S244['paired']['average'][CL244_PAIR]['1_U']
    checks['cl244_reproduction'] = rp
    # ---------------- section 3 assembly (per system + three-system average)
    sec3 = {}
    for s in S + ['average']:
        src = [prof_all[x] for x in S] if s == 'average' else [prof_all[s]]
        P0 = src[0]['prof']
        pr = {}
        for key_ in P0:
            ent = P0[key_]
            if 'mean' not in ent:
                pr['|'.join(map(str, key_))] = dict(ent)
                continue
            pr['|'.join(map(str, key_))] = {'mean': np.mean([x['prof'][key_]['mean'] for x in src], axis=0),
                                             'median': np.mean([x['prof'][key_]['median'] for x in src], axis=0),
                                             'windows': ent['windows'], 'days': ent['days'],
                                             **({'v0_bar': ent['v0_bar']} if 'v0_bar' in ent else {})}
        fits = {}
        for l in range(3):
            ent = pr['top1|P3|%d' % l]
            for stat in ('mean', 'median'):
                f = Z.shape_fit(np.asarray(ent[stat])[:, 0])
                vb = ent['v0_bar']
                f['implied'] = {'M1_time_shift_s=c/v_bar': f['M1_c']['coef']['c'] / vb if vb else math.nan,
                                'M4_time_shift_s=c/v_bar': f['M4_c_bt_at2']['coef']['c'] / vb if vb else math.nan,
                                'M2_velocity_bias_mps=b': f['M2_bt']['coef']['b'], 'M4_velocity_bias_mps=b': f['M4_c_bt_at2']['coef']['b'],
                                'M3_accel_bias_mps2=2a': 2 * f['M3_at2']['coef']['a'], 'M4_accel_bias_mps2=2a': 2 * f['M4_c_bt_at2']['coef']['a'],
                                'v_bar_mps': vb}
                fits['P3_%d|%s' % (l, stat)] = f
        het = {}
        for l in (0, 2):
            hs = [x['het'][l] for x in src]
            dv = {d: float(np.mean([h['day_values'][d] for h in hs])) for d in hs[0]['day_values']}
            om = float(np.mean([h['overall_mean'] for h in hs]))
            vals = np.array(list(dv.values()))
            het['P3_%d' % l] = {'overall_mean_x_t30_m': om,
                                'day_distribution': C.quantiles(vals),
                                'same_sign_day_share': float(np.mean(np.sign(vals) == np.sign(om))) if len(vals) else math.nan,
                                'per_day': {dev.day_names[d]: v for d, v in dv.items()},
                                'city': {c: {'mean': float(np.mean([h['city'][c]['mean'] for h in hs])),
                                             'windows': hs[0]['city'][c]['windows'], 'days': hs[0]['city'][c]['days']}
                                         for c in hs[0]['city']}}
        sec3[str(s)] = {'profiles': pr, 'shape_fits': fits, 'heterogeneity': het}
    out['section3'] = sec3
    out['section3_meta'] = {'P10_cuts_all_dev': [float(c) for c in cuts_all],
                            'a0_tiers': {'-1': 'not estimable', '0': 'a0 < -0.5', '1': '|a0| <= 0.5', '2': 'a0 > 0.5'}}
    # ---------------- outputs
    os.makedirs(out_dir)
    meta = {'started': started, 'finished': time.strftime('%Y-%m-%d %H:%M:%S %z'), 'numpy': np.__version__,
            'script_sha256': {f: sha256_file(os.path.join(HERE, f)) for f in
                              ('cl247_run.py', 'cl247_core.py', 'cl244_core.py', 'cl243_core.py', 'cl240_core.py')},
            'spec_sha256': cfg['spec_sha256'], 'delta_mm': rep.delta}
    sec3_out = out.pop('section3')
    with open(os.path.join(out_dir, 'SUMMARY.json'), 'w', encoding='utf-8') as f:
        json.dump(strip({'meta': meta, 'results': out}), f, indent=1, sort_keys=True)
    with open(os.path.join(out_dir, 'PROFILES.json'), 'w', encoding='utf-8') as f:
        json.dump(strip({'meta': meta, 'section3': sec3_out, 'section3_meta': out['section3_meta']}), f, indent=1, sort_keys=True)
    with open(os.path.join(out_dir, 'RUN_CHECKS.json'), 'w', encoding='utf-8') as f:
        json.dump(strip(checks), f, indent=1, sort_keys=True)
    for s in S:
        st_ = store[s]
        gn = sorted(st_['G'])
        spi = [SPI_NAME[x] for x in SPI_SRC]
        nat = sorted(st_['NAT'])
        with open(os.path.join(out_dir, 'PER_WINDOW_s%d.csv' % s), 'w', newline='', encoding='utf-8') as f:
            w = csv.writer(f, lineterminator='\n')
            w.writerow(['window_id', 'fold', 'replaceable', 'k0', 'a0', 'a0_tier', 'H_nat'] + ['D_native_%d' % j for j in range(6)] +
                       ['gain|' + g for g in gn] +
                       ['%s|%s' % (k_, c) for k_ in spi for c in ('act', 'best', 'score', 'tau', 'U_w')] +
                       ['%s|%s' % (k_, c) for k_ in nat for c in ('act', 'choice', 'score', 'tau', 'U_w')] +
                       ['decomp|%s|%s' % (SPI_NAME[x], c) for x in ('med', 'mean') for c in ('m', 'Dsw', 'Din', 'ADE_to_m')])
            for k, wid in enumerate(wids):
                row = [wid, int(fold[k]), int(repl[k]), int(st_['K0'][k]), repr(float(st_['a0'][k])), int(st_['tier'][k]),
                       repr(float(st_['Hnat'][k]))] + [repr(float(x)) for x in st_['Dn'][k]]
                row += [repr(float(st_['G'][g][k])) for g in gn]
                for nm in spi:
                    a = st_['acts'][nm]
                    row += [int(a.g[k]), int(a.row[k]) if a.g[k] else '', repr(float(a.score[k])), repr(float(a.tau[k])),
                            repr(float(st_['UW'][nm][k]))]
                for nm in nat:
                    z = st_['NAT'][nm]
                    on = bool(st_['ACT'][nm][k])
                    row += [int(on), int(z['choice'][k]) if on else '', repr(float(z['score'][k])), repr(float(z['tau'][k])),
                            repr(float(st_['UW'][nm][k]))]
                for x in ('med', 'mean'):
                    d_ = st_['DEC'][x]; on = bool(st_['acts'][SPI_NAME[x]].g[k])
                    row += [int(d_['m'][k]), repr(float(d_['dsw'][k])), repr(float(d_['din'][k])), repr(float(d_['dist'][k]))] if on else ['', '', '', '']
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
