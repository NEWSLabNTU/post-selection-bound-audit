"""CL436 supplement 01, item 1-2: independent references for the 16 rows that had only been executed, and the defined
branch of item 11's stratified rank correlation.

Rows 016-017 (CL152 boundary swap), 084-085 (CL176 acted counts, same / both-abstain checks), 163/169/171/173/175/177
(12a donor ratios, native-mode menu, empty donor pools; also the A95 bands), 191-196 (12b constant-velocity predictor;
also every P3 x a0 cell for Top-1, mixture and CV). Definitions re-implemented here from the frozen texts and code
(CL152 cl152_desc.structure/window_row; PLACEBO_TRUTH_SPEC_v1_0 section 3 and cl240_core donor_pools /
scaled_donor_fields / window_hw; CL253 v1.1 section 5 and cl253_core.hnat_placebo; addendum 04 A:318-327 WOMD stream;
CL247 cl247_core cv_pred / a0_est / a0_tier / y_mix). Nothing here imports a production (womdr) module.
"""
import csv
import json
import math
import os

import numpy as np

from standin import ref_core as RC
from standin import ref_step1a as RS
from standin.harness_extra2 import avg_rank, per_seed

SEEDS = (20261006, 20261007, 20261008)
PAIRS = ((SEEDS[0], SEEDS[1]), (SEEDS[0], SEEDS[2]), (SEEDS[1], SEEDS[2]))
TOL = 1e-9
SPEED_CUTS = (0.5, 5.0)
A0_CUT = 0.5
N_NEAREST = R_DONOR = 20
P3 = ('static', 'mid', 'high')
A0N = ('dec', 'flat', 'acc')


def rd_json(p):
    with open(p, encoding='utf-8') as f:
        return json.load(f)


def close(a, b, tol=TOL):
    if a is None or b is None:
        return a is None and b is None
    return abs(float(a) - float(b)) <= tol                    # absolute (supplement 02 finding 18)


def ade_mm(Y, y):
    return 1000.0 * np.sqrt(((np.asarray(Y, dtype=np.float64) - y) ** 2).sum(-1)).mean(-1)


def top1(z):
    p = np.asarray(z['probs'], dtype=np.float64)
    k = np.argmax(p, axis=1)
    t = np.asarray(z['traj'])
    return t[np.arange(len(k)), k, :30, :2].astype(np.float64), k


def tier(v0):
    return 0 if v0 < SPEED_CUTS[0] else (1 if v0 < SPEED_CUTS[1] else 2)


def rot(e, q):
    x, y = e[..., 0], e[..., 1]
    return np.stack([-y, x], axis=-1) if q == 1 else np.stack([y, -x], axis=-1)


# ------------------------------------------------------------------------------------------------ rows 016-017
def boundary_ref(co, final, s):
    """CL152: outgoing = the last occupied S0 slot (natively farthest); incoming = nearest current-valid outside
    candidate (exact ties: ledger order); defined only when L >= 1, the outgoing object is current-valid with finite
    distance and some candidate is valid. Signed gain D = J(S0) - J(swap)."""
    vals = []
    for w in final:
        m = co.meta[w]
        L, no = m['L_w'], m['n_occ']
        if L == 0:
            continue
        st0 = co.stage0[w]
        oo = st0['context'][no - 1]
        if not oo['current_valid'] or not math.isfinite(float(oo['current_distance'])):
            continue
        cands = [(i, float(o['current_distance'])) for i, o in enumerate(st0['outside'])
                 if o['current_valid'] and math.isfinite(float(o['current_distance']))]
        if not cands:
            continue
        dmin = min(d for _, d in cands)
        ib = min(i for i, d in cands if d == dmin)
        z = co.ledger(s, w)
        J, _ = RC.score_actions(z['traj'], z['probs'], co.truth[w][1])
        hit = [j for j in range(len(J)) if int(z['a_type'][j]) == 2 and int(z['o_slot'][j]) == no and
               int(z['i_index'][j]) == ib]
        if len(hit) != 1:
            raise RuntimeError('reference: boundary swap not unique')
        vals.append(float(J[0] - J[hit[0]]))
    return vals


