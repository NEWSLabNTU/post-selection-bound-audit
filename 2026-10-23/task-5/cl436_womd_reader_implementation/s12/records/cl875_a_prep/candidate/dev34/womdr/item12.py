"""Item 12 per seed: 12a placebo ratios (rows 163-178) and 12b profiles (rows 179-208), in seed RAM.

12a (A:318-322; CL240 PLACEBO_TRUTH_SPEC; CL253 section 5): frozen arithmetic reused unchanged -
cl240_core.gains / window_hw / rot / scaled_donor_fields / donor_pools / ade_mm, cl253_core.hnat_placebo, cl247_core
native_gains. Registered change (logged): the donor draw uses the WOMD stream PCG64(SeedSequence([20261118, 12,
seed_index, u])) with u the lexical superset ordinal (A:321; spec line 75) - cl253_core.donor_draw hard-codes the nuPlan
prefix, so the same call `rng.integers(0, len(pool), size=20)` is made here on the WOMD generator; one 20-donor sequence
serves both menus.
12b (A:324-327; CL247 section 3; ProfileCore:44-52,74-105): signed longitudinal error e_x = prediction_x - truth_x at
output index 9/19/29 in the anchor-heading frame, Top-1, y_mix (cl247_core.y_mix), CV (cl247_core.cv_pred); P3 tiers
(cl240_core.speed_tier) and P3 x a0 (cl247_core.a0_est / a0_tier). <= 4 distinct scenes: count only.
"""
import math

import numpy as np

from . import draws as DR
from . import inputs as IN
from .writers import addendum_cell
from .common import SEED_INDEX, Stop, donor_sequence_sha256

MENUS = ('swap', 'native')
PLACEBOS = ('donor', 'sign', 'rot')
T_IDX = (9, 19, 29)
P3_NAME = ('static', 'mid', 'high')
A0_NAME = ('dec', 'flat', 'acc')

FROZEN_CORE_TOUCHES = [
    ('cl253_core.py', 'donor_draw', 'WOMD stream tuple [20261118,12,seed_index,u] with lexical u; same integers call',
     'spec line 75; A:321'),
]


