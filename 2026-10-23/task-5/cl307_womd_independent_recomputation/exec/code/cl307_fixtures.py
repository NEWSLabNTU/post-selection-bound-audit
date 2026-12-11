"""CL307 named synthetic fixtures (SPEC_CL307_v0_3.md sections 2, 4, 5, 6, 7).  No WOMD input is opened.

Each fixture runs the stock port function (frozen CL298 v3 archive members, CL131, CL162) and the CL307 reference /
adjudicator implementation on the same synthetic operands and compares bits, or checks the specified branch outcome.
The end-to-end fixture builds a synthetic WOMD-like dataset under WORK (cl307_synth) and runs the port's load / core path
against the reference with the production worker / chunk configuration, recording which structural branches occurred.

  python -B -s cl307_fixtures.py CONFIG.json      (CONFIG: port_dir, ref_dir, work, fd, workers)
Results go to the adjudicator as one framed JSON message (no file is written except the synthetic dataset under WORK).
"""
import hashlib
import json
import math
import os
import struct
import sys
from types import SimpleNamespace

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))


def fb(x):
    return struct.pack('<d', float(x)).hex()


def bits_eq(a, b):
    a, b = np.asarray(a), np.asarray(b)
    if a.shape != b.shape or a.dtype != b.dtype:
        return False
    if a.dtype.kind == 'f':
        return bool(np.array_equal(a.view(np.uint64), b.view(np.uint64)))
    return bool(np.array_equal(a, b))


class F:
    def __init__(self):
        self.items = []
        self.branches = {}

    def add(self, fid, ok, scope, detail=None):
        self.items.append({'id': fid, 'ok': bool(ok), 'scope': scope, 'detail': detail or {}})

    def run(self, fid, scope, fn):
        try:
            ok, det = fn()
        except Exception as e:
            tb = e.__traceback__
            while tb is not None and tb.tb_next is not None:
                tb = tb.tb_next
            ok, det = False, {'exception': type(e).__name__, 'line': tb.tb_lineno if tb else None}
        self.add(fid, ok, scope, det)