# ------------------------------------------------------------------------------------------------ rows 084-085
def cl176_counts(co, final, run):
    out = {}
    sc = {s: {w: RS.scene_scores(co, s, w) for w in final} for s in SEEDS}
    win = {s: {w: RS.winner(sc[s][w][0], sc[s][w][1], co.meta[w]['cand_ids']) for w in final} for s in SEEDS}
    for a, b in PAIRS:
        d = os.path.join(run, 'pair', '%d_%d_cl176' % (a, b))
        t2 = list(csv.DictReader(open(os.path.join(d, 'T2_transfer_split.csv'), encoding='utf-8')))
        t3 = list(csv.DictReader(open(os.path.join(d, 'T3_checks.csv'), encoding='utf-8')))
        rc = rd_json(os.path.join(d, 'RUN_CHECKS.json'))['reconciliation']
        ok = True
        for src, dst in ((a, b), (b, a), (a, a), (b, b)):
            lab = '%d -> %d' % (src, dst)
            split = sum(1 for w in final if co.meta[w]['L_w'] >= 2 and win[src][w] is not None)
            l1 = sum(1 for w in final if co.meta[w]['L_w'] == 1 and win[src][w] is not None)
            got = {r['item']: r['value'] for r in t2 if r['direction'] == lab}
            ok &= int(float(got['windows where a*_src is not abstain, L_w >= 2 (split)'])) == split and \
                int(float(got['windows where a*_src is not abstain, L_w = 1 (fifth term)'])) == l1
        rep = [w for w in final if co.meta[w]['L_w'] >= 1]
        same = sum(1 for w in rep if win[a][w] is not None and win[a][w] == win[b][w])
        both = sum(1 for w in rep if win[a][w] is None and win[b][w] is None)
        g3 = {r['item']: r['value'] for r in t3}
        out['CL176_acted_counts_%d_%d' % (a, b)] = bool(ok)
        out['CL176_same_both_abstain_%d_%d' % (a, b)] = \
            int(float(g3['replaceable windows whose oracle swaps are the same action (both non-abstain)'])) == same and \
            int(float(g3['replaceable windows where both seeds abstain'])) == both and \
            rc['same_oracle_windows']['script'] == rc['same_oracle_windows']['target'] == same
    return out


# ------------------------------------------------------------------------------------------------ 12a
def donor_pools(tiers, J0, ids):
    """CL240 donor rule: same speed tier, another scene, J(S0) > 0; the window and its eligible donors sorted by
    (J(S0), UTF-8 id); the 20 eligible donors nearest in that rank order (|rank difference|, then lower rank)."""
    n = len(J0)
    pools = []
    for w in range(n):
        elig = [c for c in range(n) if c != w and tiers[c] == tiers[w] and J0[c] > 0]
        seq = sorted(elig + [w], key=lambda c: (J0[c], ids[c].encode('utf-8')))
        rw = seq.index(w)
        ranked = sorted((abs(r - rw), r, c) for r, c in enumerate(seq) if c != w)
        pools.append([c for _, _, c in ranked[:N_NEAREST]])
    return pools


def placebo_12a(co, final, s, lex, sidx):
    hist = {r['scenario_id']: r for r in RC.rd_csv(co.cfg['history'][0])}
    n = len(final)
    Ys, M6, K0, E, J0, kinds = [], [], [], [], [], []
    for w in final:
        z = co.ledger(s, w)
        Y, k = top1(z)
        Ys.append(Y)
        kinds.append(np.asarray(z['a_type']).astype(int))
        M6.append(np.asarray(z['traj'][0])[:, :30, :2].astype(np.float64))
        K0.append(int(k[0]))
        e = Y[0] - co.truth[w][1]
        E.append(e)
        J0.append(float(ade_mm(Y[0], co.truth[w][1])))
    tiers = [tier(float(hist[w]['v0'])) for w in final]
    pools = donor_pools(tiers, J0, final)
    true = {'swap': np.zeros(n), 'native': np.zeros(n)}
    pl = {(m, p): np.full(n, np.nan) for m in ('swap', 'native') for p in ('donor', 'sign', 'rot')}

    def h_swap(i, yt):
        sw = kinds[i] == 2
        if not sw.any():
            return 0.0
        J = ade_mm(Ys[i], yt)
        return max(0.0, float((J[0] - J[sw]).max()))

    def h_nat(i, yt):
        J = ade_mm(M6[i], yt)
        return max(0.0, float((J[K0[i]] - J).max()))
    for i, w in enumerate(final):
        y0, e = Ys[i][0], E[i]
        true['swap'][i] = h_swap(i, co.truth[w][1])
        true['native'][i] = h_nat(i, co.truth[w][1])
        pl[('swap', 'sign')][i] = h_swap(i, y0 + e)
        pl[('native', 'sign')][i] = h_nat(i, y0 + e)
        pl[('swap', 'rot')][i] = float(np.mean([h_swap(i, y0 - rot(e, 1)), h_swap(i, y0 - rot(e, 3))]))
        pl[('native', 'rot')][i] = float(np.mean([h_nat(i, y0 - rot(e, 1)), h_nat(i, y0 - rot(e, 3))]))
        if pools[i]:
            rng = np.random.Generator(np.random.PCG64(np.random.SeedSequence([20261118, 12, sidx, int(lex[w])])))
            dons = [pools[i][j] for j in rng.integers(0, len(pools[i]), size=R_DONOR)]
            hs, hn = [], []
            for d in dons:
                ep = E[d] * (J0[i] / (1000.0 * np.sqrt((E[d] ** 2).sum(-1)).mean()))
                hs.append(h_swap(i, y0 - ep))
                hn.append(h_nat(i, y0 - ep))
            pl[('swap', 'donor')][i] = float(np.mean(hs))
            pl[('native', 'donor')][i] = float(np.mean(hn))
    return true, pl


