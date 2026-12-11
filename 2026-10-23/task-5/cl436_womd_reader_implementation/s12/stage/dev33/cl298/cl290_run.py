"""CL290 part 1 driver (241): SPEC_CL290_PART1_v0_1.md (5ea0a50c...) with SUPPLEMENT_01_CL290_PART1.md (048ed675...).
Derived from cl259_run.py (f3b87a55...): the statements kept from it (pass 1, C-med P10, residuals, ridge fits, BASEB for F0,
N6 fields / corr / selection, s_arm / lam_keys for S and S_donor) keep their scope and order; bound functions are called
from their modules as is.  Dropped: F1, C / CG, N1-N5, S+, S_dir, S+cheap, S_perm, S_rand58 and their outputs.

One process, three systems.  Per system:
  pass 1   truth once (H5Truth, check_split inside the constructor) + every ledger shard; Top-1 trajectories of the actions of
           every replaceable window kept in memory (float64, cl240_core.top1_xy).
  memory   C-med (P10), residuals, ridge fits, BASEB (F0) -> baseline regression; N6 selection (old inner path) -> N6
           regression; frozen c_6 on inner-holdout and outer windows.
  pass 2   no file access: per replaceable window, the S / mode a,c prior p = lam * rhat and the mode b prior q = p - c_6 on
           its own menu O(w) and on the first 16 donors of its pool (prefix winners K = 1, 4, 16); realized gains.
  checks   S, S_donor (old path) -> regression; R(D_1, c) = S_donor, R(O, c) = S; T1 all off = N6; actual T1; T2 all off = T1.
  then     T2, T1[K], M1, M2, aggregation, endpoints, readings.
Nothing is written unless every check passes for all three systems.  e, r and truth coordinates stay in memory.

Subcommands: run (real / synthetic), timing (one system, one outer fold, synthetic stand-in truth, no label table).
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
import cl290_core as K0  # noqa: E402

N_FOLDS = 5
TOL_LABEL_MM = 1e-6
RSS_LIMIT_GB = 12.0
LIB_MAX = max(K0.PREFIX_K)
REG_TOT = ('baseline', 'N6|F0', 'S|F0', 'Sdonor|F0')
REG_ACT = ('N6|F0', 'S|F0', 'Sdonor|F0')
OLD_FOLD_ARMS = ('N6|F0', 'S|F0', 'Sdonor|F0')
BOUND = ('cl240_run.py', 'cl248_core.py', 'cl245_run.py', 'cl245_core.py', 'cl244_run.py', 'cl244_core.py', 'cl243_core.py', 'cl240_core.py',
         'cl247_core.py', 'cl253_run.py', 'cl253_core.py', 'cl259_core.py')


class RegressionStop(RuntimeError):
    pass


class ResourceStop(RuntimeError):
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


DISK_PATH, DISK_MIN_GB = '/mnt/evo', 70.0


def free_gb(path):
    """Free space (GB, 2**30 bytes, available to this user) of the file system holding path; None where unavailable."""
    try:
        st = os.statvfs(path)
    except (OSError, AttributeError):
        return None
    return st.f_bavail * st.f_frsize / 2.0 ** 30


def rss_check(where, chk):
    """Resource stop lines of the brief: resident memory above 12 GB, or less than 70 GB free on /mnt/evo."""
    g = rss_gb()
    chk.setdefault('rss_gb', {})[where] = g
    if g is not None and g > RSS_LIMIT_GB:
        raise ResourceStop('resident memory %.2f GB exceeds %.0f GB at %s' % (g, RSS_LIMIT_GB, where))
    fg = free_gb(DISK_PATH)
    chk.setdefault('mnt_evo_free_gb', {})[where] = fg
    if fg is not None and fg < DISK_MIN_GB:
        raise ResourceStop('%s has %.1f GB free (< %.0f GB) at %s' % (DISK_PATH, fg, DISK_MIN_GB, where))


def lam_out(v):
    return 'dir' if v == K9.DIR else v


def load_dev_only(cfg):
    """Timing mode: the label-free dev structure only (no label table, no Reporter)."""
    sys.path.insert(0, cfg['v12_code'])
    from cl162 import core as PC
    return PC, PC.Dev(cfg['features'], verify=True, load_x=False)


def read_refs(cfg, systems, wids):
    """Independent CL259 references: the seven per-window columns and the per-fold choices of N6, S, S_donor (F0)."""
    ref = {}
    with open(cfg['cl259_summary'], encoding='utf-8') as f:
        pf = json.load(f)['results']['per_fold']
    for sysv in systems:
        with open(cfg['cl259_per_window'][str(sysv)], newline='', encoding='utf-8') as f:
            rows = list(csv.DictReader(f))
        if [r['window_id'] for r in rows] != wids:
            raise RuntimeError('CL259 per-window file: window order')
        cols = rows[0].keys()
        need = ['total|' + c for c in REG_TOT] + ['act|' + c for c in REG_ACT]
        if any(c not in cols for c in need):
            raise RuntimeError('CL259 per-window file lacks a regression column')
        ref[sysv] = {'tot': {c: np.array([float(r['total|' + c]) for r in rows]) for c in REG_TOT},
                     'act': {c: np.array([int(r['act|' + c]) for r in rows], dtype=np.int64) for c in REG_ACT},
                     'per_fold': {nm: [x['chosen'] for x in pf[str(sysv)][nm]] for nm in OLD_FOLD_ARMS}}
    return ref


_G = None


def _p2(k):
    return pass2_window(_G, k)


def pass2_window(G, k):
    """Pass 2 of one replaceable window k (a pure function of the in-memory state G).
    Label-free part: priors p = lam * rhat (BASEB) and q = p - c_6, scores on the own menu O(k) and the prefix winners over the
    first 16 donors (cl290_core.menu_scores / pool_prefix_winners -> cl259_core.pick_dhat).
    Evaluation part (after the actions are fixed): realized gains relative to y_c under the target residuals res5."""
    YALL, KIND, s0_of, swr_of, lib = G['YALL'], G['KIND'], G['s0_of'], G['swr_of'], G['lib']
    pri_run, a_of, fold, ch = G['pri_run'], G['a_of'], G['fold'], G['chunk']
    N8 = len(K9.LAM8)
    pa_run = a_of[pri_run // N8]
    Y, kind = YALL[k], KIND[k]
    s0 = s0_of[k]
    sw = kind == C.A_REP
    ld = 0.0
    if not G['dry']:
        wi = int(G['widx'][k]); a0, M = int(G['row_off'][wi]), int(G['n_rows'][wi])
        Draw = C.gains(Y, s0, G['Ytruth'][k])
        ld = float(np.max(np.abs(Draw[sw] - G['labD'][a0:a0 + M])))
    g = int(fold[k])
    res5 = np.stack([G['R_of'][Z.model_key(a, g)][k] for a in range(N_FOLDS)])
    # ---- label-free: priors and scores
    base = np.stack([G['BASEB'][('F0', alpha)][a][k] for a, alpha in G['AB']])
    prip = K9.prior_stack(base, K9.LAM8)[pri_run]                                      # p = lam * rhat
    c6p = np.stack([G['c6'][int(a)][k] for a in pa_run])                               # c_6 of the prior's outer fold
    priq = prip - c6p                                                                  # q = p - c_6
    sp, jp = K0.menu_scores(Y, s0, sw, prip, ch)
    sq, jq = K0.menu_scores(Y, s0, sw, priq, ch)
    dl = lib[k]
    menus = [(YALL[d], s0_of[d], KIND[d] == C.A_REP) for d in dl]
    wp = K0.pool_prefix_winners(menus, prip, chunk=ch)
    wq = K0.pool_prefix_winners(menus, priq, chunk=ch)
    # ---- evaluation: realized gains relative to y_c (target residual res5)
    Rp = res5[pa_run]
    Dc = K0.realized_c(Y, s0, sw, res5)                                                # (5, m)
    swr = swr_of[k]
    own = {'s_p': sp, 'j_p': jp, 's_q': sq, 'j_q': jq, 'uc': Dc[pa_run, jp],
           'ua': K0.realized_ab(Rp, c6p, Y[swr[jp]] - Y[s0][None]),
           'ub': K0.realized_ab(Rp, c6p, Y[swr[jq]] - Y[s0][None])}
    Dd = [K0.realized_c(YALL[d], s0_of[d], KIND[d] == C.A_REP, res5) for d in dl]
    libw = []
    for K in K0.PREFIX_K:
        o = {}
        for typ, wn in (('p', wp), ('q', wq)):
            sc_, dpos, jj = wn[K]
            o['s_' + typ] = sc_
            o['j_' + typ] = jj
            o['d_' + typ] = np.where(dpos >= 0, np.array(dl + [-1], dtype=np.int64)[dpos], -1)
            if not dl:
                continue
            delta = np.empty((len(pri_run), 30, 2))
            ucv = np.empty(len(pri_run))
            for t in sorted(set(dpos.tolist())):
                m_ = dpos == t
                d = dl[t]
                delta[m_] = YALL[d][swr_of[d][jj[m_]]] - YALL[d][s0_of[d]][None]
                ucv[m_] = Dd[t][pa_run[m_], jj[m_]]
            o['u' + ('b' if typ == 'q' else 'a')] = K0.realized_ab(Rp, c6p, delta)
            if typ == 'p':
                o['uc'] = ucv
        libw.append(o)
    return k, own, libw, ld


def run(cfg, out_dir, log, timing=None):
    from cl131 import ledger as L
    from cl131 import scoring as SC
    from cl131 import cache_build as CB
    from cl131.common import tools_sha256
    started = time.strftime('%Y-%m-%d %H:%M:%S %z')
    t_start = time.time()
    if os.path.exists(out_dir):
        raise SystemExit('%s exists' % out_dir)
    if timing:
        PC, dev = load_dev_only(cfg)
        RP = lab = rep = None
        fchecks = {}
    else:
        PC, RP, dev, lab, rep, fchecks = R244.load_env(cfg)
    from cl162 import features_v1 as FV
    if tools_sha256() != cfg['tools_sha256']:
        raise RuntimeError('tools_sha256')
    for f, want in cfg['bound_code_sha256'].items():
        if R244.sha256_file(os.path.join(HERE, f)) != want:
            raise RuntimeError('bound code %s differs from the spec table' % f)
    dry = bool(cfg.get('dryrun')) or bool(timing)
    checks = {'inputs': fchecks, 'systems': {}, 'timing_mode': timing}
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
    donor = K9.first_donor(tier_p3, day, v0, wids, repl)
    pools = C.donor_pools([int(tier_p3[k]) for k in r_idx], [int(day[k]) for k in r_idx],
                          [1.0 + abs(float(v0[k])) for k in r_idx], [wids[k] for k in r_idx])
    lib = {}                                                         # dev index -> donors (dev indices), at most 16
    for j, k in enumerate(r_idx):
        lib[int(k)] = [int(r_idx[l]) for l in pools[j][:LIB_MAX]]
    k1_same = all((lib[int(k)][0] if lib[int(k)] else -1) == int(donor[k]) for k in r_idx)
    if not k1_same:
        raise RuntimeError('K = 1 donor differs from cl259_core.first_donor')
    B_w = np.array([sum(C.K * int(dev.L[d]) for d in lib[int(k)]) for k in r_idx], dtype=np.int64)
    O_w = np.array([C.K * int(dev.L[k]) for k in r_idx], dtype=np.int64)
    plen = np.array([len(lib[int(k)]) for k in r_idx], dtype=np.int64)
    counts = {'replaceable_windows': n_rep, 'K1_donor_equals_first_donor': k1_same,
              'pool_length_capped_16': {'min': int(plen.min()), 'max': int(plen.max()), 'mean': float(plen.mean()),
                                        'empty': int((plen == 0).sum()), 'lt4': int((plen < 4).sum()), 'lt16': int((plen < 16).sum())},
              'sum_B_w_swaps_16_donors': int(B_w.sum()), 'sum_O_w_swaps_own': int(O_w.sum()),
              'scores_per_system_400_priors': int(400 * (B_w.sum() + O_w.sum())),
              'scores_three_systems': int(3 * 400 * (B_w.sum() + O_w.sum()))}
    checks['counts'] = counts
    log('[cl290] counts %s' % json.dumps(counts))
    systems = [int(timing['system'])] if timing else list(PC.SYSTEMS)
    folds_run = [int(timing['outer_fold'])] if timing else list(range(N_FOLDS))
    refs = None if timing else read_refs(cfg, systems, wids)
    regression = {'reference': cfg.get('reference_label', 'CL259 real out'), 'systems': {}}

    AB = [(a, alpha) for a in range(N_FOLDS) for alpha in K9.ALPHAS]           # the 25 (outer fold, alpha) settings
    ab_pos = {x: j for j, x in enumerate(AB)}
    a_of = np.array([a for a, _ in AB], dtype=np.int64)
    NA, N8 = len(AB), len(K9.LAM8)
    set_run = [j for j, (a, _) in enumerate(AB) if a in folds_run]             # settings scored in pass 2
    pri_run = np.array([j * N8 + li for j in set_run for li in range(N8)], dtype=np.int64)

    out = {'systems': {}, 'average': {}, 'per_fold': {}}
    keep_sys = {}
    ydig = None
    for si, sysv in enumerate(systems):
        chk = {'seconds': {}}
        sd = [x for x in cfg['seeds'] if int(x['system']) == sysv][0]
        lrows = L._ledger_rows(sd['ledger'])
        if sorted(lrows) != wids:
            raise RuntimeError('ledger windows')
        # ================================================================ pass 1: truth + every shard (cl259_run.py)
        log('[cl290] %d pass 1' % sysv)
        truth = None
        if not dry:
            with open(sd['unlock'], encoding='utf-8') as f:
                truth = SC.H5Truth('dev', cfg['h5'], cfg['cache'], 'scoring', json.load(f))
        E = np.empty((n, 30, 2)); Y0 = np.empty((n, 30, 2)); S0S = np.empty((n, 15))
        YALL, KIND = {}, {}
        n_act_kept = 0
        n_get = 0
        hy = hashlib.sha256()
        t0 = time.time()
        for k, w in enumerate(wids):
            arrays, side = L.load_shard(sd['ledger'], lrows[w])
            kind = np.asarray(arrays['a_type']).astype(np.int64)
            s0 = int(np.flatnonzero(kind == C.A_S0)[0])
            yy, kk = C.top1_xy(arrays['traj'][s0:s0 + 1], arrays['probs'][s0:s0 + 1])
            Y0[k] = yy[0]
            S0S[k] = Q.s0_summary(arrays['traj'][s0], arrays['probs'][s0])
            Mk = np.asarray(arrays['traj'][s0])[:, :30, :2].astype(np.float64)
            k0 = int(kk[0])
            if not np.array_equal(yy[0], Mk[k0]):
                raise RuntimeError('%s: S0 Top-1 trajectory differs from native mode k0' % w)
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
                n_get += 1
                if not np.asarray(mask)[:30].astype(bool).all():
                    raise RuntimeError('scoring frames')
                y = np.asarray(gt, dtype=np.float64)[:30, :2]
            hy.update(np.ascontiguousarray(y).tobytes())
            E[k] = Y0[k] - y
            if (k + 1) % 500 == 0:
                rss_check('pass1', chk)
        gate = {'dryrun': True} if dry else truth.gate
        del truth
        if ydig is None:
            ydig = hy.hexdigest()
        elif hy.hexdigest() != ydig and not dry:
            raise RuntimeError('truth differs across systems')
        chk.update(truth_gate=gate, truth_get_calls=n_get, truth_identical_to_first=hy.hexdigest() == ydig,
                   actions_kept_in_memory=n_act_kept, kept_top1_gb=n_act_kept * 480 / 2.0 ** 30)
        chk['seconds']['pass1'] = round(time.time() - t0, 1)
        rss_check('after_pass1', chk)
        # ================================================================ etilde (C-med P10), residuals (cl259_run.py)
        t0 = time.time()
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
        # G_c^a: the baseline of every window under the model key of outer fold a ({a} for the outer windows -> Gc)
        Gca = {a: Q.corr_gain(E, np.stack([MED[Z.model_key(a, fold[k])][k] for k in range(n)])) for a in folds_run}
        # ---------------- baseline regression (CL259 column total|baseline; CL244 gain|C-med|P10 as in cl259_run.py)
        reg = {}
        regression['systems'][str(sysv)] = reg
        if not timing:
            if not dry:
                with open(cfg['cl244_per_window'][str(sysv)], newline='', encoding='utf-8') as f:
                    g244 = np.array([float(r['gain|C-med|P10']) for r in csv.DictReader(f)])
                reg['Gc_vs_CL244_gain|C-med|P10_bitwise'] = bool(np.array_equal(Gc, g244))
            reg['total|baseline'] = {'array_equal': bool(np.array_equal(Gc, refs[sysv]['tot']['baseline'])),
                                     'first_diff': K0.first_diff(Gc, refs[sysv]['tot']['baseline']),
                                     'equal_value_bit_pattern_differs': K0.bits_differ_equal_value(Gc, refs[sysv]['tot']['baseline'])}
            if not reg['total|baseline']['array_equal'] or (not dry and not reg['Gc_vs_CL244_gain|C-med|P10_bitwise']):
                raise RegressionStop(json.dumps(regression, sort_keys=True))
        # ================================================================ features, ridge fits, BASEB (F0) (cl259_run.py)
        Xb, dfeat = R245.features(cfg, dev, FV, CB, Nw, Lw, S0S)
        F0 = Xb['rep']
        X = {'F0': F0}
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
        BASEB = {}
        for fs in ('F0',):
            for alpha in K5.ALPHAS_B:
                BASEB[(fs, alpha)] = {a: np.zeros((n, 30, 2)) for a in range(N_FOLDS)}
            for a in range(N_FOLDS):
                tr = np.flatnonzero((fold != a) & repl); te = np.flatnonzero((fold == a) & repl)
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
        chk['seconds']['prior_resid_ridge_baseb'] = round(time.time() - t0, 1)
        # ================================================================ N6 (F0): old inner path (cl259_run.py), frozen c_6
        t0 = time.time()
        n6fit = {K: K9.n6_fit(R_of[K][elig[K]], pri10[K]['strata'][elig[K]]) for K in keys if len(K) <= 2}
        fcache = {}

        def fields(arm, fs, a, alpha):
            """Label-free per-window objects of N6 on the replaceable windows (order r_idx) - cl259_run.py N6 branch."""
            key = (arm, fs, a, alpha)
            if key not in fcache:
                rh = BASEB[(fs, alpha)][a][r_idx]
                V = np.zeros((n_rep, 30, 2)); mk = np.zeros(n_rep); has = np.zeros(n_rep, dtype=bool)
                for g_ in range(N_FOLDS):
                    K = Z.model_key(a, g_)
                    m = np.flatnonzero(fold[r_idx] == g_)
                    V[m], mk[m], has[m] = K9.n6_lookup(n6fit[K], pri10[K]['strata'][r_idx[m]])
                fcache[key] = {'V': V, 'mk': mk, 'has': has, 'ip': K9.n6_inner(rh, V)}
            return fcache[key]

        def corr(arm, fs, a, alpha, prm, sel_):
            F = fields(arm, fs, a, alpha)
            c, aip, ok = K9.n6_corr(F['ip'][sel_], F['V'][sel_], F['mk'][sel_], F['has'][sel_], prm['p'])
            return c, K9.gate_nan(aip, ok)
        grid_n6 = [{'p': kp} for kp in K9.KAPPAS]
        inc6 = np.zeros(n); act6 = np.zeros(n, dtype=bool); score6 = np.full(n, np.nan); sels6 = []
        c6 = {a: np.zeros((n, 30, 2)) for a in folds_run}              # gated c_6: inner-holdout windows {a, b}, outer {a}
        N6in = {}                                                      # per a: total on all windows (keep part used), act
        N6sel = {}
        for a in folds_run:
            keep = keep_of(a)
            tr = np.flatnonzero((fold != a) & repl); te = np.flatnonzero((fold == a) & repl)
            Rtr = np.stack([R_of[Z.model_key(a, fold[k])][k] for k in tr])
            ptr, pte = pos_r[tr], pos_r[te]
            cands = []
            for alpha in K9.ALPHAS:
                for prm in grid_n6:
                    c, sc = corr('N6', 'F0', a, alpha, prm, ptr)
                    for cd in Z.grid_candidates(PC, dev, sc, Q.corr_gain(Rtr, c), tr, keep):
                        cd['alpha'] = alpha
                        cd.update(prm)
                        cands.append(cd)
            ch = K9.select_step(cands, PC.SEL_TOL_MM)
            c, sc = corr('N6', 'F0', a, ch['alpha'], ch, pte)
            gi, ga = W.gated(Q.corr_gain(Rout[te], c), sc, ch['tau'])
            inc6[te], act6[te], score6[te] = gi, ga, sc
            c6[a][te] = np.where(ga[:, None, None], c, 0.0)
            sels6.append({'outer_fold': a, 'chosen': dict(ch)})
            N6sel[a] = ch
            # frozen N6 on the inner-holdout windows: same (alpha*, kappa*, numeric tau*), model keys {a, fold}
            ci, sci = corr('N6', 'F0', a, ch['alpha'], ch, ptr)
            gii, gai = W.gated(Q.corr_gain(Rtr, ci), sci, ch['tau'])
            c6[a][tr] = np.where(gai[:, None, None], ci, 0.0)
            tot_in = Gca[a].copy()
            tot_in[tr] = Gca[a][tr] + gii
            act_in = np.zeros(n, dtype=bool); act_in[tr] = gai
            N6in[a] = {'total': tot_in, 'act': act_in}
        TOT = {'baseline': Gc, 'N6|F0': Gc + inc6}
        ACT = {'N6|F0': act6}
        per_fold['N6|F0'] = sels6
        chk['seconds']['N6'] = round(time.time() - t0, 1)
        if not timing:
            for c_ in ('N6|F0',):
                reg['total|' + c_] = {'array_equal': bool(np.array_equal(TOT[c_], refs[sysv]['tot'][c_])),
                                      'first_diff': K0.first_diff(TOT[c_], refs[sysv]['tot'][c_]),
                                      'equal_value_bit_pattern_differs': K0.bits_differ_equal_value(TOT[c_], refs[sysv]['tot'][c_])}
                reg['act|' + c_] = {'array_equal': bool(np.array_equal(ACT[c_].astype(np.int64), refs[sysv]['act'][c_])),
                                    'first_diff': K0.first_diff(ACT[c_].astype(np.int64), refs[sysv]['act'][c_])}
                reg['per_fold|' + c_] = [K0.same_choice(R244.strip(per_fold[c_][a]['chosen']), refs[sysv]['per_fold'][c_][a])
                                         for a in range(N_FOLDS)]
            if not (reg['total|N6|F0']['array_equal'] and reg['act|N6|F0']['array_equal'] and all(reg['per_fold|N6|F0'])):
                raise RegressionStop(json.dumps(regression, sort_keys=True))
        rss_check('after_N6', chk)
        # ================================================================ pass 2: scores of O(w) and D_K(w) (memory only)
        log('[cl290] %d pass 2' % sysv)
        t0 = time.time()

        NK = len(K0.PREFIX_K)
        OWN = {nm: np.full((NA, N8, n), np.nan) for nm in ('s_p', 's_q', 'ua', 'ub', 'uc')}
        OWN.update({nm: np.full((NA, N8, n), -1, dtype=np.int64) for nm in ('j_p', 'j_q')})
        LIB = {nm: np.full((NK, NA, N8, n), np.nan) for nm in ('s_p', 's_q', 'ua', 'ub', 'uc')}
        LIB.update({nm: np.full((NK, NA, N8, n), -1, dtype=np.int64) for nm in ('j_p', 'j_q', 'd_p', 'd_q')})
        s0_of = {k: int(np.flatnonzero(KIND[k] == C.A_S0)[0]) for k in YALL}
        swr_of = {k: np.flatnonzero(KIND[k] == C.A_REP) for k in YALL}
        mx = {'label_D': 0.0}
        G2 = {'YALL': YALL, 'KIND': KIND, 's0_of': s0_of, 'swr_of': swr_of, 'lib': lib, 'BASEB': BASEB, 'AB': AB, 'c6': c6,
              'R_of': R_of, 'fold': fold, 'pri_run': pri_run, 'a_of': a_of, 'dry': dry, 'Ytruth': Ytruth,
              'labD': None if dry else lab['D'][si, 0], 'row_off': dev.row_off, 'n_rows': dev.n_rows, 'widx': dev.widx,
              'chunk': int(cfg.get('pick_dhat_chunk', 64))}
        ip_, il_ = pri_run // N8, pri_run % N8
        workers = int(cfg.get('pass2_workers', 1))
        chk['pass2_workers'] = workers
        chk['pick_dhat_chunk'] = G2['chunk']

        def store(res):
            k, own, libw, ld = res
            mx['label_D'] = max(mx['label_D'], ld)
            for nm, v_ in own.items():
                OWN[nm][ip_, il_, k] = v_
            for ki in range(NK):
                for nm, v_ in libw[ki].items():
                    LIB[nm][ki, ip_, il_, k] = v_
        ks = [int(k) for k in r_idx]
        if workers > 1:
            import multiprocessing as mp
            global _G
            _G = G2
            with mp.get_context('fork').Pool(workers) as pool:
                for cnt, res in enumerate(pool.imap(_p2, ks, chunksize=4)):
                    store(res)
                    if (cnt + 1) % 250 == 0:
                        log('[cl290]   pass 2 %d windows %.0f s' % (cnt + 1, time.time() - t0))
                        rss_check('pass2', chk)
            _G = None
            # pooled results = sequential results, bit for bit, on the first windows (both are the same pure function)
            nchk = int(cfg.get('pass2_pool_check_windows', 0))
            same = True
            for k in ks[:nchk]:
                kk, own, libw, ld = pass2_window(G2, k)
                same &= all(np.array_equal(v_, OWN[nm][ip_, il_, k], equal_nan=True) for nm, v_ in own.items())
                same &= all(np.array_equal(v_, LIB[nm][ki, ip_, il_, k], equal_nan=True) for ki in range(NK) for nm, v_ in libw[ki].items())
            chk['pass2_pool_vs_sequential_windows_checked'] = nchk
            chk['pass2_pool_vs_sequential_identical'] = bool(same)
            if not same:
                raise RuntimeError('pass 2: pooled results differ from the sequential computation')
        else:
            for cnt, k in enumerate(ks):
                store(pass2_window(G2, k))
                if (cnt + 1) % 250 == 0:
                    log('[cl290]   pass 2 %d windows %.0f s' % (cnt + 1, time.time() - t0))
                    rss_check('pass2', chk)
        chk['seconds']['pass2'] = round(time.time() - t0, 1)
        chk['max_abs_diff'] = mx
        rss_check('after_pass2', chk)
        if not dry and mx['label_D'] > TOL_LABEL_MM:
            raise RuntimeError('label reconciliation %r' % mx)
        if timing:
            t0 = time.time()
        # ================================================================ S and S_donor: old path (cl259_run.py s_arm)
        SS = {'S': (OWN['s_p'], OWN['j_p'], OWN['uc']), 'donor': (LIB['s_p'][0], LIB['j_p'][0], LIB['uc'][0])}

        def s_arm(keys_of_a, chooser):
            """keys_of_a(a) -> [(store name, alpha, lam index or None for a direction store, lam value)]."""
            act = np.zeros(n, dtype=bool); inc = np.zeros(n); prd = np.zeros(n); jch = np.full(n, -1, dtype=np.int64); sels = []
            for a in folds_run:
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
                o['_frozen'] = (alpha, li, ch['tau'])
                sels.append({'outer_fold': a, 'chosen': o})
            return act, inc, prd, jch, sels

        def lam_keys(store, lams):
            def f(a):
                return [(store, alpha, li, lam) for alpha in K9.ALPHAS for li, lam in enumerate(lams)]
            return f
        actS, incS, prdS, jS, selsS = s_arm(lam_keys('S', K9.LAM8), lambda cs: K5.select_joint3(cs, PC.SEL_TOL_MM))
        TOT['S|F0'] = Z.total_with_action(Gc, actS, incS); ACT['S|F0'] = actS
        actD, incD, prdD, jD, selsD = s_arm(lam_keys('donor', K9.LAM8), lambda cs: K9.select_s(cs, PC.SEL_TOL_MM))
        TOT['Sdonor|F0'] = Z.total_with_action(Gc, actD, incD); ACT['Sdonor|F0'] = actD
        per_fold['S|F0'] = selsS; per_fold['Sdonor|F0'] = selsD
        # ---- single use of mode c with the old arms' frozen (alpha, lam, numeric tau); fallback y_c (baseline)
        single = {}
        for nm, store, sels in (('R(D_1,c) = Sdonor|F0', ('lib', 0), selsD), ('R(O,c) = S|F0', ('own', None), selsS)):
            on = np.zeros(n, dtype=bool); u = np.full(n, np.nan)
            for x in sels:
                a = x['outer_fold']; alpha, li, tau = x['chosen']['_frozen']
                p_ = ab_pos[(a, alpha)]
                te = r_idx[fold[r_idx] == a]
                sc = (LIB['s_p'][0] if store[0] == 'lib' else OWN['s_p'])[p_, li]
                uu = (LIB['uc'][0] if store[0] == 'lib' else OWN['uc'])[p_, li]
                o_ = K0.stage_on(sc[te], tau)
                on[te] = o_; u[te] = uu[te]
            tot = K0.stage_total(Gc, on, Gc, u)
            ref_nm = nm.split(' = ')[1]
            single[nm] = {'total_array_equal': bool(np.array_equal(tot, TOT[ref_nm])), 'on_equal_act': bool(np.array_equal(on, ACT[ref_nm]))}
        if not timing:
            for c_ in ('S|F0', 'Sdonor|F0'):
                reg['total|' + c_] = {'array_equal': bool(np.array_equal(TOT[c_], refs[sysv]['tot'][c_])),
                                      'first_diff': K0.first_diff(TOT[c_], refs[sysv]['tot'][c_]),
                                      'equal_value_bit_pattern_differs': K0.bits_differ_equal_value(TOT[c_], refs[sysv]['tot'][c_])}
                reg['act|' + c_] = {'array_equal': bool(np.array_equal(ACT[c_].astype(np.int64), refs[sysv]['act'][c_])),
                                    'first_diff': K0.first_diff(ACT[c_].astype(np.int64), refs[sysv]['act'][c_])}
                reg['per_fold|' + c_] = [K0.same_choice(R244.strip(per_fold[c_][a]['chosen']), refs[sysv]['per_fold'][c_][a])
                                         for a in range(N_FOLDS)]
            reg['single_use_mode_c'] = single
            ok = all(reg[c_]['array_equal'] for c_ in reg if c_.startswith(('total|', 'act|')))
            ok = ok and all(all(reg[c_]) for c_ in reg if c_.startswith('per_fold|'))
            ok = ok and all(v_['total_array_equal'] and v_['on_equal_act'] for v_ in single.values())
            if not ok:
                raise RegressionStop(json.dumps(regression, sort_keys=True))
        # ================================================================ T1 / T2 machinery
        def cand_arrays(stage, mode, ki, p_, li):
            """(score (n,), realized u relative to y_c (n,), winner identity) of one setting."""
            S_ = LIB if stage == 'T1' else OWN
            typ = 'q' if mode == 'b' else 'p'
            if stage == 'T1':
                sc, jj, dd = S_['s_' + typ][ki, p_, li], S_['j_' + typ][ki, p_, li], S_['d_' + typ][ki, p_, li]
                u = S_['u' + mode][ki, p_, li]
            else:
                sc, jj = S_['s_' + typ][p_, li], S_['j_' + typ][p_, li]
                dd = None
                u = S_['u' + mode][p_, li]
            return sc, u, jj, dd

        def offsets(stage, mode, idx, jj, dd, a):
            """Prediction offsets from y_c on the windows idx where the stage is on: modes a, b -> -c_6 + delta; c -> delta."""
            o = np.empty((len(idx), 30, 2))
            for t, k in enumerate(idx):
                d = int(dd[k]) if stage == 'T1' else int(k)
                delta = YALL[d][swr_of[d][int(jj[k])]] - YALL[d][s0_of[d]]
                o[t] = delta if mode == 'c' else -c6[a][k] + delta
            return o

        def apply_stage(stage, theta, a, idx, G, fb, tau=None):
            """Stage on the windows idx (one outer fold a): on where the maximum score is finite and > tau (theta's tau
            unless tau is given); totals from fb (a dict with total, act_final, off) by copying, on windows replaced."""
            p_ = ab_pos[(a, theta['alpha'])]
            ki = K0.PREFIX_K.index(theta['K']) if stage == 'T1' else None
            li = K9.LAM8.index(theta['lam'])
            sc, u, jj, dd = cand_arrays(stage, theta['mode'], ki, p_, li)
            t_ = theta['tau'] if tau is None else tau
            on = np.zeros(n, dtype=bool); on[idx] = K0.stage_on(sc[idx], t_)
            res = {'total': K0.stage_total(fb['total'], on, G, u), 'on': on,
                   'act_final': fb['act_final'] | on, 'src': np.where(on, stage, fb['src']).astype(object),
                   'off': fb['off'].copy()}
            w_on = np.flatnonzero(on)
            if len(w_on):
                res['off'][w_on] = offsets(stage, theta['mode'], w_on, jj, dd, a)
            return res

        def stage_rows(stage, a, keep, tr, fb_total, Ks):
            rows = []
            for alpha in K9.ALPHAS:
                p_ = ab_pos[(a, alpha)]
                for li, lam in enumerate(K9.LAM8):
                    for mode in K0.MODES:
                        for K in Ks:
                            ki = K0.PREFIX_K.index(K) if stage == 'T1' else None
                            sc, u, _, _ = cand_arrays(stage, mode, ki, p_, li)
                            s_tr = sc[tr]
                            Uon = Gca[a][tr] + u[tr]
                            for c in Z.grid_candidates(PC, dev, s_tr, Uon - fb_total[tr], tr, keep):
                                on = np.zeros(n, dtype=bool); on[tr] = K0.stage_on(s_tr, c['tau'])
                                st = K0.stage_total(fb_total, on, Gca[a], u)
                                c['U_grid_candidates'] = c['U']
                                c['U'] = PC.agg3(dev, st, keep)['mean']
                                c.update(alpha=alpha, lam=lam, mode=mode)
                                if stage == 'T1':
                                    c['K'] = K
                                rows.append(c)
            return rows

        def fb_from_N6(a, idx_scope, outer):
            if outer:
                return {'total': TOT['N6|F0'], 'act_final': ACT['N6|F0'].copy(), 'src': np.where(ACT['N6|F0'], 'N6', '-').astype(object),
                        'off': -c6_out}
            return {'total': N6in[a]['total'], 'act_final': N6in[a]['act'].copy(),
                    'src': np.where(N6in[a]['act'], 'N6', '-').astype(object), 'off': -c6[a]}
        c6_out = np.zeros((n, 30, 2))
        for a in folds_run:
            te = np.flatnonzero((fold == a) & repl)
            c6_out[te] = c6[a][te]

        def same_policy(x, y_):
            return {'total': bool(np.array_equal(x['total'], y_['total'])), 'act_final': bool(np.array_equal(x['act_final'], y_['act_final'])),
                    'pred_offsets': bool(np.array_equal(x['off'], y_['off'])), 'stage_on_all_false': not bool(x['on'].any())}
        nest = {}
        # ---- T1 all off (tau = +inf) = N6, inner (per a) and outer
        any_theta = {'alpha': K9.ALPHAS[0], 'lam': K9.LAM8[0], 'mode': 'a', 'K': K0.PREFIX_K[-1]}
        nest['T1_all_off_equals_N6'] = {}
        for a in folds_run:
            tr = np.flatnonzero((fold != a) & repl); te = np.flatnonzero((fold == a) & repl)
            fin = fb_from_N6(a, tr, False)
            xin = apply_stage('T1', any_theta, a, tr, Gca[a], fin, tau=math.inf)
            fo = fb_from_N6(a, te, True)
            xo = apply_stage('T1', any_theta, a, te, Gc, fo, tau=math.inf)
            nest['T1_all_off_equals_N6']['a%d' % a] = {'inner': same_policy(xin, dict(fin, on=xin['on'])),
                                                        'outer': same_policy(xo, dict(fo, on=xo['on']))}
        # ---- actual T1 (theta1 per a by T1's own inner total), then T2 all off = T1
        T1sel, T1in, T1Ksel = {}, {}, {}
        t_sel = time.time()
        rows_by_a = {}
        for a in folds_run:
            keep = keep_of(a)
            tr = np.flatnonzero((fold != a) & repl)
            rows = stage_rows('T1', a, keep, tr, N6in[a]['total'], K0.PREFIX_K)
            rows_by_a[a] = rows
            rss_check('T1_selection_a%d' % a, chk)
            th = K0.select_stage(rows, PC.SEL_TOL_MM, use_K=True)
            T1sel[a] = th
            T1in[a] = apply_stage('T1', th, a, tr, Gca[a], fb_from_N6(a, tr, False))
            for K in K0.PREFIX_K:
                T1Ksel[(a, K)] = K0.select_stage([c for c in rows if c['K'] == K], PC.SEL_TOL_MM, use_K=True)
        del rows_by_a
        chk['seconds']['T1_selection'] = round(time.time() - t_sel, 1)
        T1out = {'total': TOT['N6|F0'].copy(), 'act_final': ACT['N6|F0'].copy(), 'src': np.where(ACT['N6|F0'], 'N6', '-').astype(object),
                 'off': -c6_out, 'on': np.zeros(n, dtype=bool)}
        for a in folds_run:
            te = np.flatnonzero((fold == a) & repl)
            x = apply_stage('T1', T1sel[a], a, te, Gc, T1out)
            T1out = dict(x, on=T1out['on'] | x['on'])
        nest['T2_all_off_equals_selected_T1'] = {}
        for a in folds_run:
            tr = np.flatnonzero((fold != a) & repl); te = np.flatnonzero((fold == a) & repl)
            any2 = {'alpha': K9.ALPHAS[0], 'lam': K9.LAM8[0], 'mode': 'a'}
            fin = dict(T1in[a])
            xin = apply_stage('T2', any2, a, tr, Gca[a], fin, tau=math.inf)
            xo = apply_stage('T2', any2, a, te, Gc, T1out, tau=math.inf)
            nest['T2_all_off_equals_selected_T1']['a%d' % a] = {'inner': same_policy(xin, dict(fin, on=xin['on'])),
                                                                 'outer': same_policy(xo, dict(T1out, on=xo['on']))}
        reg['nesting'] = nest
        nest_ok = all(all(v2.values()) for grp in nest.values() for v1 in grp.values() for v2 in v1.values())
        if not nest_ok:
            raise RegressionStop(json.dumps(regression, sort_keys=True))
        if not timing:
            reg['all_passed'] = True
            log('[cl290] %d regression and nesting checks passed' % sysv)
        # ================================================================ T2 (theta2 per a by T2's own inner total)
        T2sel = {}
        t_sel = time.time()
        for a in folds_run:
            keep = keep_of(a)
            tr = np.flatnonzero((fold != a) & repl)
            rows = stage_rows('T2', a, keep, tr, T1in[a]['total'], (None,))
            T2sel[a] = K0.select_stage(rows, PC.SEL_TOL_MM, use_K=False)
        chk['seconds']['T2_selection'] = round(time.time() - t_sel, 1)
        if timing:
            chk['seconds']['S_Sdonor_checks_T1_T2_selection'] = round(time.time() - t0, 1)
            checks['systems'][str(sysv)] = chk
            break
        T2out = dict(T1out, on=np.zeros(n, dtype=bool))
        for a in folds_run:
            te = np.flatnonzero((fold == a) & repl)
            x = apply_stage('T2', T2sel[a], a, te, Gc, T2out)
            T2out = dict(x, on=T2out['on'] | x['on'])
        TOT['T1'] = T1out['total']; TOT['T2'] = T2out['total']
        ACT['T1|library_on'] = T1out['on']; ACT['T2|own_on'] = T2out['on']
        ACT['T1|final_acts'] = T1out['act_final']; ACT['T2|final_acts'] = T2out['act_final']
        for K in K0.PREFIX_K:
            xk = {'total': TOT['N6|F0'].copy(), 'act_final': ACT['N6|F0'].copy(), 'src': np.where(ACT['N6|F0'], 'N6', '-').astype(object),
                  'off': -c6_out, 'on': np.zeros(n, dtype=bool)}
            for a in folds_run:
                te = np.flatnonzero((fold == a) & repl)
                x = apply_stage('T1', T1Ksel[(a, K)], a, te, Gc, xk)
                xk = dict(x, on=xk['on'] | x['on'])
            TOT['T1[%d]' % K] = xk['total']; ACT['T1[%d]|library_on' % K] = xk['on']
        # ================================================================ M1, M2 (outer only, no tuning)
        incM1 = np.zeros(n); actM1 = np.zeros(n, dtype=bool)
        incM2 = np.zeros(n); actM2 = np.zeros(n, dtype=bool); n_m1_g0 = 0; n_m2_nodonor = 0
        for a in folds_run:
            ch = N6sel[a]
            te = np.flatnonzero((fold == a) & repl)
            pte = pos_r[te]
            F = fields('N6', 'F0', a, ch['alpha'])
            rh = BASEB[('F0', ch['alpha'])][a][te]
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
            rhd[hasd] = BASEB[('F0', ch['alpha'])][a][dte[hasd]]
            ip2 = K9.n6_inner(rhd, F['V'][pte])
            c2, aip2, ok2 = K9.n6_corr(ip2, F['V'][pte], F['mk'][pte], F['has'][pte] & hasd, ch['p'])
            gi2, ga2 = W.gated(Q.corr_gain(Rout[te], c2), K9.gate_nan(aip2, ok2), ch['tau'])
            incM2[te], actM2[te] = gi2, ga2
        TOT['M1'] = Gc + incM1; ACT['M1'] = actM1
        TOT['M2'] = Gc + incM2; ACT['M2'] = actM2
        chk['M1_acted_with_g_rhat_0_kept_c6'] = n_m1_g0
        chk['M2_windows_without_donor'] = n_m2_nodonor
        del fcache
        # ---------------- per-fold choices
        def clean(th):
            return {k_: v_ for k_, v_ in th.items() if not k_.startswith('_')}
        per_fold['T1'] = [{'outer_fold': a, 'chosen': clean(T1sel[a])} for a in folds_run]
        per_fold['T2'] = [{'outer_fold': a, 'chosen': clean(T2sel[a])} for a in folds_run]
        for K in K0.PREFIX_K:
            per_fold['T1[%d]' % K] = [{'outer_fold': a, 'chosen': clean(T1Ksel[(a, K)])} for a in folds_run]
        for c_ in ('S|F0', 'Sdonor|F0'):
            for x in per_fold[c_]:
                x['chosen'] = clean(x['chosen'])
        # ---------------- per-window scalars (totals and switches only)
        PW = {'fold': fold.astype(np.int64), 'replaceable': repl.astype(np.int64)}
        for nm in TOT:
            PW['total|' + nm] = TOT[nm]
        for nm in ACT:
            PW['act|' + nm] = ACT[nm].astype(np.int64)
        # ---------------- paired differences, rates
        pairs = {'E2: T1 - N6': R244.paired(rep, TOT['T1'], TOT['N6|F0']),
                 'T2 - T1': R244.paired(rep, TOT['T2'], TOT['T1']),
                 'T2 - N6': R244.paired(rep, TOT['T2'], TOT['N6|F0']),
                 'T2 - S': R244.paired(rep, TOT['T2'], TOT['S|F0']),
                 'S - T1': R244.paired(rep, TOT['S|F0'], TOT['T1']),
                 'T1 - S_donor': R244.paired(rep, TOT['T1'], TOT['Sdonor|F0']),
                 'T1[16] - T1[4]': R244.paired(rep, TOT['T1[16]'], TOT['T1[4]']),
                 'N6 - M1': R244.paired(rep, TOT['N6|F0'], TOT['M1']),
                 'N6 - M2': R244.paired(rep, TOT['N6|F0'], TOT['M2'])}
        for nm in TOT:
            if nm != 'baseline':
                pairs['inc: %s - C-med(P10)' % nm] = R244.paired(rep, TOT[nm], Gc)
        rates = {nm: rep.mean_q(ACT[nm].astype(float), band=False) for nm in
                 ('N6|F0', 'T1|library_on', 'T2|own_on', 'T1|final_acts', 'T2|final_acts', 'T1[1]|library_on', 'T1[4]|library_on',
                  'T1[16]|library_on', 'M1', 'M2', 'S|F0', 'Sdonor|F0')}
        out['systems'][str(sysv)] = {'pairs': pairs, 'rates_day_equal_all_windows': rates}
        out['per_fold'][str(sysv)] = per_fold
        chk['seconds']['total_system'] = round(time.time() - t_start, 1)
        checks['systems'][str(sysv)] = chk
        keep_sys[sysv] = {'PW': PW}
        del E, Ytruth, R_of, Rout, BASEB, fits, YALL, KIND, OWN, LIB, SS, MED
    if timing:
        os.makedirs(out_dir)
        checks['wall_seconds'] = round(time.time() - t_start, 1)
        with open(os.path.join(out_dir, 'TIMING.json'), 'w', encoding='utf-8') as f:
            json.dump(R244.strip(checks), f, indent=1, sort_keys=True)
        return 0
    # ==================================================================== three-system quantities and readings
    S = list(PC.SYSTEMS)
    delta = rep.delta
    avg = R253.avg_tree(rep, [out['systems'][str(s)] for s in S])
    out['average'] = avg
    out['counts'] = counts
    pa = avg['pairs']

    def inc_avg(nm):
        return pa['inc: %s - C-med(P10)' % nm]['1_U']['value']
    v_t1, v_n6 = inc_avg('T1'), inc_avg('N6|F0')
    control = 'T1' if v_t1 > v_n6 else 'N6'
    e1_name = 'T2 - T1' if control == 'T1' else 'T2 - N6'

    def ends_of(tree):
        p_ = tree['pairs']
        return {'E1': R253.endpoint(p_[e1_name]['1_U'], delta), 'E2': R253.endpoint(p_['E2: T1 - N6']['1_U'], delta)}
    ends = ends_of(avg)
    k16 = int(sum(1 for s in S for x in out['per_fold'][str(s)]['T1'] if x['chosen']['K'] == 16))
    d164 = pa['T1[16] - T1[4]']['1_U']['value']
    flags = {'theta1_K16_folds': k16, 'theta1_K16_folds_ge_8': bool(k16 >= 8),
             'T1[16]-T1[4]_point': d164, 'T1[16]-T1[4]_gt_0.5': bool(d164 > 0.5)}
    flags['library_flag'] = bool(flags['theta1_K16_folds_ge_8'] or flags['T1[16]-T1[4]_gt_0.5'])
    st1 = ends['E1']['state']
    read_state = ('yi' if (flags['library_flag'] and st1 == 'jia') else st1)
    e2hi = ends['E2']['high']
    e2_neg = None if e2hi is None else bool(e2hi < 0)
    e2lo = ends['E2']['low']

    def band(name):
        v, lo, hi = R253.bval(pa[name]['1_U'])
        return {'value': v, 'low': lo, 'high': hi}
    m1 = band('N6 - M1')
    m1['reading'] = None if m1['low'] is None else ('layer_axis_direction_better' if m1['low'] > 0 else
                                                     ('full_direction_better' if m1['high'] < 0 else 'not_separated'))
    m2 = band('inc: M2 - C-med(P10)')
    n6m2 = band('N6 - M2')
    m2['reading'] = None if m2['low'] is None else (
        'N6_partly_layer_correction_Cmed_weak' if m2['low'] > 0 else
        ('N6_needs_own_features' if (m2['high'] >= 0 and n6m2['low'] is not None and n6m2['low'] > 0) else 'neither'))
    out['readings'] = {
        'delta_mm': delta, 'E1_control': control, 'E1_pair': e1_name,
        'control_choice_points': {'inc_T1': v_t1, 'inc_N6': v_n6, 'rule': 'T1 only if strictly larger; exact tie -> N6'},
        'endpoints_three_system_average': ends,
        'endpoints_per_system_descriptive': {str(s): ends_of(out['systems'][str(s)]) for s in S},
        'library_flags': flags,
        'E1_original_state': st1, 'E1_state_as_read': read_state, 'E1_upper_bound': flags['library_flag'],
        'E2_band_entirely_below_0': e2_neg, 'E1_no_magnitude_conclusion': e2_neg,
        'holdout_default': {'N6': True, 'one_forward_arm_T1': None if e2lo is None else bool(e2lo > 0),
                            'T2': None if read_state is None else bool(read_state in ('jia', 'yi', 'wu'))},
        'M1': m1, 'M2_minus_Cmed': m2, 'N6_minus_M2': n6m2}
    regression['all_systems_passed'] = True
    checks['section3_regression'] = regression
    # ---------------- outputs
    os.makedirs(out_dir)
    m_ = {'started': started, 'finished': time.strftime('%Y-%m-%d %H:%M:%S %z'), 'numpy': np.__version__,
          'script_sha256': {f: R244.sha256_file(os.path.join(HERE, f)) for f in ('cl290_run.py', 'cl290_core.py') + BOUND},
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
    for nm in ('run', 'timing'):
        r = sub.add_parser(nm)
        r.add_argument('--config', required=True)
        r.add_argument('--out', required=True)
        if nm == 'timing':
            r.add_argument('--system', type=int, required=True)
            r.add_argument('--outer-fold', type=int, required=True)
    a = ap.parse_args(argv)
    with open(a.config, encoding='utf-8') as f:
        cfg = json.load(f)
    lg = lambda s: print(s, file=sys.stderr, flush=True)  # noqa: E731
    timing = {'system': a.system, 'outer_fold': a.outer_fold} if a.cmd == 'timing' else None
    try:
        return run(cfg, a.out, lg, timing)
    except RegressionStop as e:
        # section-3 checks failed: stop, write only the comparison (locations; no new quantity)
        os.makedirs(a.out)
        with open(os.path.join(a.out, 'REGRESSION_FAILED.json'), 'w', encoding='utf-8') as f:
            f.write(str(e))
        lg('[cl290] STOP: regression / nesting check failed')
        return 4
    except ResourceStop as e:
        lg('[cl290] STOP: %s' % e)
        return 5


if __name__ == '__main__':
    sys.exit(main())