class Item12Hook:
    name = 'item12'

    def prepare(self, seed, cfg, cache, metas):
        hist = IN.load_table_csv(cfg['history'], 'history features')
        t12 = IN.Cl429Tables(cfg['cl429']).table_12b(seed)
        for src in ('top1_e', 'mix_e', 'cv_e', 'u'):
            if src not in t12:
                raise Stop('table_12b', 'source missing')
        return {'hist': hist, 't12': t12}

    def run(self, ctx):
        import cl240_core as C
        import cl247_core as N7
        import cl253_core as K5
        seed, final, scenes, truth, cfg = ctx['seed'], ctx['final'], ctx['scenes'], ctx['truth'], ctx['cfg']
        ex = ctx['extra'][self.name]
        hist = {r['scenario_id']: r for r in ex['hist']}
        n = len(final)
        v0 = np.array([float(hist[w]['v0']) for w in final])
        ledger = IN.Ledger(dict(cfg['ledgers'][str(seed)], cache_index_sha256=cfg['cache']['index_sha256']),
                           ctx['cache'], seed)
        Y0s, E, M6s, K0s, probs0, Ys, kinds = [], [], [], [], [], [], []
        for w in final:
            arrays, _ = ledger.load(w)
            Y, kk = C.top1_xy(arrays['traj'], arrays['probs'])
            Ys.append(Y)
            kinds.append(np.asarray(arrays['a_type']).astype(np.int64))
            Y0s.append(Y[0])
            M6s.append(np.asarray(arrays['traj'][0])[:, :30, :2].astype(np.float64))
            K0s.append(int(kk[0]))
            probs0.append(np.asarray(arrays['probs'][0], dtype=np.float64))
            E.append(Y[0] - truth[w])
        E = np.stack(E)
        Y0 = np.stack(Y0s)
        L = np.array([scenes[w]['L'] for w in final])
        # ---------------------------------------------------------------- 12a
        J0 = np.array([float(C.ade_mm(Y0[i], Y0[i] - E[i])) for i in range(n)])
        tiers = [C.speed_tier(x) for x in v0]
        pools = C.donor_pools(tiers, list(range(n)), J0, list(final))
        true_h = {'swap': np.zeros(n), 'native': np.zeros(n)}
        pl = {(m, p): np.full(n, np.nan) for m in MENUS for p in PLACEBOS}
        lex = ctx['mapping']['lexical']
        sidx = SEED_INDEX[seed]
        try:                                   # recorded for the projection-sign hook; in RAM only; never stops item 12
            drawn = [np.zeros(0, dtype=np.int64) for _ in range(n)]
        except Exception:
            drawn = None
        for i, w in enumerate(final):
            y = truth[w]
            Y, kind, s0 = Ys[i], kinds[i], 0
            true_h['swap'][i] = C.window_hw(C.gains(Y, s0, y), kind, int(L[i]))[0]
            true_h['native'][i] = float(np.maximum(0.0, N7.native_gains(M6s[i], K0s[i], y).max()))
            e = E[i]
            pl[('swap', 'sign')][i] = C.window_hw(C.gains(Y, s0, Y0[i] + e), kind, int(L[i]))[0]
            hr = C.window_hw(C.gains(Y, s0, np.stack([Y0[i] - C.rot(e, 1), Y0[i] - C.rot(e, 3)])), kind, int(L[i]))[0]
            pl[('swap', 'rot')][i] = float(np.mean(hr))
            pl[('native', 'sign')][i] = K5.hnat_placebo(M6s[i], K0s[i], -e)
            pl[('native', 'rot')][i] = float(np.mean(K5.hnat_placebo(M6s[i], K0s[i], np.stack([C.rot(e, 1), C.rot(e, 3)]))))
            if len(pools[i]):
                rng = np.random.Generator(np.random.PCG64(np.random.SeedSequence([20261118, 12, sidx, int(lex[w])])))
                dons = pools[i][rng.integers(0, len(pools[i]), size=C.R_DONOR)]
                if drawn is not None:
                    try:
                        drawn[i] = np.array(dons, dtype=np.int64, copy=True)
                    except Exception:
                        drawn = None
                ep = C.scaled_donor_fields(E[dons], J0[i])
                Dd = C.gains(Y, s0, Y0[i][None] - ep)
                pl[('swap', 'donor')][i] = float(np.mean(C.window_hw(Dd, kind, int(L[i]))[0]))
                pl[('native', 'donor')][i] = float(np.mean(K5.hnat_placebo(M6s[i], K0s[i], ep)))
        try:
            ctx['item12_donors'] = None if drawn is None else {'indices': drawn,
                                                               'sha256': donor_sequence_sha256(final, drawn)}
        except Exception:
            ctx['item12_donors'] = None
        D, M = ctx['D'], ctx['M']
        R = M.shape[0]
        out12a, comp_rows = {}, []
        for m in MENUS:
            for p in PLACEBOS:
                num, den = pl[(m, p)], true_h[m]
                nd = int(np.isfinite(num).sum())
                pt_num = math.fsum(num[np.isfinite(num)].tolist()) / nd if nd else None
                pt_den = math.fsum(den.tolist()) / n
                point = (pt_num / pt_den) if (pt_num is not None and pt_den != 0) else None
                rd, (sn, cn, sd, cd) = DR.ratio_of_means_draws(D, num, den, R)
                band, bad = DR.strict_band(rd, 'A95')
                out12a['%s|%s' % (m, p)] = addendum_cell({'point': point, 'A95': band, 'undefined_draws': bad,
                                                          'numerator_support': nd, 'denominator_support': n,
                                                          'empty_pool': int(n - nd) if p == 'donor' else 0}, min(nd, n))
                key = '12a|%s|%s|seed%d' % (m, p, seed)
                if min(nd, n) <= 4:                                  # small cell: identity and counts only
                    comp_rows.append((key, 'point', None, nd, None, None, n, None, 0, 'suppressed_small_cell'))
                    continue
                comp_rows.append((key, 'point', math.fsum(num[np.isfinite(num)].tolist()), nd, pt_num,
                                  math.fsum(den.tolist()), n, pt_den, int(point is not None), ''))
                for b in range(R):
                    ok = cn[b] > 0 and sd[b] != 0 and np.isfinite(rd[b])
                    comp_rows.append((key, b, sn[b], int(cn[b]), sn[b] / cn[b] if cn[b] else None, sd[b], int(cd[b]),
                                      sd[b] / cd[b] if cd[b] else None, int(ok), '' if ok else 'undefined'))
        # ---------------------------------------------------------------- 12b
        cache = ctx['cache']
        preds = {'top1': [], 'mix': [], 'cv': []}
        a0c = np.full(n, -1)
        for i, w in enumerate(final):
            _, ca = cache.load(cache.pos[w])
            hx, hm = ca['s0_obj_trajs'][0, :, :2], ca['s0_obj_trajs_mask'][0]
            preds['top1'].append(Y0[i])
            preds['mix'].append(N7.y_mix(M6s[i], probs0[i]))
            cvp = N7.cv_pred(hx, hm)
            preds['cv'].append(cvp if cvp is not None else np.full((30, 2), np.nan))
            a0c[i] = N7.a0_tier(N7.a0_est(hx[:, 0], hm))
        y = np.stack([truth[w] for w in final])
        p3 = np.array(tiers)
        cells = [('P3=%s' % P3_NAME[t], p3 == t) for t in range(3)]
        cells += [('P3=%s|a0=%s' % (P3_NAME[t], A0_NAME[a]), (p3 == t) & (a0c == a)) for t in range(3) for a in range(3)]
        prof_rows = []
        evalE = None
        for pname, arr in preds.items():
            P = np.stack(arr)
            for ti in T_IDX:
                ex_ = P[:, ti, 0] - y[:, ti, 0]
                for cname, mem in cells:
                    v = np.where(mem & np.isfinite(ex_), ex_, np.nan)
                    units = int(np.isfinite(v).sum())
                    base = ('eval', pname, cname, 't%d' % (ti + 1))
                    if units <= 4:
                        prof_rows.append(base + ('n', units, 1))
                        continue
                    dm, _, _ = DR.mean_draws(D, v, R)
                    band, bad = DR.strict_band(dm, 'A95')
                    mean = math.fsum(v[np.isfinite(v)].tolist()) / units
                    prof_rows += [base + ('n', units, 0), base + ('mean', mean, 0),
                                  base + ('median', float(np.median(v[np.isfinite(v)])), 0),
                                  base + ('A95_low', band[0] if band else None, 0),
                                  base + ('A95_high', band[1] if band else None, 0)]
                    if pname == 'top1' and ti == 29 and cname == 'P3=high':
                        evalE = {'mean': mean, 'n': units, 'A95': band}
                if pname == 'top1' and ti == 29 and evalE is None:
                    hm_ = np.isfinite(ex_) & (p3 == 2)
                    evalE = {'mean': None, 'n': int(hm_.sum()), 'A95': None}
        t12 = ex['t12']
        for src in ('top1_e', 'mix_e', 'cv_e', 'u'):
            for cname, _ in cells:
                for tk in ('t10', 't20', 't30'):
                    leaf = (t12.get(src) or {}).get(cname, {}).get(tk)
                    if leaf is None:
                        raise Stop('table_12b', 'cell missing')
                    units = int(leaf['n'])
                    base = ('train', src, cname, tk)
                    if units <= 4:
                        prof_rows.append(base + ('n', units, 1))
                        continue
                    prof_rows.append(base + ('n', units, 0))
                    for st in ('mean', 'median', 'hsm'):
                        if st in leaf:
                            prof_rows.append(base + (st, leaf[st], 0))
        tleaf = t12['top1_e']['P3=high']['t30']
        T = {'mean': None if int(tleaf['n']) <= 4 else float(tleaf['mean']), 'n': int(tleaf['n'])}
        E_ = {'mean': evalE['mean'] if evalE['n'] > 4 else None, 'n': int(evalE['n'])}   # handoff: E, T, counts only
        W_ = ctx['W']
        W_.csv('seed/%d/PROFILE_AGGREGATES.csv' % seed, ['side', 'predictor', 'cell', 'time', 'stat', 'value',
                                                        'suppressed_small_cell'], prof_rows, 'GLK')
        ctx.setdefault('ratio_components', []).extend(comp_rows)
        ctx['aggregates']['item12'] = {'12a': out12a, 'bias_direction': {'E': E_, 'T': T},
                                       'training_records': int(t12['n_records']),
                                       'a0_unavailable': int(np.sum(a0c < 0)), 'cv_unavailable_12b':
                                           int(sum(1 for p in preds['cv'] if not np.isfinite(p).all()))}