def ratio_band(Mrows, num, den):
    """Own ratio of means per draw: numerator on its defined support (with multiplicities), denominator on all scenes;
    any undefined draw -> no band (strict family). Returns (point, (lo, hi) or None)."""
    n = len(den)
    fin = np.isfinite(num)
    numv = np.where(fin, num, 0.0)
    pt_num = math.fsum(num[fin].tolist()) / int(fin.sum()) if fin.any() else None
    pt_den = math.fsum(den.tolist()) / n
    point = (pt_num / pt_den) if (pt_num is not None and pt_den != 0) else None
    r = np.empty(len(Mrows))
    bad = False
    for b, row in enumerate(Mrows):
        c = np.bincount(row, minlength=n).astype(np.float64)
        cs = float(c[fin].sum())
        sd = float(c @ den)
        if cs == 0 or sd == 0:
            bad = True
            break
        r[b] = (float(c @ numv) / cs) / (sd / n)
    band = None if bad else tuple(np.quantile(r, [0.025, 0.975]))
    return point, band


def check_12a(co, final, run, label, with_bands=True):
    out = {}
    n = len(final)
    lexall = sorted((r['scenario_id'] for r in co.cache_rows), key=lambda x: x.encode('utf-8'))
    lex = {w: i for i, w in enumerate(lexall)}
    if with_bands:
        rng = np.random.Generator(np.random.PCG64(20261115))
        Mrows = np.concatenate([rng.integers(0, n, size=(2000, n)), rng.integers(0, n, size=(18000, n))])
    for si, s in enumerate(SEEDS):
        got = rd_json(os.path.join(run, 'seed', str(s), 'SEED_AGGREGATES.json'))['item12']['12a']
        true, pl = placebo_12a(co, final, s, lex, si)
        for (m, p), num in pl.items():
            key = '%s|%s' % (m, p)
            g = got[key]
            fin = np.isfinite(num)
            if with_bands:
                point, band = ratio_band(Mrows, num, true[m])
                okb = (band is None and g['A95'] is None) or (band is not None and g['A95'] is not None and
                                                              close(band[0], g['A95'][0], 1e-12) and
                                                              close(band[1], g['A95'][1], 1e-12))
            else:
                pt_num = math.fsum(num[fin].tolist()) / int(fin.sum()) if fin.any() else None
                pt_den = math.fsum(true[m].tolist()) / n
                point = (pt_num / pt_den) if (pt_num is not None and pt_den != 0) else None
                okb = True
            out['12a_%s%s_%s_%d' % (label, m, p, s)] = close(point, g['point']) and okb and \
                g['numerator_support'] == int(fin.sum()) and g['denominator_support'] == n
            if p == 'donor':
                out['12a_%sempty_pool_%s_%d' % (label, m, s)] = g['empty_pool'] == n - int(fin.sum())
    return out


# ------------------------------------------------------------------------------------------------ 12b CV and crossed cells
def cv_pred(hx, hm):
    v = np.flatnonzero(np.asarray(hm).astype(bool))
    if len(v) < 2:
        return None
    kp, kl = int(v[-2]), int(v[-1])
    vel = (hx[kl] - hx[kp]) / (0.1 * (kl - kp))
    tt = 0.1 * (20 - kl) + 0.1 * np.arange(1, 31)
    return hx[kl][None] + tt[:, None] * vel[None]


