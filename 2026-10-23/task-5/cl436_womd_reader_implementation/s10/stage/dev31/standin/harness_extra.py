"""Wider independent comparisons for the CL436 stand-in harness, grouped by comparison class (added before final freeze).

Independent arithmetic from standin.ref_core / ref_step1a on the synthetic cohort; production outputs are read from the
base run directory only as the objects under test. Nothing here imports a production (womdr) module.
"""
import csv
import json
import math
import os

import numpy as np

from standin import ref_core as RC
from standin import ref_step1a as RS

SEEDS = (20261006, 20261007, 20261008)
TOL = 1e-9
AMPS = (0.1, 0.3, 1.0, 3.0)


def rd_json(p):
    with open(p, encoding='utf-8') as f:
        return json.load(f)


def close(a, b, tol=TOL):
    if a is None or b is None:
        return a is None and b is None
    return abs(float(a) - float(b)) <= tol                    # absolute (supplement 02 finding 18)


def matched_prob(effect, selected, side, ranks):
    """Own matched pair probability: each selected object paired with the unselected object of nearest rank (ties:
    smaller rank); 'out' compares in the reverse direction."""
    e = np.asarray(effect, dtype=float)
    pos, neg = np.flatnonzero(selected), np.flatnonzero(~np.asarray(selected))
    if not len(pos) or not len(neg):
        return None
    d = []
    for p in pos:
        q = sorted(neg, key=lambda x: (abs(ranks[x] - ranks[p]), ranks[x]))[0]
        d.append(e[p] - e[q])
    d = np.array(d)
    if side == 'out':
        d = -d
    return float(np.mean((d > 0) + .5 * (d == 0)))


