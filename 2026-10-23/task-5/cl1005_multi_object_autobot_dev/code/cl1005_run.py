"""CL1005 driver (241): AutoBot multi-object replacement / multi-deletion on the dev set, design page
DESIGN_MULTI_OBJECT_AUTOBOT_20261211.md (20dcab0f...).  Supplementary analysis, exploratory.  Based on cl259_run.py.

  check1  label-free: design 4, first check.  For every window of the three systems, single-action combinations
          built by cl1005_core.build_combo are compared with cl131.semantics.build_actions (tensors, bit for bit) and
          their CPU forward with the ledger output (all modes, 30 frames, x/y: max |diff| <= tol_m and the same Top-1).
  run     truth once per system (check_split first), CL253/CL259 section-B path for C-med, r-hat (F0), C, CG;
          the greedy (cl1005_core.greedy) for all priors; S(F0) is rebuilt from the greedy's first step and compared
          with the stored CL259 / CL253 per-window total bit for bit (design 4, second check: k = 1 of the
          decision-time arm equals S(F0)); H_1 and H'_1 are compared with CL240's H and Hp_donor.  Any failure stops
          the run before a combination forward.  Then the k = 2, 3, 5 arms, their real CPU forwards and the scores.
Nothing derived from truth leaves memory except aggregates, per-fold choices and per-window scalars.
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
import cl248_core as W  # noqa: E402
import cl253_core as K5  # noqa: E402
import cl253_run as R253  # noqa: E402
import cl259_core as K9  # noqa: E402
import cl1005_core as M  # noqa: E402

N_FOLDS = 5
TOL_LABEL_MM = 1e-6
RSS_LIMIT_GB = 40.0
KS = M.KS
KALL = (1,) + KS
REG_COLS = ('baseline', 'C|F0', 'CG|F0', 'S|F0')
AGENT_FIELDS = ('obj_trajs', 'obj_trajs_mask', 'obj_trajs_pos', 'obj_trajs_last_pos')   # = cl131.common.AGENT_FIELDS


class CheckStop(RuntimeError):
    pass


def avg_tree(rep, per):
    """cl253_run.avg_tree with missing values allowed: mean-quantity dicts through Reporter.average, plain numbers ->
    arithmetic mean, None if any system has None / a non-number there; anything else dropped."""
    v0 = per[0]
    if isinstance(v0, dict):
        if 'value' in v0:
            if not all(isinstance(p_, dict) and 'value' in p_ for p_ in per):
                return None
            return rep.average([{'x': p_} for p_ in per])['x']
        return {k: avg_tree(rep, [p_[k] for p_ in per]) for k in v0 if all(isinstance(p_, dict) and k in p_ for p_ in per)}
    num = (int, float, np.integer, np.floating)
    if any(isinstance(p_, bool) or not isinstance(p_, num) for p_ in per):
        return None
    return float(np.mean([float(p_) for p_ in per]))


def rss_gb():
    try:
        with open('/proc/self/status') as f:
            for line in f:
                if line.startswith('VmRSS:'):
                    return float(line.split()[1]) / 1048576.0
    except OSError:
        return None
    return None


def read_csv_cols(path, cols, wids):
    with open(path, newline='', encoding='utf-8') as f:
        rows = list(csv.DictReader(f))
    if [r['window_id'] for r in rows] != list(wids):
        raise RuntimeError('%s: window order' % path)
    return {c: np.array([float(r[c]) if r[c] != '' else np.nan for r in rows]) for c in cols}


def load_adapter(cfg, sd, threads):
    """CPU AutoBot of one system: the ledger's own loader (cl131.model_adapter), checkpoint and binding from the
    ledger header, matmul 'highest', deterministic."""
    import torch
    from cl131.common import load_json
    from cl131.model_adapter import load_checkpoint_model
    torch.set_num_threads(int(threads))
    head = load_json(os.path.join(sd['ledger'], 'HEADER.json'))['model']
    if head['checkpoint_path'] != sd['checkpoint'] or head['checkpoint_sha256'] != sd['checkpoint_sha256']:
        raise RuntimeError('checkpoint differs from the ledger header')
    ad = load_checkpoint_model(cfg['unitraj_root'], load_json(sd['bound_json']), sd['checkpoint'], sd['checkpoint_sha256'],
                               'cpu', 'highest')
    ad.identity['torch_threads'] = torch.get_num_threads()
    return ad


class Forwarder:
    """Real forwards of combinations of one window (batches never mix windows; <= batch_size per call)."""

    def __init__(self, ad, cache_dir, batch_size):
        from cl131 import cache_build as CB
        from cl131.common import AGENT_FIELDS as AF
        if tuple(AF) != AGENT_FIELDS:
            raise RuntimeError('AGENT_FIELDS differ from cl131.common')
        self.ad, self.cache, self.bs, self.CB = ad, cache_dir, int(batch_size), CB
        _, self.crows = CB.cache_index(cache_dir)
        self.n_items = 0
        self.seconds = 0.0

    def window(self, wid):
        meta, arrays = self.CB.load_window(self.cache, self.crows[wid])
        s0 = {f: arrays['s0_' + f] for f in AGENT_FIELDS}
        cand = {f: arrays['cand_' + f] for f in AGENT_FIELDS}
        if int(np.asarray(arrays['w_track_index_to_predict']).reshape(())) != 0:
            raise RuntimeError('track_index_to_predict is not 0')
        return meta, s0, cand, arrays['w_map_polylines'], arrays['w_map_polylines_mask']

    def run(self, wid, keys):
        """keys: list of combination keys -> (traj (n, 6, T, 5) float32, probs (n, 6) float32)."""
        meta, s0, cand, mp, mm = self.window(wid)
        built = []
        for key in keys:
            M.combo_ids(meta['slot_ids'], meta['cand_ids'], key)
            built.append(M.build_combo(s0, cand, key, AGENT_FIELDS))
        trajs, probs = [], []
        for c0 in range(0, len(built), self.bs):
            ch = built[c0:c0 + self.bs]
            b = len(ch)
            t0 = time.time()
            t, p = self.ad.forward(np.stack([x['obj_trajs'] for x in ch]), np.stack([x['obj_trajs_mask'] for x in ch]),
                                   np.broadcast_to(mp, (b,) + mp.shape), np.broadcast_to(mm, (b,) + mm.shape),
                                   np.zeros(b, dtype=np.int64))
            self.seconds += time.time() - t0
            self.n_items += b
            trajs.append(t); probs.append(p)
        if not built:
            return np.zeros((0,)), np.zeros((0,))
        return np.concatenate(trajs), np.concatenate(probs)


# ==================================================================================================== check 1
def check1(cfg, out_dir, log, system=None):
    from cl131 import ledger as L
    from cl131 import semantics as S
    from cl131.common import A_S0, A_DEL, A_REP
    if os.path.exists(out_dir):
        raise SystemExit('%s exists' % out_dir)
    tol = float(cfg['tol_m'])
    res = {'tolerance': {'max_abs_xy_m': tol, 'top1': 'identical'}, 'systems': {}}
    ok_all = True
    seeds = [sd for sd in cfg['seeds'] if system is None or int(sd['system']) == int(system)]
    if not seeds:
        raise SystemExit('no such system')
    for sd in seeds:
        sysv = int(sd['system'])
        ad = load_adapter(cfg, sd, cfg['threads'])
        fw = Forwarder(ad, cfg['cache'], cfg['batch_size'])
        lrows = L._ledger_rows(sd['ledger'])
        st = {'windows': 0, 'actions': 0, 'tensor_mismatch': 0, 'max_abs_xy_m': 0.0, 'max_abs_prob': 0.0, 'top1_changes': 0,
              'windows_over_tol': 0, 'by_type': {'S0': 0, 'D': 0, 'R': 0}}
        t0 = time.time()
        for cnt, wid in enumerate(sorted(lrows)):
            larr, side = L.load_shard(sd['ledger'], lrows[wid])
            meta, s0, cand, mp, mm = fw.window(wid)
            nv = S.n_valid(meta['slot_ids'])
            Lw = len(meta['cand_ids'])
            acts = [(A_S0, -1, -1)]
            if nv > 1:
                acts += [(A_DEL, 1, -1)] + ([(A_DEL, nv - 1, -1)] if nv > 2 else [])
            if Lw:
                acts += [(A_REP, 1, 0), (A_REP, nv - 1, Lw - 1), (A_REP, (nv + 1) // 2, Lw // 2)]
            ref = S.build_actions(s0, cand, acts)
            keys = []
            for j, (kind, o, i) in enumerate(acts):
                key = M.combo_key((o,), ()) if kind == A_DEL else (M.combo_key((), ((o, i),)) if kind == A_REP else M.combo_key())
                keys.append(key)
                b = M.build_combo(s0, cand, key, AGENT_FIELDS)
                if not all(S.arrays_equal(b[f], ref[f][j]) for f in AGENT_FIELDS):
                    st['tensor_mismatch'] += 1
            traj, probs = fw.run(wid, keys)
            kind_l = np.asarray(larr['a_type']).astype(int); o_l = np.asarray(larr['o_slot']).astype(int)
            i_l = np.asarray(larr['i_index']).astype(int)
            over = False
            for j, (kind, o, i) in enumerate(acts):
                r = int(np.flatnonzero((kind_l == kind) & (o_l == o) & (i_l == i))[0])
                d = float(np.max(np.abs(traj[j, :, :30, :2].astype(np.float64) - larr['traj'][r, :, :30, :2].astype(np.float64))))
                dp = float(np.max(np.abs(probs[j].astype(np.float64) - larr['probs'][r].astype(np.float64))))
                t1 = int(np.argmax(probs[j])) != int(np.argmax(larr['probs'][r]))
                st['max_abs_xy_m'] = max(st['max_abs_xy_m'], d); st['max_abs_prob'] = max(st['max_abs_prob'], dp)
                st['top1_changes'] += int(t1)
                st['by_type']['S0' if kind == A_S0 else ('D' if kind == A_DEL else 'R')] += 1
                over |= (d > tol) or t1
            st['windows'] += 1; st['actions'] += len(acts); st['windows_over_tol'] += int(over)
            if (cnt + 1) % 500 == 0:
                log('[cl1005 check1] %d %d windows %.0f s' % (sysv, cnt + 1, time.time() - t0))
        st['seconds'] = round(time.time() - t0, 1)
        st['forward_seconds'] = round(fw.seconds, 1)
        st['forwards_per_second'] = fw.n_items / fw.seconds if fw.seconds else None
        st['model'] = ad.identity
        st['pass'] = bool(st['tensor_mismatch'] == 0 and st['windows_over_tol'] == 0 and st['windows'] == len(lrows))
        ok_all &= st['pass']
        res['systems'][str(sysv)] = st
        log('[cl1005 check1] %d %s' % (sysv, json.dumps({k: v for k, v in st.items() if k != 'model'})))
    res['pass'] = bool(ok_all)
    os.makedirs(out_dir)
    with open(os.path.join(out_dir, 'CHECK1.json'), 'w', encoding='utf-8') as f:
        json.dump(R244.strip(res), f, indent=1, sort_keys=True)
    return 0 if ok_all else 4


# ==================================================================================================== run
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
            raise RuntimeError('bound code %s differs' % f)
    dry = cfg.get('dryrun')
    fw_cap = int(dry['forward_windows']) if dry else None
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
    # ---------------- CL240 donor inputs (as cl253_run.py section D)
    wq0 = R240.read_wq(cfg['seeds'][0]['wq'])
    if sorted(wq0) != wids:
        raise RuntimeError('window table ids')
    tiers240 = [C.speed_tier(float(wq0[w]['v0_mps'])) for w in wids]
    days240 = [wq0[w]['vehicle_day'] for w in wids]
    if [int(wq0[w]['L_w']) for w in wids] != [int(x) for x in dev.L]:
        raise RuntimeError('L_w differs between the window table and the feature table')
    with open(cfg['cl240_config'], encoding='utf-8') as f:
        seed_no = {int(s['system']): int(s['no']) for s in json.load(f)['seeds']}
    checks['cl240_seed_no'] = {str(k): v for k, v in seed_no.items()}
    # ---------------- stored references
    REF = {}
    for sysv in PC.SYSTEMS:
        r = read_csv_cols(cfg['cl259_per_window'][str(sysv)], ['total|' + c for c in REG_COLS] + ['total|N6|F0', 'act|S|F0'], wids)
        r.update(read_csv_cols(cfg['cl253_per_window'][str(sysv)], ['D|H_swap_donor'], wids))
        if not dry:
            r.update(read_csv_cols(cfg['cl240_per_window'][str(sysv)], ['H', 'Hp_donor'], wids))
        REF[sysv] = r
    AB = [(a, alpha) for a in range(N_FOLDS) for alpha in K9.ALPHAS]
    ab_pos = {x: j for j, x in enumerate(AB)}
    N8 = len(K9.LAM8)
    NS = len(AB) * N8                                   # 200 S priors, order [(a, alpha)][lam]
    a_of_p = np.repeat(np.array([a for a, _ in AB], dtype=np.int64), N8)
    out = {'systems': {}, 'per_fold': {}}
    keep_sys = {}
    ydig = None
    for si, sysv in enumerate(PC.SYSTEMS):
        sd = [x for x in cfg['seeds'] if int(x['system']) == sysv][0]
        lrows = L._ledger_rows(sd['ledger'])
        if sorted(lrows) != wids:
            raise RuntimeError('ledger windows')
        # ================================================================ pass 1: truth + every shard
        log('[cl1005] %d pass 1' % sysv)
        truth = None
        if not dry:
            with open(sd['unlock'], encoding='utf-8') as f:
                truth = SC.H5Truth('dev', cfg['h5'], cfg['cache'], 'scoring', json.load(f))
        E = np.empty((n, 30, 2)); Y0 = np.empty((n, 30, 2)); S0S = np.empty((n, 15)); J0 = np.empty(n)
        YALL, KIND = {}, {}
        hy = hashlib.sha256()
        t0 = time.time()
        for k, w in enumerate(wids):
            arrays, side = L.load_shard(sd['ledger'], lrows[w])
            kind = np.asarray(arrays['a_type']).astype(np.int64)
            s0 = int(np.flatnonzero(kind == C.A_S0)[0])
            yy, kk = C.top1_xy(arrays['traj'][s0:s0 + 1], arrays['probs'][s0:s0 + 1])
            Y0[k] = yy[0]
            S0S[k] = Q.s0_summary(arrays['traj'][s0], arrays['probs'][s0])
            if repl[k]:
                Y, _ = C.top1_xy(arrays['traj'], arrays['probs'])
                sw = kind == C.A_REP
                Lk = int(dev.L[k])
                o_l = np.asarray(arrays['o_slot'])[sw].astype(np.int64); i_l = np.asarray(arrays['i_index'])[sw].astype(np.int64)
                if not (np.array_equal(o_l, np.repeat(np.arange(1, C.K + 1), Lk)) and np.array_equal(i_l, np.tile(np.arange(Lk), C.K))):
                    raise RuntimeError('%s: swap order' % w)
                de = kind == C.A_DEL
                if not np.array_equal(np.asarray(arrays['o_slot'])[de].astype(np.int64), np.arange(1, C.K + 1)):
                    raise RuntimeError('%s: deletion order' % w)
                if not np.array_equal(Y[s0], Y0[k]):
                    raise RuntimeError('%s: S0 row' % w)
                YALL[k], KIND[k] = Y, kind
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
        chk = {'truth_gate': gate, 'pass1_seconds': round(time.time() - t0, 1), 'truth_identical_to_first': hy.hexdigest() == ydig,
               'rss_gb_after_pass1': rss_gb()}
        # ================================================================ C-med (P10), residuals (CL245 code path)
        pri10 = {K: P.build_prior(E, v0, day, rec, elig[K], 'P10') for K in keys}
        pri3 = {K: P.build_prior(E, v0, day, rec, elig[K], 'P3') for K in keys}
        MED = {}
        for K in keys:
            p = pri10[K]
            meds = {s: Q.stratum_median(E, np.flatnonzero(elig[K] & (p['strata'] == s))) for s in p['prior']}
            arr = np.empty((n, 30, 2))
            for k in range(n):
                s = int(p['strata'][k])
                if s in p['prior']:
                    arr[k] = meds[s]
                else:
                    q = pri3[K]; s3 = int(q['strata'][k])
                    arr[k] = Q.stratum_median(E, np.flatnonzero(elig[K] & (q['strata'] == s3)))
            MED[K] = arr

        def et(K, k):
            return MED[Z.resid_key(K, fold[k])][k]
        R_of = {K: np.stack([E[k] - et(K, k) for k in range(n)]) for K in keys if len(K) <= 2}
        Rout = np.stack([R_of[frozenset({int(fold[k])})][k] for k in range(n)])
        Etil = np.stack([MED[frozenset({int(fold[k])})][k] for k in range(n)])
        Gc = Q.corr_gain(E, Etil)
        Ytruth = Y0 - E
        reg = {'total|baseline_bitwise': bool(np.array_equal(Gc, REF[sysv]['total|baseline']))}
        if not reg['total|baseline_bitwise']:
            raise CheckStop(json.dumps({'system': sysv, 'regression': reg}))
        # ================================================================ r-hat (F0), C and CG (CL253 section B, F0 only)
        Xb, dfeat = R245.features(cfg, dev, FV, CB, Nw, Lw, S0S)
        X0 = Xb['rep']
        fits = {}

        def pred(K, alpha, idx):
            key = (K, alpha)
            if key not in fits:
                m = allowed[K] & repl
                fits[key] = Q.Ridge(X0[m], R_of[K][m].reshape(-1, 60), alpha)
            return fits[key].predict(X0[idx]).reshape(-1, 30, 2)

        def keep_of(a):
            return dev.days_mask(set(range(len(dev.day_names))) - dev.fold_days(a))
        BASEB = {alpha: {a: np.zeros((n, 30, 2)) for a in range(N_FOLDS)} for alpha in K5.ALPHAS_B}
        CincB = np.zeros(n); CGB = {'inc': np.zeros(n), 'act': np.zeros(n, dtype=bool)}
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
                    ph[mb] = pred(Z.model_key(a, b), alpha, tr[mb])
                for g_ in range(N_FOLDS):
                    m = np.flatnonzero((fold == g_) & repl)
                    BASEB[alpha][a][m] = ph[fold[tr] == g_] if g_ != a else pred(frozenset({a}), alpha, m)
                for lam in K5.LAM_C_B:
                    inc = np.zeros(n); inc[tr] = K5.c_outer(Rtr, ph, lam)
                    cC.append({'lam': lam, 'alpha': alpha, 'U': PC.agg3(dev, inc, keep)['mean']})
                for lam in K5.LAM_GATED_B:
                    p = lam * ph
                    for c in Z.grid_candidates(PC, dev, W.gate_score(p), Q.corr_gain(Rtr, p), tr, keep):
                        c['lam'] = lam; c['alpha'] = alpha
                        cG.append(c)
            chC = Q.select_lam_alpha(cC)
            CincB[te] = K5.c_outer(Rout[te], BASEB[chC['alpha']][a][te], chC['lam'])
            chG = K5.select_joint3(cG, PC.SEL_TOL_MM)
            gi, ga, _ = K5.cg_outer(Rout[te], BASEB[chG['alpha']][a][te], chG['lam'], chG['tau'])
            CGB['inc'][te], CGB['act'][te] = gi, ga
        TOT = {'baseline': Gc, 'C|F0': Gc + CincB, 'CG|F0': Gc + CGB['inc']}
        for c in ('C|F0', 'CG|F0'):
            reg['total|%s_bitwise' % c] = bool(np.array_equal(TOT[c], REF[sysv]['total|' + c]))
        if not all(reg.values()):
            raise CheckStop(json.dumps({'system': sysv, 'regression': reg}))
        # ================================================================ pass 2: greedy for every prior (memory only)
        log('[cl1005] %d pass 2 (greedy)' % sysv)
        pools0 = C.donor_pools(tiers240, days240, J0, wids)
        SC1 = np.full((NS, n), np.nan); J1 = np.full((NS, n), -1, dtype=np.int64); U1 = np.full((NS, n), np.nan)
        SG = {k: np.full((NS, n), np.nan) for k in KALL}          # predicted gain of the k-combination
        UA = {k: np.full((NS, n), np.nan) for k in KALL}          # additive realized gain under the prior's outer-fold residual
        PICK = {}                                                 # k -> (NS, kmax) picks per window (dict by window)
        HPK, HG = {}, {}                                          # H: picks (5,), gains (5,)
        HPP, HPG, HPEP = {}, {}, {}                               # H': (R, 5) picks, gains; scaled donor fields
        DORD, DORD_D, DRND = {}, {}, {}                           # deletion orderings
        mx = {'label_D': 0.0, 'step1_vs_pick_dhat_score_maxabs': 0.0, 'step1_vs_pick_dhat_j_mismatch': 0}
        H1 = np.zeros(n); HP1 = np.full(n, np.nan)
        t0 = time.time()
        for cnt, k in enumerate(r_idx):
            k = int(k)
            Y, kind = YALL[k], KIND[k]
            s0 = int(np.flatnonzero(kind == C.A_S0)[0])
            sw = kind == C.A_REP
            de = kind == C.A_DEL
            swr = np.flatnonzero(sw)
            Lk = int(dev.L[k])
            wi = int(dev.widx[k]); a0, Mr = int(dev.row_off[wi]), int(dev.n_rows[wi])
            Draw = C.gains(Y, s0, Ytruth[k])
            if not dry:                                                       # label table values: real run only
                mx['label_D'] = max(mx['label_D'], float(np.max(np.abs(Draw[sw] - lab['D'][si, 0, a0:a0 + Mr]))))
            g = int(fold[k])
            res5 = np.stack([R_of[Z.model_key(a, g)][k] for a in range(N_FOLDS)])
            base = np.stack([BASEB[alpha][a][k] for a, alpha in AB])
            pri = K9.prior_stack(base, K9.LAM8)                               # (200, 30, 2)
            ebars = [pri, E[k][None]]
            has_pool = len(pools0[k]) > 0
            if has_pool:
                dons = K5.donor_draw(seed_no[sysv], k, pools0[k])
                J0w = float(C.ade_mm(Y0[k], Y0[k] - E[k]))
                ep = C.scaled_donor_fields(E[dons], J0w)
                ebars.append(ep)
                HPEP[k] = ep
            picks, gains = M.greedy(Y, s0, sw, Lk, np.concatenate(ebars))
            # direct check of step 1 against cl259_core.pick_dhat on the 200 S priors
            (ps, pj), = K9.pick_dhat(Y, s0, sw, pri)
            mx['step1_vs_pick_dhat_score_maxabs'] = max(mx['step1_vs_pick_dhat_score_maxabs'],
                                                        float(np.max(np.abs(ps - gains[:NS, 0]))))
            mx['step1_vs_pick_dhat_j_mismatch'] += int(np.sum(pj != picks[:NS, 0]))
            Dc1 = K9.window_realized(Y, s0, sw, res5)                         # (5, m): S(F0)'s realized values
            SC1[:, k], J1[:, k] = gains[:NS, 0], picks[:NS, 0]
            U1[:, k] = Dc1[a_of_p, picks[:NS, 0]]
            PICK[k] = picks[:NS].astype(np.int16)
            for kk in KALL:
                SG[kk][:, k] = gains[:NS, kk - 1]
                for p_ in range(NS):
                    rows = swr[M.prefix(picks[p_], kk)]
                    if len(rows) == 1:
                        UA[kk][p_, k] = Dc1[a_of_p[p_], picks[p_, 0]]
                    else:
                        UA[kk][p_, k] = M.realized(Y[s0], M.additive(Y, s0, rows), Y[s0] - res5[a_of_p[p_]])
            HPK[k], HG[k] = picks[NS], gains[NS]
            H1[k] = gains[NS, 0] if gains[NS, 0] > 0 else 0.0
            if has_pool:
                HPP[k], HPG[k] = picks[NS + 1:], gains[NS + 1:]
                HP1[k] = float(np.mean(np.where(gains[NS + 1:, 0] > 0, gains[NS + 1:, 0], 0.0)))
            # deletions: true single-deletion gains, donor-placebo gains, random
            DORD[k] = M.delete_order(Draw[de])
            if has_pool:
                Dpl = C.gains(Y, s0, Y[s0][None] - ep)[:, de]
                DORD_D[k] = [M.delete_order(Dpl[d]) for d in range(len(ep))]
            DRND[k] = M.random_deletions(seed_no[sysv], k, int(de.sum()))
            if (cnt + 1) % 500 == 0:
                log('[cl1005]   pass 2 %d windows %.0f s rss %.1f GB' % (cnt + 1, time.time() - t0, rss_gb() or -1))
        chk.update(pass2_seconds=round(time.time() - t0, 1), max_abs_diff=mx, rss_gb_after_pass2=rss_gb())
        if not dry and mx['label_D'] > TOL_LABEL_MM:
            raise RuntimeError('label reconciliation %r' % mx)
        if mx['step1_vs_pick_dhat_score_maxabs'] != 0.0 or mx['step1_vs_pick_dhat_j_mismatch'] != 0:
            raise CheckStop(json.dumps({'system': sysv, 'step1_vs_pick_dhat': mx}))

        # ---------------- selection helpers (cl259_run.s_arm on the S store)
        def s_arm(score_of, real_of):
            """score_of(p) / real_of(p): (n,) arrays for prior index p.  Returns act, inc, pred, chosen prior per window,
            per-fold choices (cl253_core.select_joint3 over (alpha, lam, tau), CL253 LAM8 grid)."""
            act = np.zeros(n, dtype=bool); inc = np.zeros(n); prd = np.zeros(n); pch = np.full(n, -1, dtype=np.int64); sels = []
            for a in range(N_FOLDS):
                keep = keep_of(a)
                tr = r_idx[fold[r_idx] != a]; te = r_idx[fold[r_idx] == a]
                cands = []
                for alpha in K9.ALPHAS:
                    for li, lam in enumerate(K9.LAM8):
                        p_ = ab_pos[(a, alpha)] * N8 + li
                        s_, u_ = score_of(p_), real_of(p_)
                        for c in Z.grid_candidates(PC, dev, s_[tr], u_[tr], tr, keep):
                            c['lam'] = lam; c['alpha'] = alpha; c['_p'] = p_
                            cands.append(c)
                ch = K5.select_joint3(cands, PC.SEL_TOL_MM)
                p_ = ch['_p']
                s_, u_ = score_of(p_), real_of(p_)
                on = te[np.isfinite(s_[te]) & (s_[te] > ch['tau'])]
                act[on] = True; inc[on] = u_[on]; prd[on] = s_[on]; pch[te] = p_
                sels.append({'outer_fold': a, 'chosen': {k_: v_ for k_, v_ in ch.items() if not k_.startswith('_')}})
            return act, inc, prd, pch, sels
        # ---- design 4, second check: S(F0) rebuilt from the greedy's first step = stored S(F0), window by window
        actS, incS, prdS, pS, selsS = s_arm(lambda p_: SC1[p_], lambda p_: U1[p_])
        TOT['S|F0'] = Z.total_with_action(Gc, actS, incS)
        reg['total|S|F0_bitwise'] = bool(np.array_equal(TOT['S|F0'], REF[sysv]['total|S|F0']))
        reg['act|S|F0_identical'] = bool(np.array_equal(actS.astype(np.int64), REF[sysv]['act|S|F0'].astype(np.int64)))
        # S_1 through the k-path (gains / additive realized at k = 1) with S(F0)'s per-fold choices
        act1, inc1 = np.zeros(n, dtype=bool), np.zeros(n)
        for x in selsS:
            a, ch = x['outer_fold'], x['chosen']
            p_ = ab_pos[(a, ch['alpha'])] * N8 + K9.LAM8.index(ch['lam'])
            te = r_idx[fold[r_idx] == a]
            on = te[np.isfinite(SG[1][p_, te]) & (SG[1][p_, te] > ch['tau'])]
            act1[on] = True; inc1[on] = UA[1][p_, on]
        reg['S_1_act_equals_S|F0'] = bool(np.array_equal(act1, actS))
        reg['S_1_gain_equals_S|F0_bitwise'] = bool(np.array_equal(inc1, np.where(actS, incS, 0.0)))
        hc = {'Hp_1_vs_CL253_D|H_swap_donor_bitwise': bool(np.array_equal(
            np.where(repl & ~np.isnan(HP1), HP1, 0.0), np.where(repl & ~np.isnan(REF[sysv]['D|H_swap_donor']), REF[sysv]['D|H_swap_donor'], 0.0)))}
        if not dry:
            Href = np.where(repl, REF[sysv]['H'], 0.0)
            hc['H_1_vs_CL240_H_bitwise'] = bool(np.array_equal(H1, Href))
            hc['Hp_1_vs_CL240_Hp_donor_bitwise'] = bool(np.array_equal(
                np.where(repl & ~np.isnan(HP1), HP1, 0.0), np.where(repl & ~np.isnan(REF[sysv]['Hp_donor']), REF[sysv]['Hp_donor'], 0.0)))
        reg['posthoc_k1'] = hc
        flat = [v_ for k_, v_ in reg.items() if k_ != 'posthoc_k1'] + list(hc.values())
        if not all(flat):
            raise CheckStop(json.dumps({'system': sysv, 'checks': reg}, sort_keys=True))
        log('[cl1005] %d design-4 check 2 and k = 1 references passed' % sysv)
        # ================================================================ selections for k = 2, 3, 5
        SEL = {}                                    # name -> {'act': (n,), 'pred': (n,), 'combo': {k: swap rows}, ...}
        per_fold = {'S|F0': selsS}
        for kk in KS:
            # S_k: S(F0)'s per-fold (alpha, lam, tau), not re-tuned
            act, prd, combo = np.zeros(n, dtype=bool), np.zeros(n), {}
            for x in selsS:
                a, ch = x['outer_fold'], x['chosen']
                p_ = ab_pos[(a, ch['alpha'])] * N8 + K9.LAM8.index(ch['lam'])
                for k in r_idx[fold[r_idx] == a]:
                    sc = SG[kk][p_, k]
                    if np.isfinite(sc) and sc > ch['tau']:
                        act[k] = True; prd[k] = sc; combo[int(k)] = M.prefix(PICK[int(k)][p_], kk)
            SEL['S_%d' % kk] = {'act': act, 'pred': prd, 'combo': combo, 'truth': 'resid'}
            # S_k^tune: nested re-tuning on the CL253 grid with the additive realized gain (sensitivity, not read)
            a_t, _, p_t, pch, sels_t = s_arm(lambda p_, kk=kk: SG[kk][p_], lambda p_, kk=kk: UA[kk][p_])
            SEL['Stune_%d' % kk] = {'act': a_t, 'pred': p_t, 'combo': {int(k): M.prefix(PICK[int(k)][pch[k]], kk) for k in np.flatnonzero(a_t)},
                                    'truth': 'resid'}
            per_fold['Stune_%d' % kk] = sels_t
            # H_k (truth error), H'_k (donor errors)
            act, prd, combo = np.zeros(n, dtype=bool), np.zeros(n), {}
            for k in r_idx:
                k = int(k)
                if HG[k][0] > 0:
                    act[k] = True; prd[k] = M.gain_at(HG[k], kk); combo[k] = M.prefix(HPK[k], kk)
            SEL['H_%d' % kk] = {'act': act, 'pred': prd, 'combo': combo, 'truth': 'native'}
            combo = {}
            for k in HPP:
                combo[k] = [M.prefix(HPP[k][d], kk) if HPG[k][d, 0] > 0 else None for d in range(len(HPP[k]))]
            SEL['Hp_%d' % kk] = {'combo': combo, 'truth': 'donor'}
            SEL['DEL_true_%d' % kk] = {'dels': {int(k): sorted(DORD[int(k)][:kk].tolist()) for k in r_idx}}
            SEL['DEL_donor_%d' % kk] = {'dels': {k: [sorted(o_[:kk].tolist()) for o_ in v_] for k, v_ in DORD_D.items()}}
            SEL['DEL_rand_%d' % kk] = {'dels': {int(k): DRND[int(k)][kk].tolist() for k in r_idx}}
        # k = 1 of the re-tuning path equals S(F0) (identity record)
        a_1, i_1, _, _, _ = s_arm(lambda p_: SG[1][p_], lambda p_: UA[1][p_])
        reg['Stune_1_total_equals_S|F0_bitwise'] = bool(np.array_equal(Z.total_with_action(Gc, a_1, i_1), TOT['S|F0']))
        # ================================================================ real forwards (CPU)
        log('[cl1005] %d forwards' % sysv)
        ad = load_adapter(cfg, sd, cfg['threads'])
        fwd = Forwarder(ad, cfg['cache'], cfg['batch_size'])
        fw_windows = set(int(k) for k in r_idx) if fw_cap is None else set(int(k) for k in r_idx[:fw_cap])
        NF = {nm: np.zeros(n) for nm in ('S', 'Stune', 'H', 'Hp', 'DEL_true', 'DEL_donor', 'DEL_rand', 'all')}
        VAL = {}                                    # arm name -> per-window realized gain (real forward)
        VAL_ADD = {}                                # arm name -> per-window realized gain (additive output), swaps only
        APPROX = {}                                 # arm -> list of (traj_err_mm, add_gain, real_gain)
        for nm in SEL:
            VAL[nm] = np.zeros(n); VAL_ADD[nm] = np.zeros(n); APPROX[nm] = []
        t0 = time.time()
        for cnt, k in enumerate(r_idx):
            k = int(k)
            Y, kind = YALL[k], KIND[k]
            s0 = int(np.flatnonzero(kind == C.A_S0)[0])
            swr = np.flatnonzero(kind == C.A_REP); der = np.flatnonzero(kind == C.A_DEL)
            Lk = int(dev.L[k])
            need = {}                                # key -> list of (arm, slot in that arm)
            jobs = []                                # (arm name, family, combination key, rows for the additive output, truth)

            def swap_key(qs):
                return M.combo_key((), [M.swap_oi(q, Lk) for q in qs])
            for nm, s in SEL.items():
                fam = nm.rsplit('_', 1)[0]
                if 'combo' in s:
                    items = s['combo'].get(k)
                    if items is None:
                        continue
                    lst = items if fam == 'Hp' else [items]
                    for d, qs in enumerate(lst):
                        if qs is None:
                            continue
                        jobs.append((nm, fam, d, swap_key(qs), [int(swr[q]) for q in qs]))
                else:
                    items = s['dels'].get(k)
                    if items is None:
                        continue
                    lst = items if fam == 'DEL_donor' else [items]
                    for d, os_ in enumerate(lst):
                        jobs.append((nm, fam, d, M.combo_key(os_, ()), [int(der[o - 1]) for o in os_]))
            for nm, fam, d, key, rows in jobs:
                if len(rows) >= 2:
                    need.setdefault(key, []).append(nm)
            fkeys = sorted(need)
            real = k in fw_windows
            if real and fkeys:
                traj, probs = fwd.run(wids[k], fkeys)
                Yf, _ = C.top1_xy(traj, probs)
                OUT = {key: Yf[j] for j, key in enumerate(fkeys)}
            else:
                OUT = {}
            NF['all'][k] = len(fkeys) if real else 0
            seen = {f_: set() for f_ in NF}
            for nm, fam, d, key, rows in jobs:
                Yadd = M.additive(Y, s0, rows)
                Yout = Y[rows[0]] if len(rows) == 1 else (OUT[key] if key in OUT else Yadd)
                if len(rows) >= 2 and key in OUT:
                    seen[fam].add(key)
                if fam in ('S', 'Stune'):
                    yt = Y[s0] - Rout[k]
                elif fam in ('Hp',):
                    yt = Y[s0] - HPEP[k][d]
                else:
                    yt = Ytruth[k]
                gr, ga = M.realized(Y[s0], Yout, yt), M.realized(Y[s0], Yadd, yt)
                if fam in ('Hp', 'DEL_donor'):
                    R_ = len(SEL[nm]['combo'][k]) if fam == 'Hp' else len(SEL[nm]['dels'][k])
                    VAL[nm][k] += gr / R_; VAL_ADD[nm][k] += ga / R_
                else:
                    VAL[nm][k] = gr; VAL_ADD[nm][k] = ga
                if len(rows) >= 2 and key in OUT:
                    APPROX[nm].append((1000.0 * float(np.linalg.norm(Yout - Yadd, axis=-1).mean()), ga, gr))
            for f_ in seen:
                if f_ != 'all':
                    NF[f_][k] = len(seen[f_])
            if (cnt + 1) % 250 == 0:
                log('[cl1005]   forwards %d windows %d items %.0f s (%.1f/s)' % (cnt + 1, fwd.n_items, time.time() - t0,
                                                                                fwd.n_items / max(fwd.seconds, 1e-9)))
        chk['forwards'] = {'items': fwd.n_items, 'forward_seconds': round(fwd.seconds, 1), 'wall_seconds': round(time.time() - t0, 1),
                           'model': ad.identity, 'windows_with_real_forwards': len(fw_windows)}
        del ad, fwd
        # ================================================================ per-system quantities
        ARM, PW = {}, {'fold': fold.astype(np.int64), 'replaceable': repl.astype(np.int64)}
        TOT['N6|F0'] = REF[sysv]['total|N6|F0']
        pairs = {}
        for kk in KS:
            for fam in ('S', 'Stune'):
                nm = '%s_%d' % (fam, kk)
                act = SEL[nm]['act']
                inc = np.where(act, VAL[nm], 0.0)
                TOT[nm] = Z.total_with_action(Gc, act, inc)
                o = R245.qblock(rep, TOT[nm], inc, act, SEL[nm]['pred'], rep.delta, n)
                o['additive_increment_over_Cmed'] = rep.mean_q(np.where(act, VAL_ADD[nm], 0.0))
                sizes = [len(SEL[nm]['combo'][int(k)]) for k in np.flatnonzero(act)]
                o['combination_size_counts'] = {str(s_): int(sum(1 for x in sizes if x == s_)) for s_ in range(1, kk + 1)}
                ARM[nm] = o
                PW['act|' + nm] = act.astype(np.int64)
                PW['total|' + nm] = TOT[nm]
                PW['add_total|' + nm] = Z.total_with_action(Gc, act, np.where(act, VAL_ADD[nm], 0.0))
                pairs['%s - N6(F0)' % nm] = R244.paired(rep, TOT[nm], TOT['N6|F0'])
                pairs['%s - S(F0)' % nm] = R244.paired(rep, TOT[nm], TOT['S|F0'])
                pairs['inc: %s - C-med(P10)' % nm] = R244.paired(rep, TOT[nm], Gc)
            pairs['Stune_%d - S_%d' % (kk, kk)] = R244.paired(rep, TOT['Stune_%d' % kk], TOT['S_%d' % kk])
        pairs['S(F0) - N6(F0)'] = R244.paired(rep, TOT['S|F0'], TOT['N6|F0'])
        pairs['inc: S|F0 - C-med(P10)'] = R244.paired(rep, TOT['S|F0'], Gc)
        has_pool = np.array([len(p_) > 0 for p_ in pools0]) & repl
        POST = {'H_1': H1, 'Hp_1': np.where(has_pool, HP1, 0.0)}
        for kk in KS:
            POST['H_%d' % kk] = VAL['H_%d' % kk]
            POST['Hp_%d' % kk] = np.where(has_pool, VAL['Hp_%d' % kk], 0.0)
            for d_ in ('true', 'donor', 'rand'):
                POST['DEL_%s_%d' % (d_, kk)] = np.where(has_pool | (d_ != 'donor'), VAL['DEL_%s_%d' % (d_, kk)], 0.0)
        post = {nm: rep.mean_q(v_) for nm, v_ in POST.items()}
        post['H_on_pool_windows'] = {str(kk): rep.mean_q(np.where(has_pool, POST['H_%d' % kk], 0.0)) for kk in KALL}
        post_add = {nm: rep.mean_q(VAL_ADD[nm]) for nm in SEL if nm.startswith(('H_', 'Hp_', 'DEL_'))}
        for nm, v_ in POST.items():
            PW[nm] = v_
        for f_ in NF:
            PW['new_forwards|' + f_] = NF[f_]
        approx = {}
        for nm, lst in APPROX.items():
            if not lst:
                approx[nm] = {'n_combinations': 0}
                continue
            a_ = np.array(lst)
            approx[nm] = {'n_combinations': len(lst), 'traj_abs_diff_mm': C.quantiles(a_[:, 0]),
                          'gain_additive_minus_real_mm': C.quantiles(a_[:, 1] - a_[:, 2]),
                          'pearson_additive_vs_real_gain': C.pearson(a_[:, 1], a_[:, 2]),
                          'spearman_additive_vs_real_gain': C.spearman(a_[:, 1], a_[:, 2])}
        nf = {f_: {'mean_replaceable': float(NF[f_][repl].mean()), 'median_replaceable': float(np.median(NF[f_][repl])),
                   'max': float(NF[f_].max()), 'total': float(NF[f_].sum())} for f_ in NF}
        menu = {'swap_menu_forwards_per_window (1 + 14 L_w)': {'mean_replaceable': float((1 + C.K * Lw[repl]).mean()),
                                                                'median_replaceable': float(np.median(1 + C.K * Lw[repl]))},
                'deletion_menu_forwards_per_window (1 + n_occ)': {'mean_replaceable': float(1 + C.K)}}
        out['systems'][str(sysv)] = {'arms': ARM, 'pairs': pairs, 'posthoc': post, 'posthoc_additive': post_add,
                                     'additive_approximation': approx, 'new_forwards_per_window': nf, 'menu_forwards': menu,
                                     'C-med|P10 (baseline)': {'1_U_total': rep.mean_q(Gc)}}
        out['per_fold'][str(sysv)] = per_fold
        chk['checks'] = reg
        chk['donor_pool_empty_replaceable_windows'] = int(np.sum(repl & ~has_pool))
        chk['rss_gb_end'] = rss_gb()
        checks['systems'][str(sysv)] = chk
        keep_sys[sysv] = {'PW': PW}
        del E, Ytruth, R_of, Rout, BASEB, YALL, KIND, SG, UA, PICK, HPEP
    # ==================================================================== three-system quantities
    S = list(PC.SYSTEMS)
    delta = rep.delta
    avg = avg_tree(rep, [out['systems'][str(s)] for s in S])
    out['average'] = avg

    def st(q):
        return R253.endpoint(q, delta)
    main = {str(kk): st(avg['pairs']['S_%d - N6(F0)' % kk]['1_U']) for kk in KS}
    rd = {'delta_mm': delta,
          'main_S_k_minus_N6_three_system_average': main,
          'main_reading': M.design_reading({kk: main[str(kk)]['state'] for kk in KS}),
          'main_per_system_descriptive': {str(s): {str(kk): st(out['systems'][str(s)]['pairs']['S_%d - N6(F0)' % kk]['1_U'])
                                                   for kk in KS} for s in S},
          'S(F0)_minus_N6_reproduced': st(avg['pairs']['S(F0) - N6(F0)']['1_U']),
          'S_k_minus_S(F0)': {str(kk): st(avg['pairs']['S_%d - S(F0)' % kk]['1_U']) for kk in KS},
          'S_k_increment_over_Cmed': {str(kk): st(avg['pairs']['inc: S_%d - C-med(P10)' % kk]['1_U']) for kk in KS},
          'sensitivity_Stune_k_minus_N6': {str(kk): st(avg['pairs']['Stune_%d - N6(F0)' % kk]['1_U']) for kk in KS},
          'sensitivity_Stune_k_minus_S_k': {}}
    for kk in KS:
        e_ = st(avg['pairs']['Stune_%d - S_%d' % (kk, kk)]['1_U'])
        e_['exceeds_Delta'] = None if e_['value'] is None else bool(e_['value'] > delta)
        rd['sensitivity_Stune_k_minus_S_k'][str(kk)] = e_
    pv = {nm: avg['posthoc'][nm]['value'] for nm in avg['posthoc'] if isinstance(avg['posthoc'][nm], dict) and 'value' in avg['posthoc'][nm]}
    hpool = {kk: avg['posthoc']['H_on_pool_windows'][str(kk)]['value'] for kk in KALL}
    rd['posthoc_ratios'] = {'Hp_k_over_H_k_on_pool_windows': {str(kk): R240.ratio(pv['Hp_%d' % kk], hpool[kk]) for kk in KALL},
                            'H_k_over_H_1': {str(kk): R240.ratio(pv['H_%d' % kk], pv['H_1']) for kk in KALL}}
    out['readings'] = rd
    checks['three_systems'] = {'all_checks_passed': True}
    # ---------------- outputs
    os.makedirs(out_dir)
    m_ = {'started': started, 'finished': time.strftime('%Y-%m-%d %H:%M:%S %z'), 'numpy': np.__version__,
          'script_sha256': {f: R244.sha256_file(os.path.join(HERE, f)) for f in ('cl1005_run.py', 'cl1005_core.py')},
          'design_sha256': cfg['design_sha256'], 'label': 'supplementary analysis, exploratory', 'delta_mm': delta,
          'n_windows': n, 'n_replaceable': n_rep, 'dryrun': bool(dry)}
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
    for nm in ('run', 'check1'):
        r = sub.add_parser(nm)
        r.add_argument('--config', required=True)
        r.add_argument('--out', required=True)
        if nm == 'check1':
            r.add_argument('--system', type=int)
    a = ap.parse_args(argv)
    with open(a.config, encoding='utf-8') as f:
        cfg = json.load(f)
    lg = lambda s: print(s, file=sys.stderr, flush=True)  # noqa: E731
    if a.cmd == 'check1':
        return check1(cfg, a.out, lg, a.system)
    try:
        return run(cfg, a.out, lg)
    except CheckStop as e:
        os.makedirs(a.out)
        with open(os.path.join(a.out, 'CHECK_FAILED.json'), 'w', encoding='utf-8') as f:
            f.write(str(e))
        lg('[cl1005] STOP: a design-4 / reference check failed')
        return 4


if __name__ == '__main__':
    sys.exit(main())