def a0_tier(hx, hm):
    f = np.arange(10, 21)
    if not np.asarray(hm).astype(bool)[f].all():
        return -1
    tau = 0.1 * (f - 20)
    A = np.column_stack([np.ones_like(tau), tau, tau ** 2])
    c, *_ = np.linalg.lstsq(A, hx[f, 0], rcond=None)
    a0 = 2.0 * float(c[2])
    if not math.isfinite(a0):
        return -1
    return 0 if a0 < -A0_CUT else (2 if a0 > A0_CUT else 1)


def check_12b(co, final, run):
    out = {}
    hist = {r['scenario_id']: r for r in RC.rd_csv(co.cfg['history'][0])}
    t3 = {w: tier(float(hist[w]['v0'])) for w in final}
    ta, cvp = {}, {}
    for w in final:
        hx, hm = co.history(w)
        ta[w] = a0_tier(hx, hm)
        cvp[w] = cv_pred(hx, hm)
    cells = [('P3=%s' % P3[t], lambda w, t=t: t3[w] == t) for t in range(3)]
    cells += [('P3=%s|a0=%s' % (P3[t], A0N[a]), lambda w, t=t, a=a: t3[w] == t and ta[w] == a)
              for t in range(3) for a in range(3)]
    from standin.harness_s02 import own_matrix, strict_mean_band, absclose
    Mfull = own_matrix(len(final))
    for s in SEEDS:
        prof = {(r['side'], r['predictor'], r['cell'], r['time'], r['stat']): r
                for r in RC.rd_csv(os.path.join(run, 'seed', str(s), 'PROFILE_AGGREGATES.csv'))}
        pred = {}
        for w in final:
            z = co.ledger(s, w)
            p = np.asarray(z['probs'][0], dtype=np.float64)
            modes = np.asarray(z['traj'][0])[:, :30, :2].astype(np.float64)
            pred[w] = {'top1': modes[int(np.argmax(p))], 'mix': np.einsum('k,ktd->td', p / p.sum(), modes),
                       'cv': cvp[w]}
        ok = {'top1': True, 'mix': True, 'cv': True}
        ncell = 0
        nband = [0, 0]
        for pname in ('top1', 'mix', 'cv'):
            for ti in (9, 19, 29):
                for cname, member in cells:
                    ex = [float(pred[w][pname][ti, 0]) - co.truth[w][1][ti, 0] for w in final
                          if member(w) and pred[w][pname] is not None]
                    base = ('eval', pname, cname, 't%d' % (ti + 1))
                    nrow = prof.get(base + ('n',))
                    good = nrow is not None and int(float(nrow['value'])) == len(ex)
                    if len(ex) > 4:
                        vv = np.array([float(pred[w][pname][ti, 0]) - co.truth[w][1][ti, 0]
                                       if (member(w) and pred[w][pname] is not None) else np.nan for w in final])
                        b95 = strict_mean_band(Mfull, vv)                 # finding 18: both A95 endpoints
                        lo_, hi_ = prof.get(base + ('A95_low',)), prof.get(base + ('A95_high',))
                        good = good and close(np.mean(ex), float(prof[base + ('mean',)]['value'])) and \
                            close(float(np.median(ex)), float(prof[base + ('median',)]['value'])) and \
                            lo_ is not None and hi_ is not None
                        if b95 is None:                          # strict family: an undefined draw -> band NA
                            good = good and lo_['value'] == '' and hi_['value'] == ''
                        else:
                            good = good and lo_['value'] != '' and hi_['value'] != '' and \
                                absclose(float(lo_['value']), b95[0]) and absclose(float(hi_['value']), b95[1])
                        nband[0] += 1
                        nband[1] += b95 is not None
                    else:
                        good = good and all((base + (q,)) not in prof for q in ('mean', 'median', 'A95_low', 'A95_high'))
                    ok[pname] &= bool(good)
                    ncell += 1
        for pname in ok:
            out['12b_%s_all_12_cells_3_horizons_%d' % (pname, s)] = ok[pname] and ncell == 108
        out['12b_A95_defined_and_undefined_states_exercised_%d' % s] = 0 < nband[1] < nband[0]
        agg = rd_json(os.path.join(run, 'seed', str(s), 'SEED_AGGREGATES.json'))['item12']
        out['12b_a0_and_cv_unavailable_counts_%d' % s] = \
            agg['a0_unavailable'] == sum(1 for w in final if ta[w] < 0) and \
            agg['cv_unavailable_12b'] == sum(1 for w in final if cvp[w] is None)
    return out