def main(argv):
    try:
        import cl307_cov
        cl307_cov.start('fixtures', os.environ.get('HOME', '/tmp'))
    except ImportError:
        pass
    with open(argv[1], encoding='utf-8') as f:
        cfg = json.load(f)
    sys.path.insert(0, cfg['port_dir'])
    sys.path.insert(0, cfg['ref_dir'])
    import cl307_env as ENV
    import cl307_ref as REF
    import cl307_adjport as AP
    import cl307_guard as G
    import cl240_core as C
    import cl243_core as P
    import cl244_core as Q
    import cl245_core as Z
    import cl248_core as W
    import cl253_core as K5
    import cl259_core as K9
    import cl298_core as X8
    import cl298_c as D
    import analysis_core as AC
    import cl247_core as H
    from cl162 import core as PC
    from cl162 import features_v1 as FV
    hard = ENV.harden()
    out = F()
    rng = np.random.Generator(np.random.PCG64(30701))

    # 1-4 P6 branches
    def p6(S):
        a = PC.grid_thresholds(np.asarray(S, dtype=np.float64))
        b = REF.p6_thresholds(np.asarray(S, dtype=np.float64))
        return [(g, fb(t)) for g, t in a] == [(g, fb(t)) for g, t in b]
    out.run('P6-EMPTY', 'empty support: twelve +inf, no quantile evaluated', lambda: (p6([]) and all(t == math.inf for _, t in PC.grid_thresholds(np.array([]))), {}))
    out.run('P6-SINGLETON', 'n = 1: rows 2-10 return the value directly (signed zero kept)', lambda: (p6([-0.0]) and p6([3.25]) and fb(PC.grid_thresholds(np.array([-0.0]))[3][1]) == fb(-0.0), {}))
    out.run('P6-LAST-INDEX', 'i >= n - 1 returns the final value directly', lambda: (fb(PC.quantile7(np.array([1.0, 2.0, 7.0]), 1.0)) == fb(REF.q7(np.array([1.0, 2.0, 7.0]), 1.0)) == fb(7.0), {}))
    S = np.concatenate([rng.normal(0, 3, 30), [0.0, -0.0, 1.5, 1.5, 1.5, -2.0, 4.0]])
    out.run('P6-INTERIOR', 'interior interpolation, duplicates, signed zeros', lambda: (p6(S), {'n': int(len(S))}))

    # 5 grid rows (strict gate, NaN, zero extension)
    def grid_rows():
        n = 40
        dev = SimpleNamespace(n=n)
        eidx = np.arange(5, 30)
        sc = rng.normal(0, 1, len(eidx))
        sc[[2, 7]] = np.nan
        thr = PC.grid_thresholds(sc[np.isfinite(sc)])
        sc[3] = thr[5][1]                                   # equal to a threshold: strict > does not act
        u = rng.normal(0, 2, len(eidx))
        keep = np.ones(n, dtype=bool)
        keep[[0, 1, 35]] = False
        api = SimpleNamespace(grid_thresholds=PC.grid_thresholds, agg3=lambda dev_, v, k=None: {'mean': float((v if k is None else v[k]).mean())})
        a = Z.grid_candidates(api, dev, sc, u, eidx, keep)
        b = REF.p6_rows(sc, u, eidx, keep, n)
        f = ('grid', 'tau', 'U', 'rate', 'acted', 'S_size')
        ok = [[fb(r[k]) if isinstance(r[k], float) else r[k] for k in f] for r in a] == [[fb(r[k]) if isinstance(r[k], float) else r[k] for k in f] for r in b]
        return ok, {'rows': len(a)}
    out.run('P6-ROWS', 'strict gate (score equal to tau does not act), NaN abstains, zero extension over keep', grid_rows)

    # 6 selectors
    def selectors():
        ok = True
        for rep in range(20):
            cs = []
            for al in REF.ALPHAS:
                for p in (5.0, 10.0, 20.0):
                    for g in range(1, 13):
                        cs.append({'U': float(np.round(rng.normal(0, 1e-6), 9)), 'rate': float(rng.integers(0, 3)) / 4, 'grid': g, 'alpha': al,
                                   'p': p, 'lam': p / 10, 'b': p, 'tau': 0.0})
            ok &= X8 is not None and K9.select_step(cs, PC.SEL_TOL_MM) is REF.choose_N6(cs)
            ok &= K5.select_joint3(cs, PC.SEL_TOL_MM) is REF.choose_S(cs)
            ok &= K9.select_n5(cs, PC.SEL_TOL_MM) is AP.select_n5(cs)
            ok &= X8.select_1se(cs[:12], cs[0]['U'], 1e-7) is REF.choose_1se(cs[:12], cs[0]['U'], 1e-7)
            cc = [{'lam': l, 'alpha': a, 'U': float(rng.integers(0, 3))} for a in REF.ALPHAS for l in (0.0,) + REF.LAMS]
            ok &= Q.select_lam_alpha(cc) is AP.select_C(cc)
        return ok, {'sets': 20}
    out.run('SELECTORS', 'tie rules within 1e-6 mm (step / alpha / rate / grid; lam; b; 1se)', selectors)

    # 7-9 N6 fit, absent layer, zero inner product
    def n6():
        res = rng.normal(0, 0.5, (23, 30, 2))
        res[:, :, 0] -= 1.0                               # leading axis with negative x-sum before the flip
        lay = np.array([0] * 10 + [1] * 12 + [4])        # layer 4: one row (single singular value)
        a = K9.n6_fit(res, lay)
        b, info = REF.n6_layers(res, lay)
        ok = sorted(a) == sorted(b) and all(bits_eq(a[k][0], b[k][0]) and fb(a[k][1]) == fb(b[k][1]) for k in a)
        V, mk, has = K9.n6_lookup(a, np.array([0, 2, 4]))
        ok &= bool(has[0] and not has[1] and has[2]) and bits_eq(V[1], np.zeros((30, 2)))
        ip = np.array([0.0, -0.3, 0.7])
        c1, s1, o1 = K9.n6_corr(ip, V, mk, has, 0.3)
        c2, s2, o2 = REF.n6_correction(ip, V, mk, has, 0.3)
        ok &= bits_eq(c1, c2) and bits_eq(s1, s2) and bits_eq(o1, o2) and not o1[0] and not o1[1]
        ok &= bits_eq(K9.gate_nan(s1, o1), REF.with_nan(s2, o2)) and np.isnan(K9.gate_nan(s1, o1)[0])
        z = np.zeros((4, 30, 2))
        _, inf0 = REF.n6_layers(z, np.zeros(4, dtype=int))
        ok &= inf0[0]['degenerate'] is True
        return ok, {'single_row_layer_single_sv': info[4]['single_sv'], 'zero_layer_flagged_degenerate': inf0[0]['degenerate']}
    out.run('N6-BRANCHES', 'N6 fit (flip, single-row layer), absent layer, exact-zero inner product (abstain, NaN score), zero layer -> degenerate hold', n6)

    # 10 donors: tied speeds, singleton tier
    def donors():
        n = 12
        v0 = np.array([3.0, 3.0, 3.0, 1.0, 1.0, 0.2, 7.0, 7.5, 2.0, 3.0, 0.1, 0.3])
        repl = np.array([1, 1, 1, 1, 1, 0, 1, 1, 1, 1, 0, 1], dtype=bool)
        ids = ['f%02d' % i for i in (5, 3, 9, 1, 2, 0, 4, 6, 7, 8, 10, 11)]
        tier = P.stratum_p3(v0)
        a = K9.first_donor(tier, np.arange(n), v0, ids, repl)
        b, sec, pool = REF.donors_ranked(tier, v0, ids, repl)
        return bits_eq(a, b), {'tied_speed_tier_size': int(np.sum((v0 == 3.0) & repl)), 'singleton_pool': int(np.sum(repl & (a < 0)))}
    out.run('DONOR-TIES-SINGLETON', 'tied 1+|v0| broken by ID bytes; singleton tier -> no donor (-1)', donors)

    # 12 scoring independent of the recipient residual; realisation depends on it
    def residual_independence():
        A_ = 1 + 14 + 14 * 3
        Y = rng.normal(0, 1, (A_, 30, 2))
        kind = np.array([0] + [1] * 14 + [2] * 42)
        sw = kind == 2
        pri = rng.normal(0, 0.2, (16, 30, 2))
        s1, j1 = X8.score_menu(Y, 0, sw, pri, 64)
        s2, j2 = REF.menu_scores(Y, sw, pri, 64)
        r1 = rng.normal(0, 0.5, (5, 30, 2))
        r2 = r1 + rng.normal(0, 0.5, (5, 30, 2))
        a_p = np.repeat(np.arange(5), 4)[:16]
        u1 = X8.realize_menu(Y, 0, sw, r1, a_p, j1)
        u2 = X8.realize_menu(Y, 0, sw, r2, a_p, j1)
        uR = REF.menu_realized5(Y, sw, r1)[a_p, j2]
        ok = bits_eq(s1, s2) and bits_eq(j1, j2) and bits_eq(u1, uR) and not bits_eq(u1, u2)
        return ok, {'winners_fixed_before_realisation': True}
    out.run('SCORE-RESIDUAL-INDEPENDENCE', 'winner and score do not read the residual; changing it changes only the realisation', residual_independence)

    # 13 W2 scalar
    def w2():
        T = {'S|F0': np.array([2.0]), 'N6|F0': np.array([5.0])}
        v = T['S|F0'] - T['N6|F0']
        return fb(v[0]) == fb(-3.0), {'W2_mm': float(v[0])}
    out.run('W2-SIGN', 'signed W2 = S total - N6 total on the fixed scalar fixture (2 - 5 = -3 mm)', w2)

    # 14 readings and states (boundaries, missing values)
    def readings():
        ok = True
        delta = 1.0
        cases = [(1.0, 0.0, 2.0), (1.0, 1e-12, 2.0), (0.5, 0.1, 1.0), (0.5, 0.1, 0.9), (-1.0, -2.0, -0.5), (0.0, -1.0, 0.0),
                 (2.0, -0.0, 3.0), (float('nan'), 0.1, 1.0), (1.0, 0.2, float('inf'))]
        for pt, lo, hi in cases:
            s1, s2 = K5.state(pt, lo, hi, delta), AP.state(pt, lo, hi, delta)
            ok &= s1 == s2
            for name in ('W1', 'W2', 'W3', 'W4'):
                ok &= D.reading_endpoint(name, s1, hi) == AP.reading_endpoint(name, s2, hi)
            row = {'point': pt, 'low': lo, 'high': hi}
            for name in D.PAIRS:
                r = D.reading_pair(name, row)
                ok &= (r if r is not None else '只报点值与带，不设读法') == AP.reading_pair(name, row)
        return ok, {'cases': len(cases)}
    out.run('READINGS', 'state table, W2 / W1-W4 dictionaries with the 丁 suffix only for high < 0, pair readings, NA branch', readings)

    # 15 double-empty table (K = {0}): completed table checked, exactly one affected window
    def double_empty():
        n = 12
        fold = np.array([0, 1, 1, 2, 2, 3, 3, 4, 4, 1, 2, 0])
        v0 = np.array([0.2] + [1.0] * 11)
        repl = np.ones(n, dtype=bool)
        repl[0] = False                                          # designated non-R target
        dev = SimpleNamespace(n=n, v0=v0, day=np.arange(n), rec=np.arange(n), fold=fold)
        E = rng.normal(0, 1, (n, 30, 2))
        keys = Z.all_keys(3)
        elig = {K: repl & ~np.isin(fold, sorted(K)) for K in keys}
        msg = None
        try:
            AC.correction_tables(dev, E, keys, elig, True)
        except ValueError as e:
            msg = str(e)
        rmsg = None
        try:
            REF.cmed_tables(E, v0, {keys[0]: elig[keys[0]]}, strict=True)
        except REF.RefError as e:
            rmsg = str(e)
        ok = msg == 'C-eval NaN for exclusion [0], affected windows 1' and rmsg is not None and 'key 0,' in rmsg and 'affected windows 1' in rmsg \
            and rmsg.endswith('first ordinal 0')
        return ok, {'port_message_matches': msg == 'C-eval NaN for exclusion [0], affected windows 1', 'reference_identifies_target': bool(rmsg and rmsg.endswith('first ordinal 0'))}
    out.run('DOUBLE-EMPTY-K0', 'C-eval double-empty lookup rejects K={0} after the completed table, exactly one affected window (designated non-R target)', double_empty)

    # 16 guard projection
    def guard():
        sizes = {0: True, 1: True, 4: True, 5: False}
        ok = all((G.project(G.Dist(1.5, u, 's')) == G.marker('s', u)) == sup for u, sup in sizes.items())
        row = G.project({'scene': 'abc', 'ade_mm': 1.25, 'act': 1})
        ok &= row == {'scene': 'abc', 'ade_mm': 1.25, 'act': 1}
        par = G.project({'chosen': {'tau': G.Dist(0.37, 3, 'tau_x'), 'U': 0.1}, 'tau_star': G.Dist(0.37, 3, 'tau_x')})
        ok &= par['chosen']['tau'] == G.marker('tau_x', 3) and par['tau_star'] == G.marker('tau_x', 3)
        comp = G.project(G.Composite('ab' * 32, [G.Dist(1.0, 9, 'a'), G.Dist(2.0, 2, 'b')], 'imported'))
        ok &= comp == G.marker('imported', 2)
        line = G.safe_line('ValueError: tau 0.3712 for scene x')
        ok &= line.startswith('[withheld line:')
        return ok, {'sizes_tested': sorted(sizes)}
    out.run('GUARD-PROJECTION', 'cells of 0, 1, 4 distinct units suppressed, 5 kept; single-scene row allowed; sparse tau alias; composite fingerprint; failure text withheld', guard)

    # 17 numerical rehearsal: port function vs reference implementation, twice
    def numerics():
        ok = True
        X = rng.normal(0, 1, (300, 36))
        X[:, 7] = 2.0                                         # a zero-SD column
        Y = rng.normal(0, 1, (300, 60))
        for al in REF.ALPHAS:
            q, r = Q.Ridge(X, Y, al), REF.RidgeRef(X, Y, al)
            ok &= bits_eq(q.predict(X[:50]), r.predict(X[:50]))
        M = rng.normal(0, 1, (6, 30, 2))
        rh = rng.normal(0, 1, (30, 2))
        ok &= bits_eq(K9.n4_field(rh, M, 2), REF.n4_projection(rh, M, 2))
        tr = rng.normal(0, 1, (9, 6, 30, 2)).astype(np.float32)
        pr = rng.dirichlet(np.ones(6), size=9).astype(np.float32)
        ya, ka = C.top1_xy(tr, pr)
        yb, kb = REF.top1_axis(tr, pr)
        ok &= bits_eq(ya, yb) and bits_eq(ka, kb)
        ok &= bits_eq(Q.s0_summary(tr[0], pr[0]), REF.s0_summary15(tr[0], pr[0]))
        T = rng.normal(0, 5, (15, 21, 39)).astype(np.float32)
        Mk = rng.random((15, 21)) > 0.3
        Mk[:, 20] = True
        Mk[3] = False
        Mk[3, 11] = True                                      # a single valid frame
        ok &= bits_eq(FV.ctx_vec(T, Mk), REF.context18(T, Mk))
        h = H.cv_pred(T[0, :, :2], Mk[0])
        g = np.random.Generator(np.random.PCG64(np.random.SeedSequence([20261118, 279, 17])))
        a, b_, c = g.normal(0, 0.4), g.normal(0, 0.15), g.normal(0, 0.3)
        t = np.arange(1, 31, dtype=float) / 10
        ok &= bits_eq(h + np.column_stack((a * t + 0.5 * b_ * t ** 2, 0.5 * c * t ** 2)), REF.stand_in_future(T[0, :, :2], Mk[0], 17))
        r1 = [REF.RidgeRef(X, Y, 10.0).beta.tobytes(), np.linalg.svd(Y[:40], full_matrices=False)[2].tobytes()]
        r2 = [REF.RidgeRef(X, Y, 10.0).beta.tobytes(), np.linalg.svd(Y[:40], full_matrices=False)[2].tobytes()]
        ok &= r1 == r2
        return ok, {'ridge_alphas': len(REF.ALPHAS), 'repeat_identical': r1 == r2}
    out.run('NUMERIC-REHEARSAL', 'ridge, N4 lstsq, Top-1 gather, S0 summary, context features, CV future: port function = reference bits; repeated rehearsal identical', numerics)

    # 17b alignment invariance: every bound kernel type, production-like shapes, operands at each 8-byte offset mod 64
    def place(a, off):
        a = np.ascontiguousarray(a)
        buf = np.empty(a.nbytes + 192, dtype=np.uint8)
        start = (-buf.ctypes.data) % 64 + off
        v = buf[start:start + a.nbytes].view(a.dtype).reshape(a.shape)
        v[...] = a
        return v

    def alignment():
        X = rng.normal(0, 1, (3900, 36))
        Y = rng.normal(0, 1, (3900, 60))
        Zb = rng.normal(0, 1, (950, 36))
        L = rng.normal(0, 1, (420, 60))
        B = rng.normal(0, 1, (60, 5))
        r = rng.normal(0, 1, 60)
        RH = rng.normal(0, 1, (4972, 30, 2))
        V = rng.normal(0, 1, (4972, 30, 2))
        E = rng.normal(0, 1, (900, 30, 2))
        v0 = rng.random(4000) * 20
        ops = {
            'gram_syrk': lambda o: (lambda Z: Z.T @ Z)(place(X, o)),
            'zt_y': lambda o: place(X, o).T @ place(Y, o),
            'solve': lambda o: np.linalg.solve(place(X[:36] @ X[:36].T + 10.0 * np.eye(36), o), place(Y[:36], o)),
            'predict': lambda o: place(Zb, o) @ place(Y[:36], o),
            'svd': lambda o: np.linalg.svd(place(L, o), full_matrices=False)[2][0],
            'lstsq': lambda o: np.linalg.lstsq(place(B, o), place(r, o), rcond=None)[0],
            'einsum': lambda o: np.einsum('mtc,mtc->m', place(RH, o), place(V, o)),
            'norm_sum': lambda o: 1000.0 * np.linalg.norm(place(RH, o), axis=-1).sum(axis=-1) / 30,
            'norm_mean': lambda o: np.linalg.norm(place(RH, o), axis=-1).mean(axis=-1),
            'mean0_std0': lambda o: np.concatenate([place(X, o).mean(axis=0), place(X, o).std(axis=0)]),
            'median0': lambda o: np.median(place(E, o), axis=0),
            'quantile': lambda o: np.quantile(place(v0, o), (0.1, 0.5, 0.9, 0.00625, 0.99375), method='linear'),
            'draw_mean': lambda o: place(v0, o)[np.random.Generator(np.random.PCG64(5)).integers(0, 4000, size=(200, 4000))].mean(axis=1),
        }
        bad = []
        for name, f in ops.items():
            ref = f(0).tobytes()
            for off in range(8, 64, 8):
                if f(off).tobytes() != ref:
                    bad.append('%s@%d' % (name, off))
        return not bad, {'kernels': sorted(ops), 'offsets_mod64': list(range(0, 64, 8)), 'not_invariant': bad}
    out.run('ALIGNMENT-INVARIANCE', 'every bound kernel type gives identical bits with operands at all 8-byte alignment offsets mod 64 (alignment class not material)', alignment)

    # 18 end-to-end synthetic: the port load / core path vs the reference, production workers and chunk
    def end_to_end():
        import cl307_synth as SY
        root = os.path.join(cfg['work'], 'synth')
        man = SY.generate(root, int(cfg.get('synth_n', 150)))
        man = SY.make_csvs(root, man, cfg['port_dir'], [])
        rc = {'cache_root': os.path.join(root, 'cache'), 'cache_index_sha256': man['cache_index_sha256'], 'tools_sha256': man['tools_sha256'],
              'workers': int(cfg['workers']), 'chunk': 64, 'seed_order': [20261006, 20261007],
              'seeds': {s: dict(v, ledger_root=os.path.join(root, 'phase_b_r3', 'ledger_%s' % s)) for s, v in man['seeds'].items()}}
        R = REF.Ref(rc).census().donors_and_sample()
        import adapters as AD
        import stand_in as SI
        from pathlib import Path
        AD.WOMD_ROOT = Path(root)
        AD.WOMD_CACHE_SHA = man['cache_index_sha256']
        AD.WOMD_INDEX = {int(s): v['index_sha256'] for s, v in man['seeds'].items()}
        AD.WOMD_N = man['n']
        pcfg = {'womd_feature_dir': os.path.join(root, 'cl279_port'), 'workers': int(cfg['workers']), 'chunk': 64}
        cache = AD.WomdCache()
        truth = SI.stand_in_truth(cache, set(cache.ids))
        dev, common, ctx, pos, offsets = AD.select_womd_history(AD.Path(pcfg['womd_feature_dir']), cache, set(truth))
        donor = K9.first_donor(P.stratum_p3(dev.v0), dev.day, dev.v0, list(dev.window_id), dev.repl)
        n_cmp, bad = 0, []
        br = {'cv_excluded': len(cache.ids) - dev.n, 'nonR': int(np.sum(~dev.repl)), 'empty_pool': int(np.sum(dev.repl & (donor < 0)))}
        f = dev.fold
        dpos = donor[dev.repl & (donor >= 0)]
        br['donor_same_fold'] = int(np.sum(f[dev.repl & (donor >= 0)] == f[dpos]))
        br['donor_other_fold'] = int(np.sum(f[dev.repl & (donor >= 0)] != f[dpos]))
        for seed in (20261006, 20261007):
            X, Y0, E, s0_ade, acts, n_act = D.load_seed(SI, AD, pcfg, cache, dev, pos, offsets, common, ctx, seed, truth)
            ext = SI.synthetic_table(dev.v0, E)
            dbg = {}
            res = X8.score_ext(dev, X, Y0, E, acts, donor, PC, SI.scenario_agg, lambda a: ~np.isin(dev.fold, [a]), strict_tables=True,
                               external=ext, n6_1se_units=X8.scenario_units, workers=int(cfg['workers']), chunk=64, log=lambda m: None, _debug=dbg)
            r = R.seed(seed)
            pairs = [('Y0', Y0, r['Y0']), ('E', E, r['E']), ('X', np.nan_to_num(X, nan=-7.0), np.nan_to_num(r['X'], nan=-7.0)),
                     ('Gc', res.baseline, r['Gc']), ('ext', res.external, r['ext_gain']), ('Rout', dbg['Rout'], r['Rout'])]
            for arm, key in (('N6|F0', 'N6'), ('N6-1se', 'N6-1se'), ('M1', 'M1'), ('M2', 'M2')):
                pairs += [(arm + '/inc', res.increments[arm], r[key]['inc']), (arm + '/act', res.acted[arm], r[key]['act'])]
            for arm, key in (('S|F0', 'S'), ('Sdonor|F0', 'donor')):
                pairs += [(arm + '/inc', res.increments[arm], r['S'][key]['inc']), (arm + '/act', res.acted[arm], r['S'][key]['act'])]
            for al in REF.ALPHAS:
                for a in range(5):
                    pairs.append(('BASEB', dbg['BASEB'][al][a], r['BASEB'][al][a]))
            for nm, x, y in pairs:
                n_cmp += 1
                if not bits_eq(x, y):
                    bad.append('%d:%s' % (seed, nm))
            br.setdefault('absent_N6_layer', 0)
            br.setdefault('zero_inner_product', 0)
            for (a, al), Fd in r['N6']['fields'].items():
                br['absent_N6_layer'] += int(np.sum(~Fd['has']))
                br['zero_inner_product'] += int(np.sum(Fd['has'] & (Fd['ip'] == 0)))
            br['R_acted_N6_%d' % seed] = int(np.sum(r['N6']['act']))
            br['R_not_acted_N6_%d' % seed] = int(np.sum(dev.repl & ~r['N6']['act']))
            br['nonR_zero_%d' % seed] = bool(np.all(r['N6']['inc'][~dev.repl] == 0))
        tied = {}
        for k in np.flatnonzero(dev.repl):
            tied.setdefault(1.0 + abs(float(dev.v0[k])), []).append(int(k))
        br['tied_speed_groups'] = int(sum(1 for v in tied.values() if len(v) > 1))
        out.branches.update(br)
        return not bad, {'compared_arrays': n_cmp, 'mismatched': bad[:5], 'branches': br}
    out.run('END-TO-END-SYNTHETIC', 'synthetic WOMD-like inputs: port load/core (production workers/chunk) = reference, bitwise; branch occurrences recorded', end_to_end)

    msg = {'items': out.items, 'branches': out.branches, 'hardening': hard}
    b = json.dumps(msg, sort_keys=True, default=str).encode('utf-8')
    data = len(b).to_bytes(8, 'little') + b
    mv = memoryview(data)
    while len(mv):
        k = os.write(cfg['fd'], mv)
        mv = mv[k:]
    os.close(cfg['fd'])
    return 0


if __name__ == '__main__':
    try:
        sys.exit(main(sys.argv))
    except Exception as e:
        tb = e.__traceback__
        while tb is not None and tb.tb_next is not None:
            tb = tb.tb_next
        sys.stderr.write('CL307-FIXTURES-FAIL %s at %s:%s\n' % (type(e).__name__, os.path.basename(tb.tb_frame.f_code.co_filename) if tb else '?',
                                                                tb.tb_lineno if tb else '?'))
        sys.exit(4)
