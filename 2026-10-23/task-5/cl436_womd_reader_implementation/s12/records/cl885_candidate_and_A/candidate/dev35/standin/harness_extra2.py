"""Second batch of independent comparisons for the CL436 stand-in harness (rows 028/033/035/036, 128/268 counts, every
pooled arm and contrast, W2-W4, 12a pooling, 12b training rows and bias reading, CL176 five terms, item 11).

Own arithmetic on the synthetic cohort through standin.ref_core / ref_step1a; production outputs are read from the base
run only as the objects under test. Nothing here imports a production (womdr) module.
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
PAIRS = ((SEEDS[0], SEEDS[1]), (SEEDS[0], SEEDS[2]), (SEEDS[1], SEEDS[2]))


def rd_json(p):
    with open(p, encoding='utf-8') as f:
        return json.load(f)


def close(a, b, tol=TOL):
    if a is None or b is None:
        return a is None and b is None
    return abs(float(a) - float(b)) <= tol                    # absolute (supplement 02 finding 18)


def avg_rank(v):
    v = np.asarray(v, dtype=float)
    o = np.argsort(v, kind='mergesort')
    r = np.empty(len(v))
    sv = v[o]
    i = 0
    while i < len(v):
        j = i
        while j + 1 < len(v) and sv[j + 1] == sv[i]:
            j += 1
        r[o[i:j + 1]] = (i + j) / 2.0 + 1
        i = j + 1
    return r


def per_seed(co, final, s):
    out = {'H': [], 'E': [], 'led': {}, 'J': {}, 'r2': [], 'hr': [], 'unavail': 0, 'undef': 0, 'swap_ab': 0,
           'del_ab': 0, 'ann': 0, 'ann_fit': 0}
    for k, w in enumerate(final):
        m = co.meta[w]
        L, no = m['L_w'], m['n_occ']
        z = co.ledger(s, w)
        J, _ = RC.score_actions(z['traj'], z['probs'], co.truth[w][1])
        out['led'][w], out['J'][w] = z, J
        out['H'].append(RS.H_of(z, J))
        out['E'].append(float(J[0]))
        dels = J[0] - J[1:1 + no]
        Dg = (J[0] - J[1 + no:]).reshape(14, L) if L else None
        out['swap_ab'] += int(not L or Dg.max() <= 0)
        out['del_ab'] += int(not L or not len(dels) or dels.max() <= 0)
        out['ann'] += int(w in co.ann)
        if L >= 2:
            f = RC.add_fit(Dg)
            if f['R2'] is not None:
                out['r2'].append(f['R2'])
            h = RC.holdout_r2(Dg, k)
            if h == 'unavailable':
                out['unavail'] += 1
            elif h is None:
                out['undef'] += 1
            else:
                out['hr'].append(h)
            out['ann_fit'] += int(w in co.ann)
    out['H'], out['E'] = np.array(out['H']), np.array(out['E'])
    return out


def extra_checks2(cfg, run):
    out = {'Fit/Annotations': {}, 'Draws': {}, 'Placebo/Profile': {}, 'Pair': {}, 'Census/Forecasts': {},
           'Receipts/Scalar': {}}
    co = RC.Cohort(cfg)
    _, final = co.eligibility()
    n = len(final)
    rd = rd_json(os.path.join(run, 'joint', 'READINGS.json'))
    sc = {}
    for s in SEEDS:
        agg = rd_json(os.path.join(run, 'seed', str(s), 'SEED_AGGREGATES.json'))
        st, cnt = agg['items_1_8'], agg['counts']
        p = per_seed(co, final, s)
        p['agg'] = agg
        sc[s] = p
        fa = out['Fit/Annotations']
        fa['R2_median_%d' % s] = close(float(np.median(p['r2'])), st['R2']['median'])
        fa['holdout_R2_median_%d' % s] = close(float(np.median(p['hr'])), st['holdout_R2']['median'])
        fa['holdout_unavailable_count_%d' % s] = cnt['holdout_unavailable'] == p['unavail']
        fa['holdout_undefined_count_%d' % s] = cnt['holdout_undefined'] == p['undef']
        fa['coverage_counts_%d' % s] = cnt['annotated'] == p['ann'] and cnt['annotated_fit_windows'] == p['ann_fit'] \
            and cnt['swap_abstention'] == p['swap_ab'] and cnt['deletion_abstention'] == p['del_ab']
        Ls = [co.meta[w]['L_w'] for w in final]
        out['Receipts/Scalar']['final_candidate_counts_%d' % s] = cnt['windows'] == n and \
            cnt['L0'] == sum(1 for x in Ls if x == 0) and cnt['L_ge_2'] == sum(1 for x in Ls if x >= 2) and \
            cnt['L_ge_32'] == sum(1 for x in Ls if x >= 32)
    # ---------------------------------------------------------------- pooled arms, contrasts, W2-W4 (draws 0-19999)
    rng = np.random.Generator(np.random.PCG64(20261115))
    M = np.concatenate([rng.integers(0, n, size=(2000, n)), rng.integers(0, n, size=(18000, n))])
    arms = {s: RC.rd_csv(os.path.join(run, 'seed', str(s), 'ARM_GAINS.csv')) for s in SEEDS}

    def pooled(x, z):
        return np.mean([[float(r[x]) - (float(r[z]) if z else 0.0) for r in arms[s]] for s in SEEDS], axis=0)

    def same(v, got, lev=(0.025, 0.975), key='A95'):
        q = np.quantile(RC.draw_means(M, v), list(lev))
        return close(v.mean(), got['point']) and got[key] is not None and close(q[0], got[key][0], 1e-12) and \
            close(q[1], got[key][1], 1e-12)
    CE = 'C_eval_minus_S0_mm'
    for nm, (x, z) in {'CG(F0)-C-eval': ('CG_F0_total_mm', CE), 'S(F0)-C-eval': ('S_F0_total_mm', CE),
                       'N1-C-eval': ('N1_F0_total_mm', CE), 'N2-C-eval': ('N2_F0_total_mm', CE),
                       'N3-C-eval': ('N3_F0_total_mm', CE), 'N5-C-eval': ('N5_F0_total_mm', CE),
                       'N6-C-eval': ('N6_F0_total_mm', CE), 'M1-C-eval': ('M1_total_mm', CE)}.items():
        out['Draws']['pooled_%s_point_A95' % nm] = same(pooled(x, z), rd['arms_pooled'][nm])
    for nm, (x, z) in {'N6-M1': ('N6_F0_total_mm', 'M1_total_mm'), 'N6-M2': ('N6_F0_total_mm', 'M2_total_mm'),
                       'N6-1se-N6': ('N6-1se_total_mm', 'N6_F0_total_mm'),
                       'C-eval-C-train': (CE, 'C_train_minus_S0_mm')}.items():
        out['Draws']['contrast_%s_point_A95' % nm] = same(pooled(x, z), rd['descriptive'][nm])
    for nm in ('N6-M1', 'M2-C-eval'):
        x, z = {'N6-M1': ('N6_F0_total_mm', 'M1_total_mm'), 'M2-C-eval': ('M2_total_mm', CE)}[nm]
        got = rd['descriptive'][nm]
        out['Draws']['companion_%s_A98' % nm] = same(pooled(x, z), {'point': got['point'], 'A98': got['companion']['A98']},
                                                     (0.00625, 0.99375), 'A98')
    for nm, (x, z) in {'W2': ('S_F0_total_mm', 'N6_F0_total_mm'), 'W3': ('C_train_minus_S0_mm', None),
                       'W4': ('N6_F0_total_mm', CE)}.items():
        got = rd['endpoints'][nm]
        v = pooled(x, z)
        out['Draws']['endpoint_%s_point_A95_AF' % nm] = same(v, got) and same(v, got, (0.05 / 6, 1 - 0.05 / 6), 'AF')
    # ---------------------------------------------------------------- 12a pooling and donor readings (164-178)
    pp = out['Placebo/Profile']
    # registered sentences read here independently from the bound frozen addendum (A:480-482, 485)
    lines = open(cfg['addendum'][0], encoding='utf-8').read().split('\n')
    qt = lambda ln, i: lines[ln - 1].split('"')[2 * i + 1]
    for key in ('swap|donor', 'native|donor', 'swap|sign', 'native|sign', 'swap|rot', 'native|rot'):
        vals = [sc[s]['agg']['item12']['12a'][key]['point'] for s in SEEDS]
        got = rd['12a'][key]['pooled_mean_of_ratios']
        pp['12a_pooled_%s' % key] = close(sum(vals) / 3 if all(v is not None for v in vals) else None, got)
        if key.endswith('donor') and got is not None:
            pp['12a_reading_%s' % key] = rd['12a'][key]['reading'] == qt(485, 0 if got >= 0.5 else 1)
    # ---------------------------------------------------------------- 12b training rows and bias reading (197-208)
    hist = {r['scenario_id']: r for r in RC.rd_csv(cfg['history'][0])}
    ok_train, ok_bias, Es, Ts = True, True, [], []
    for s in SEEDS:
        t = rd_json(os.path.join(cfg['cl429']['dir'], 'TABLE_12B_%d.json' % s))
        prof = {(r['side'], r['predictor'], r['cell'], r['time'], r['stat']): r
                for r in RC.rd_csv(os.path.join(run, 'seed', str(s), 'PROFILE_AGGREGATES.csv'))}
        for src in ('top1_e', 'mix_e', 'cv_e', 'u'):
            for cell, tv in t[src].items():
                for tk, leaf in tv.items():
                    base = ('train', src, cell, tk)
                    ok_train &= int(float(prof[base + ('n',)]['value'])) == int(leaf['n'])
                    for stat in ('mean', 'median', 'hsm'):
                        if int(leaf['n']) > 4 and stat in leaf:
                            ok_train &= close(float(prof[base + (stat,)]['value']), leaf[stat])
                        else:
                            ok_train &= (base + (stat,)) not in prof
        ex = []
        for w in final:
            if float(hist[w]['v0']) >= 5.0:
                z = sc[s]['led'][w]
                y = z['traj'][0][int(np.argmax(z['probs'][0].astype(np.float64)))]
                ex.append(float(y[29, 0]) - co.truth[w][1][29, 0])
        Tm = t['top1_e']['P3=high']['t30']
        E_ = float(np.mean(ex)) if len(ex) > 4 else None
        T_ = float(Tm['mean']) if int(Tm['n']) > 4 else None
        b = sc[s]['agg']['item12']['bias_direction']
        ratio = (T_ / E_) if (E_ is not None and T_ is not None and E_ > 0) else None
        ok_bias &= close(E_, b['E']['mean']) and b['E']['n'] == len(ex) and close(T_, b['T']['mean']) and \
            b['T']['n'] == int(Tm['n']) and set(b) == {'E', 'T'} and set(b['E']) == {'mean', 'n'} and \
            close(ratio, rd['bias_direction']['per_seed'][str(s)]['T_over_E'])
        Es.append(E_)
        Ts.append(T_)
    pp['12b_training_rows_copied'] = bool(ok_train)
    pp['12b_E_T_T_over_E'] = bool(ok_bias)
    br = rd['bias_direction']
    if all(x is not None for x in Es + Ts):
        Eb, Tb = sum(Es) / 3, sum(Ts) / 3
        if Eb <= 0:
            want = qt(482, 0)
        elif Tb <= 0:
            want = qt(482, 1)
        else:
            want = qt(480, 0) if Tb / Eb >= 0.5 else qt(481, 0)
        pp['12b_bias_reading'] = close(Eb, br['E_bar']) and close(Tb, br['T_bar']) and br['reading'] == want
        fc = {x['id']: x for x in csv.DictReader(open(os.path.join(run, 'joint', 'FORECASTS.csv'), encoding='utf-8'))}
        event = Eb > 0 and Tb > 0 and Tb / Eb >= 0.5
        out['Census/Forecasts']['forecast_P3'] = fc['P3']['outcome'] == ('hit' if event else 'miss')
    else:
        pp['12b_bias_reading'] = br.get('reading') == 'NA'
    # ---------------------------------------------------------------- CL176 five terms (077-081)
    for a, b in PAIRS:
        v6 = rd_json(os.path.join(run, 'pair', '%d_%d_cl176' % (a, b), 'WRAPPER_VALUES.json'))['values']
        for dn, src, dst in (('23', a, b), ('32', b, a)):
            terms = {t: [] for t in ('mu', 'out', 'in', 'resid', 'l1')}
            for w in final:
                L, no = co.meta[w]['L_w'], co.meta[w]['n_occ']
                ws = RS.winner(sc[src]['led'][w], sc[src]['J'][w], co.meta[w]['cand_ids'])
                vals = dict.fromkeys(terms, 0.0)
                if ws is not None:
                    zd, Jd = sc[dst]['led'][w], sc[dst]['J'][w]
                    j = [i for i in range(len(Jd))
                         if (int(zd['a_type'][i]), int(zd['o_slot'][i]), int(zd['i_index'][i])) == ws][0]
                    if L == 1:
                        vals['l1'] = float(Jd[0] - Jd[j])
                    else:
                        Dg = (Jd[0] - Jd[1 + no:]).reshape(14, L)
                        r, c = divmod(j - (1 + no), L)
                        mu = float(Dg.mean())
                        al, be = Dg.mean(axis=1) - mu, Dg.mean(axis=0) - mu
                        vals['mu'], vals['out'], vals['in'] = mu, float(al[r]), float(be[c])
                        vals['resid'] = float(Dg[r, c] - mu - al[r] - be[c])
                for t in terms:
                    terms[t].append(vals[t])
            out['Pair']['CL176_five_terms_%d_%d_%s' % (a, b, dn)] = \
                all(close(math.fsum(terms[t]) / n, v6['T2|%s|%s' % (dn, t)]) for t in terms)
    # ---------------------------------------------------------------- item 11 (159, 161, 162)
    rep = np.array([co.meta[w]['L_w'] >= 1 for w in final])
    Lall = np.array([co.meta[w]['L_w'] for w in final], dtype=float)
    for a, b in PAIRS:
        got = rd['item11']['%d-%d' % (a, b)]
        HA, HB, EA, EB, L = sc[a]['H'][rep], sc[b]['H'][rep], sc[a]['E'][rep], sc[b]['E'][rep], Lall[rep]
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
        under, const, num, wsum = {'cells': 0, 'windows': 0}, {'cells': 0, 'windows': 0}, 0.0, 0
        for i in range(5):
            for j in range(3):
                cm = (be_ == i) & (bl_ == j)
                kk = int(np.sum(cm))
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
        out['Pair']['item11_constant_stratified_%d_%d' % (a, b)] = got['constant'] == const and             close((num / wsum) if wsum else None, got['stratified'])
        out['Pair']['item11_partial_%d_%d' % (a, b)] = close(part, got['partial'])
        out['Pair']['item11_uncontrolled_%d_%d' % (a, b)] = close(RC.spearman(HA, HB), got['uncontrolled_spearman'])
        out['Pair']['item11_undersized_%d_%d' % (a, b)] = got['undersized'] == under and got['support'] == int(rep.sum())
    return out