# ------------------------------------------------------------------------------------------------ item 11
def item11_ref(co, final, run, label):
    out = {}
    rd = rd_json(os.path.join(run, 'joint', 'READINGS.json'))
    ps = {s: per_seed(co, final, s) for s in SEEDS}
    rep = np.array([co.meta[w]['L_w'] >= 1 for w in final])
    Lall = np.array([co.meta[w]['L_w'] for w in final], dtype=float)
    counted_any = False
    for a, b in PAIRS:
        got = rd['item11']['%d-%d' % (a, b)]
        HA, HB, EA, EB, L = ps[a]['H'][rep], ps[b]['H'][rep], ps[a]['E'][rep], ps[b]['E'][rep], Lall[rep]
        X = np.column_stack([np.ones(len(HA)), avg_rank(EA), avg_rank(EB), avg_rank(L)])
        res = []
        for h in (HA, HB):
            y = avg_rank(h)
            res.append(y - X @ np.linalg.lstsq(X, y, rcond=None)[0])
        ra, rb = res[0] - res[0].mean(), res[1] - res[1].mean()
        part = float(ra @ rb / math.sqrt(float(ra @ ra) * float(rb @ rb)))
        e = (EA + EB) / 2
        ce, cl = np.quantile(e, [0.2, 0.4, 0.6, 0.8]), np.quantile(L, [1 / 3, 2 / 3])
        be_ = np.array([int(np.sum(ce <= x)) for x in e])
        bl_ = np.array([int(np.sum(cl <= x)) for x in L])
        under, const, num, wsum, cells = {'cells': 0, 'windows': 0}, {'cells': 0, 'windows': 0}, 0.0, 0, 0
        for i in range(5):
            for j in range(3):
                cm = (be_ == i) & (bl_ == j)
                kk = int(cm.sum())
                if kk < 30:
                    under['cells'] += 1
                    under['windows'] += kk
                    continue
                rho = RC.spearman(HA[cm], HB[cm])
                if rho is None:
                    const['cells'] += 1
                    const['windows'] += kk
                    continue
                num += kk * rho
                wsum += kk
                cells += 1
        strat = (num / wsum) if wsum else None
        counted_any |= cells > 0
        out['item11_%sstratified_defined_%d_%d' % (label, a, b)] = strat is not None and close(strat, got['stratified'])
        out['item11_%spartial_%d_%d' % (label, a, b)] = close(part, got['partial'])
        out['item11_%scells_%d_%d' % (label, a, b)] = got['undersized'] == under and got['constant'] == const and \
            got['support'] == int(rep.sum())
    out['item11_%sat_least_one_counted_cell' % label] = counted_any
    return out


def extra_checks5(cfg, run):
    """Base cohort: rows 016-017, 084-085, 12a (all six ratios with bands), 12b (all cells, three predictors)."""
    out = {'Receipts/Scalar': {}, 'Pair': {}, 'Placebo/Profile': {}}
    co = RC.Cohort(cfg)
    _, final = co.eligibility()
    for s in SEEDS:
        agg = rd_json(os.path.join(run, 'seed', str(s), 'SEED_AGGREGATES.json'))
        st, cnt = agg['items_1_8'], agg['counts']
        v = boundary_ref(co, final, s)
        out['Receipts/Scalar']['boundary_swap_mean_n_%d' % s] = close(np.mean(v), st['boundary']['mean']) and \
            st['boundary']['n'] == len(v) and cnt['boundary_defined'] == len(v)
        out['Receipts/Scalar']['boundary_absolute_mean_n_%d' % s] = \
            close(np.mean(np.abs(v)), st['boundary_absolute']['mean']) and st['boundary_absolute']['n'] == len(v)
    out['Pair'].update(cl176_counts(co, final, run))
    out['Placebo/Profile'].update(check_12a(co, final, run, ''))
    out['Placebo/Profile'].update(check_12b(co, final, run))
    return out


def large_cohort_checks(cfg, run):
    """Large cohort: item 11's stratified correlation reaches counted cells; 12a with a lone static scene (empty pool)."""
    out = {'Pair': {}, 'Placebo/Profile': {}}
    co = RC.Cohort(cfg)
    _, final = co.eligibility()
    out['Pair'].update(item11_ref(co, final, run, 'large_'))
    out['Placebo/Profile'].update(check_12a(co, final, run, 'large_', with_bands=False))
    nonzero = 0
    for s in SEEDS:
        got = rd_json(os.path.join(run, 'seed', str(s), 'SEED_AGGREGATES.json'))['item12']['12a']
        nonzero += int(got['swap|donor']['empty_pool'] > 0 and got['native|donor']['empty_pool'] > 0)
    out['Placebo/Profile']['12a_large_empty_pool_exercised'] = nonzero == 3
    return out