def extra_checks(cfg, run):
    out = {'Fit/Annotations': {}, 'Noise': {}, 'Placebo/Profile': {}, 'Draws': {}, 'Census/Forecasts': {}}
    co = RC.Cohort(cfg)
    _, final = co.eligibility()
    n = len(final)
    hist = {r['scenario_id']: r for r in RC.rd_csv(cfg['history'][0])}
    tier = {w: (0 if float(hist[w]['v0']) < 0.5 else (1 if float(hist[w]['v0']) < 5.0 else 2)) for w in final}
    rd = rd_json(os.path.join(run, 'joint', 'READINGS.json'))
    rep = np.array([co.meta[w]['L_w'] >= 1 for w in final])
    hcuts = np.quantile(np.array([o['history_valid_frames'] for w in final
                                  for o in list(co.stage0[w]['context']) + list(co.stage0[w]['outside'])], dtype=float),
                        [1 / 3, 2 / 3])
    for s in SEEDS:
        agg = rd_json(os.path.join(run, 'seed', str(s), 'SEED_AGGREGATES.json'))
        st = agg['items_1_8']
        fit = {k: [] for k in ('interaction_rms', 'row_only_rmse', 'col_only_rmse')}
        al, lab, H = {}, {}, []
        pw = {k: [] for k in ('E', 'H', 'Hdel', 'Hcomb', 'W')}
        for k, w in enumerate(final):
            m = co.meta[w]
            L, no = m['L_w'], m['n_occ']
            z = co.ledger(s, w)
            J, _ = RC.score_actions(z['traj'], z['probs'], co.truth[w][1])
            H.append(RS.H_of(z, J))
            Dz = J[0] - J
            sw, de = z['a_type'] == 2, z['a_type'] == 1
            pmax = lambda v: max(0.0, float(v.max())) if len(v) else 0.0
            pw['E'].append(float(J[0]))
            pw['H'].append(pmax(Dz[sw]))
            pw['W'].append(pmax(-Dz[sw]))
            pw['Hdel'].append(pmax(Dz[de]) if L >= 1 else 0.0)
            pw['Hcomb'].append(pmax(Dz[sw | de]) if L >= 1 else 0.0)
            Dg = (J[0] - J[1 + no:]).reshape(14, L) if L else None
            dels = J[0] - J[1:1 + no]
            if L >= 2:
                mu = float(Dg.mean())
                rm, cm = Dg.mean(axis=1), Dg.mean(axis=0)
                sse = float(((Dg - (rm[:, None] + cm[None, :] - mu)) ** 2).sum())
                fit['interaction_rms'].append(math.sqrt(sse / Dg.size))
                fit['row_only_rmse'].append(math.sqrt(float(np.mean((Dg - rm[:, None]) ** 2))))
                fit['col_only_rmse'].append(math.sqrt(float(np.mean((Dg - cm[None, :]) ** 2))))
                if w in co.ann:
                    f = RC.add_fit(Dg)
                    prng = np.random.Generator(np.random.PCG64(np.random.SeedSequence([20261114, 1973, k])))
                    best = tuple(map(int, np.unravel_index(int(np.argmax(Dg)), Dg.shape))) if Dg.max() > 0 else None

                    def put(key, v):
                        if v is not None:
                            lab.setdefault(key, []).append(v)
                    for side, objs, eff in (('in', co.stage0[w]['outside'], f['beta']),
                                            ('out', co.stage0[w]['context'], f['alpha'])):
                        sel = np.array([o['track_id'] in co.ann[w] for o in objs])
                        ranks = np.array([o['rank'] for o in objs], dtype=float)
                        hv = np.array([o['history_valid_frames'] for o in objs], dtype=float)
                        pre = 'label_%s_' % side
                        put(pre + 'selected_rate', float(sel.mean()))
                        main = RC.pair_prob(eff, sel, side)
                        put(pre + 'main', main)
                        put(pre + 'distance', RC.pair_prob(-ranks, sel, side))
                        put(pre + 'absolute', RC.pair_prob(eff, sel, 'in', absolute=True))
                        put(pre + 'matched', matched_prob(eff, sel, side, ranks))
                        put(pre + 'distance_matched', matched_prob(-ranks, sel, side, ranks))
                        put(pre + 'absolute_matched', matched_prob(np.abs(eff), sel, 'in', ranks))
                        for typ in ('VEHICLE', 'PEDESTRIAN', 'CYCLIST'):
                            sub = np.array([o['object_type'] == typ for o in objs])
                            put(pre + 'type_' + typ, RC.pair_prob(np.asarray(eff)[sub], sel[sub], side))
                        for j, sub in enumerate((hv < hcuts[0], (hv >= hcuts[0]) & (hv < hcuts[1]), hv >= hcuts[1])):
                            put(pre + 'history_%d' % (j + 1), RC.pair_prob(np.asarray(eff)[sub], sel[sub], side))
                        if main is not None:
                            put(pre + 'permutation', float(np.mean([RC.pair_prob(eff, prng.permutation(sel), side)
                                                                    for _ in range(200)])))
                        base = float(sel.mean()) if side == 'in' else float((~sel).mean())
                        if best is not None:
                            ep = best[1] if side == 'in' else best[0]
                            hit = float(sel[ep]) if side == 'in' else float(not sel[ep])
                            put(pre + 'swap_endpoint_hit', hit)
                            put(pre + 'swap_hit_difference', hit - base)
                        ep = 0 if side == 'in' else len(objs) - 1
                        hit = float(sel[ep]) if side == 'in' else float(not sel[ep])
                        put(pre + 'distance_endpoint_hit', hit)
                        put(pre + 'distance_endpoint_difference', hit - base)
                        if side == 'out' and len(dels) and dels.max() > 0:
                            i = int(np.argmax(dels))
                            put(pre + 'deletion_endpoint_hit', float(not sel[i]))
                            put(pre + 'deletion_hit_difference', float(not sel[i]) - base)
            if L >= 32 and no:
                u = RC.u_alignment(Dg, k)
                raw = [float(dels.max()), u['raw_U1'], u['raw_U32'], u['raw_Uall']]
                ab = [max(0.0, raw[0]), u['abstain_U1'], u['abstain_U32'], max(0.0, raw[3])]
                for suf, vals in (('raw', raw), ('abstain', ab)):
                    for key, v in zip(('D', 'U1', 'U32', 'Uall'), vals):
                        al.setdefault('alignment_%s_%s' % (suf, key), []).append(v)
                    for j, key in enumerate(('U1_minus_D', 'U32_minus_U1', 'Uall_minus_U32')):
                        al.setdefault('alignment_%s_%s' % (suf, key), []).append(vals[j + 1] - vals[j])
        # rows 018-024 on the shared 2,000-row prefix (CL197 frozen reducer family), own arithmetic
        Mp = np.random.Generator(np.random.PCG64(20261115)).integers(0, n, size=(2000, n))
        cnt = np.array([np.bincount(r, minlength=n) for r in Mp], dtype=float)
        dr = out['Draws']
        V = {k: np.array(v) for k, v in pw.items()}
        bm = {k: cnt @ v / n for k, v in V.items()}
        for key, num in (('H_over_E', 'H'), ('Hcomb_over_E', 'Hcomb')):
            ratio = bm[num] / bm['E']
            dr['%s_%d' % (key, s)] = close(V[num].mean() / V['E'].mean(), st[key]['value']) and                 np.allclose(np.quantile(ratio, [.025, .975]), st[key]['ci95'], rtol=1e-12, atol=0)
        mtop = max(1, int(math.ceil(.05 * n)))
        hv = V['H']
        shares = np.array([np.sort(hv[r])[-mtop:].sum() / hv[r].sum() for r in Mp])
        dr['top_5pct_H_share_%d' % s] = close(np.sort(hv)[-mtop:].sum() / hv.sum(), st['top_5pct_H_share']['value']) and             np.allclose(np.nanquantile(shares, [.025, .975]), st['top_5pct_H_share']['ci95'], rtol=1e-12, atol=0)
        for key in ('E', 'H', 'Hdel', 'W'):
            meds = np.array([np.median(V[key][r]) for r in Mp])
            dr['median_%s_%d' % (key, s)] = close(float(np.median(V[key])), st[key]['median']) and                 np.allclose(np.quantile(meds, [.025, .975]), st[key]['median_ci95'], rtol=1e-12, atol=0)
            dr['mean_band_%s_%d' % (key, s)] = np.allclose(np.quantile(bm[key], [.025, .975]), st[key]['ci95'],
                                                            rtol=1e-12, atol=0)
        fa = out['Fit/Annotations']
        for key, v in list(fit.items()) + list(al.items()) + list(lab.items()):
            fa['%s_%d' % (key, s)] = st.get(key) is not None and close(np.mean(v), st[key]['mean']) and \
                st[key]['n'] == len(v)
        # noise search: rho and P-vs-H on replaceable scenes (rows 130, 133, 136, 139)
        H = np.array(H)
        for key, rec in agg['noise']['search'].items():
            method, amp = key.split('|')
            P = []
            for w in final:
                if co.meta[w]['L_w'] == 0:
                    P.append(0.0)
                    continue
                z0 = co.ledger(s, w)
                J0, _ = RC.score_actions(z0['traj'][:1], z0['probs'][:1], co.truth[w][1])
                zz = co.noise(s, method, AMPS.index(float(amp)), w)
                Jn, _ = RC.score_actions(zz['traj'], zz['probs'], co.truth[w][1])
                P.append(max(0.0, float((J0[0] - Jn).max())))
            P = np.array(P)
            out['Noise']['rho_%d_%s' % (s, key)] = close(P.mean() / H.mean(), rec['rho']['point'])
            out['Noise']['P_vs_H_spearman_%d_%s' % (s, key)] = close(RC.spearman(P[rep], H[rep]),
                                                                      rec['P_vs_H_spearman_replaceable'])
        # N2 (rows 143, 146, 148)
        for ei, eps in enumerate((0.01, 0.1)):
            Hp, same = [], []
            for w in final:
                za, Ja = RS.scene_scores(co, s, w)
                zb, Jb = RS.scene_scores(co, s, w, 'n2', ei)
                Hp.append(RS.H_of(zb, Jb))
                if co.meta[w]['L_w'] >= 1:
                    wa, wb = RS.winner(za, Ja, co.meta[w]['cand_ids']), RS.winner(zb, Jb, co.meta[w]['cand_ids'])
                    same.append(float(wa is not None and wa == wb))
            Hp = np.array(Hp)
            r2 = rd['n2']['%d|%g' % (s, eps)]
            out['Noise']['N2_H_vs_Hprime_%d_%g' % (s, eps)] = close(RC.spearman(H[rep], Hp[rep]), r2['H_vs_Hprime_spearman'])
            out['Noise']['N2_Hprime_over_H_%d_%g' % (s, eps)] = close(Hp.mean() / H.mean(), r2['Hprime_over_H'])
            out['Noise']['N2_same_winner_%d_%g' % (s, eps)] = close(np.mean(same), r2['same_winner_fraction']['point'])
        # 12b evaluation profile: Top-1 and mixture, three P3 cells x three horizons (rows 179-190)
        prof = {(r['side'], r['predictor'], r['cell'], r['time'], r['stat']): r
                for r in RC.rd_csv(os.path.join(run, 'seed', str(s), 'PROFILE_AGGREGATES.csv'))}
        ok, cells = True, 0
        for pname in ('top1', 'mix'):
            for ti in (9, 19, 29):
                for t, cname in enumerate(('P3=static', 'P3=mid', 'P3=high')):
                    ex = []
                    for w in final:
                        if tier[w] != t:
                            continue
                        z = co.ledger(s, w)
                        p = z['probs'][0].astype(np.float64)
                        modes = z['traj'][0][:, :30, :2].astype(np.float64)
                        y = modes[int(np.argmax(p))] if pname == 'top1' else np.einsum('k,ktd->td', p / p.sum(), modes)
                        ex.append(float(y[ti, 0]) - co.truth[w][1][ti, 0])
                    base = ('eval', pname, cname, 't%d' % (ti + 1))
                    nrow = prof.get(base + ('n',))
                    ok &= nrow is not None and int(float(nrow['value'])) == len(ex)
                    if len(ex) > 4:
                        ok &= close(np.mean(ex), float(prof[base + ('mean',)]['value'])) and \
                            close(float(np.median(ex)), float(prof[base + ('median',)]['value']))
                    else:
                        ok &= (base + ('mean',)) not in prof
                    cells += 1
        out['Placebo/Profile']['12b_top1_mix_all_P3_cells_%d' % s] = bool(ok) and cells == 18
    # pooled arm rows (209-223 sample) with independent draw means on draws 0-19999
    rng = np.random.Generator(np.random.PCG64(20261115))
    M = np.concatenate([rng.integers(0, n, size=(2000, n)), rng.integers(0, n, size=(18000, n))])
    arms = {s: RC.rd_csv(os.path.join(run, 'seed', str(s), 'ARM_GAINS.csv')) for s in SEEDS}
    cols = {'C-train-S0': ('C_train_minus_S0_mm', None), 'C-eval-S0': ('C_eval_minus_S0_mm', None),
            'C(F0)-C-eval': ('C_F0_total_mm', 'C_eval_minus_S0_mm'), 'N4-C-eval': ('N4_F0_total_mm', 'C_eval_minus_S0_mm'),
            'S_donor-C-eval': ('Sdonor_F0_total_mm', 'C_eval_minus_S0_mm'),
            'M2-C-eval': ('M2_total_mm', 'C_eval_minus_S0_mm'), 'N6-1se-C-eval': ('N6-1se_total_mm', 'C_eval_minus_S0_mm')}
    for nm, (x, z) in cols.items():
        v = np.mean([[float(r[x]) - (float(r[z]) if z else 0.0) for r in arms[s]] for s in SEEDS], axis=0)
        dm = RC.draw_means(M, v)
        lo, hi = np.quantile(dm, [0.025, 0.975])
        got = rd['arms_pooled'][nm]
        out['Draws']['pooled_%s_point_A95' % nm] = close(v.mean(), got['point']) and \
            close(lo, got['A95'][0], 1e-12) and close(hi, got['A95'][1], 1e-12)
    out['Draws']['row213_equals_W1'] = close(rd['arms_pooled']['S(F0)-C-eval']['point'], rd['endpoints']['W1']['point'])
    # forecasts P5 / P8 / P14 (rows 240, 243, 255) tabulated from the readings values
    fc = {x['id']: x for x in csv.DictReader(open(os.path.join(run, 'joint', 'FORECASTS.csv'), encoding='utf-8'))}
    nd = rd['12a']['native|donor']['pooled_mean_of_ratios']
    sd = rd['12a']['swap|donor']['pooled_mean_of_ratios']
    cf = out['Census/Forecasts']
    cf['forecast_P5'] = fc['P5']['outcome'] == ('hit' if 0.6 <= nd <= 0.9 else 'miss')
    cf['forecast_P8'] = fc['P8']['outcome'] == ('hit' if 0.6 <= sd <= 0.9 else 'miss')
    d = rd['descriptive']['M2-C-eval']
    e95, e98 = d['A95'][1] < 0, d['companion']['A98'][1] < 0
    cf['forecast_P14'] = fc['P14']['outcome'] == (('hit' if e95 else 'miss') if e95 == e98 else '取决于水平，不判分')
    res = list(csv.DictReader(open(os.path.join(run, 'joint', 'RESULTS.csv'), encoding='utf-8')))
    rows = {}
    for r in res:
        rows.setdefault(r['row'], set()).add(r['scope'])
    cf['results_rows_209_229_present'] = all(('%03d' % r) in rows for r in range(209, 230)) and \
        all({'pooled', *map(str, SEEDS)} <= rows['%03d' % r] for r in range(209, 228))
    return out
