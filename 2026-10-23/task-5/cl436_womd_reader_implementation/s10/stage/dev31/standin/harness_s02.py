"""Supplement 02 stand-in checks (review 831757cd findings 1-20).

Independent of the production reducers: own matrix generation, own per-scene reference arrays (ref_core scoring from the
synthetic truth), own CL197 field arithmetic, own strict bands. Every comparison is absolute (W:78-82: 1e-9 mm; the
same bound for dimensionless ratios) and every claimed field is compared, including both band endpoints, quartiles,
median bands and suppressed / undefined states. A missing comparison is a failed check.
"""
import ast
import csv
import hashlib
import json
import math
import os

import numpy as np

from standin import ref_core as RC

SEEDS = (20261006, 20261007, 20261008)
TOL = 1e-9
QF = ('ci95', 'median', 'q25', 'q75', 'median_ci95')


def rd_json(p):
    with open(p, encoding='utf-8') as f:
        return json.load(f)


def rd_csv(p):
    with open(p, newline='', encoding='utf-8') as f:
        return list(csv.DictReader(f))


def absclose(a, b, tol=TOL):
    if a is None or b is None:
        return a is None and b is None
    return abs(float(a) - float(b)) <= tol


def pairclose(a, b, tol=TOL):
    if a is None or b is None:
        return a is None and b is None
    return len(a) == 2 and len(b) == 2 and absclose(a[0], b[0], tol) and absclose(a[1], b[1], tol)


def own_matrix(n):
    rng = np.random.Generator(np.random.PCG64(20261115))
    return np.concatenate([rng.integers(0, n, size=(2000, n)), rng.integers(0, n, size=(18000, n))])


# ------------------------------------------------------------------------------------------------ CL197 fields (F18)
def cl197_ref(vals, M2000, median_ci):
    v = np.array([np.nan if x is None else float(x) for x in vals])
    fin = np.isfinite(v)
    n = int(fin.sum())
    if n == 0:
        return {'n': 0, 'mean': None}
    dm = np.empty(len(M2000))
    for b, row in enumerate(M2000):
        x = v[row]
        f = np.isfinite(x)
        dm[b] = x[f].sum() / f.sum() if f.any() else np.nan
    vf = v[fin]
    out = {'n': n, 'mean': float(vf.mean()), 'ci95': [float(q) for q in np.nanquantile(dm, [.025, .975])],
           'median': float(np.median(vf)), 'q25': float(np.quantile(vf, .25)), 'q75': float(np.quantile(vf, .75))}
    if median_ci:
        with np.errstate(invalid='ignore'):
            md = np.array([np.nanmedian(v[row]) if np.isfinite(v[row]).any() else np.nan for row in M2000])
        out['median_ci95'] = [float(q) for q in np.nanquantile(md, [.025, .975])]
    return out


def compare_cl197(ref, prod):
    """All fields; at <= 4 supporting scenes the production copy must carry the suppression marker and no quantile."""
    prod = prod or {}
    if prod.get('n') != ref['n']:
        return False
    if ref['n'] == 0:
        return prod.get('mean') is None
    ok = absclose(ref['mean'], prod.get('mean'))
    if ref['n'] <= 4:
        return ok and prod.get('suppressed_small_cell') is True and not any(k in prod for k in QF)
    for k in ('ci95', 'median_ci95'):
        if k in ref:
            ok &= pairclose(ref[k], prod.get(k))
        else:
            ok &= k not in prod
    for k in ('median', 'q25', 'q75'):
        ok &= absclose(ref[k], prod.get(k))
    return bool(ok)


def scene_arrays(co, final, s):
    """Per-scene reference values (final order; None = undefined) for the CL197 items the reference recomputes."""
    out = {k: [] for k in ('E', 'H', 'W', 'Hdel', 'Hdelall', 'Hcomb', 'random_swap', 'order_mean', 'order_absolute_mean',
                           'order_max', 'boundary', 'boundary_absolute', 'CV', 'model_minus_CV')}
    for w in final:
        z = co.ledger(s, w)
        J, _ = RC.score_actions(z['traj'], z['probs'], co.truth[w][1])
        m = co.meta[w]
        Lw, no = m['L_w'], m['n_occ']
        D = J[0] - J
        sw, de = z['a_type'] == 2, z['a_type'] == 1

        def pmax(v):
            return max(0.0, float(v.max())) if len(v) else 0.0
        out['E'].append(float(J[0]))
        out['H'].append(pmax(D[sw]))
        out['W'].append(pmax(-D[sw]))
        out['Hdel'].append(pmax(D[de]) if Lw >= 1 else 0.0)
        out['Hdelall'].append(pmax(D[de]))
        out['Hcomb'].append(pmax(D[sw | de]) if Lw >= 1 else 0.0)
        out['random_swap'].append(math.fsum(D[sw].tolist()) / int(sw.sum()) if sw.any() else 0.0)
        if no:
            Jo, _ = RC.score_actions(z['order_traj'], z['order_probs'], co.truth[w][1])
            oj = J[0] - Jo
            out['order_mean'].append(float(oj.mean()))
            out['order_absolute_mean'].append(float(np.abs(oj).mean()))
            out['order_max'].append(float(oj.max()))
        else:
            for k in ('order_mean', 'order_absolute_mean', 'order_max'):
                out[k].append(None)
        b = boundary_one(co, w, z, J)
        out['boundary'].append(b)
        out['boundary_absolute'].append(None if b is None else abs(b))
        hist, hm = co.history(w)
        cv = RC.cv_ade(hist, hm, co.truth[w][1])
        out['CV'].append(cv)
        out['model_minus_CV'].append(None if cv is None else float(J[0]) - cv)
    return out


def boundary_one(co, w, z, J):
    """CL152 boundary swap with the formal null-distance schema: validity tested before any conversion."""
    m = co.meta[w]
    L, no = m['L_w'], m['n_occ']
    if L == 0:
        return None
    st0 = co.stage0[w]
    oo = st0['context'][no - 1]
    if not oo['current_valid']:
        return None
    cands = [(i, o['current_distance']) for i, o in enumerate(st0['outside']) if o['current_valid']]
    if not cands:
        return None
    dmin = min(d for _, d in cands)
    ib = min(i for i, d in cands if d == dmin)
    hit = [j for j in range(len(J)) if int(z['a_type'][j]) == 2 and int(z['o_slot'][j]) == no and int(z['i_index'][j]) == ib]
    if len(hit) != 1:
        raise RuntimeError('reference: boundary swap not unique')
    return float(J[0] - J[hit[0]])


def ratio_fields(H, E, Hc, M2000):
    H, E, Hc = (np.asarray(x, dtype=np.float64) for x in (H, E, Hc))
    N = len(H)
    out = {}
    for key, num in (('H_over_E', H), ('Hcomb_over_E', Hc)):
        bn = np.array([num[row].mean() for row in M2000])
        be = np.array([E[row].mean() for row in M2000])
        r = bn / be
        out[key] = {'n': N, 'value': float(num.mean() / E.mean()) if E.mean() != 0 else None,
                    'ci95': [float(q) for q in np.quantile(r, [.025, .975])] if np.isfinite(r).all() else None}
    m = max(1, int(math.ceil(.05 * N)))
    sh = []
    for row in M2000:
        x = H[row]
        t = x.sum()
        sh.append(np.sort(x)[-m:].sum() / t if t else np.nan)
    sh = np.array(sh)
    out['top_5pct_H_share'] = {'n': N, 'top_scenarios': m,
                               'value': float(np.sort(H)[-m:].sum() / H.sum()) if H.sum() else None,
                               'ci95': [float(q) for q in np.nanquantile(sh, [.025, .975])]
                               if H.sum() and np.isfinite(sh).any() else None}
    return out


def items_full(cfg, run):
    """Finding 18: every CL197 field of rows 006-024, 051-053 (incl. 016/017 F95 with null distances) and the gate."""
    chk = {}
    co = RC.Cohort(cfg)
    _, final = co.eligibility()
    M2000 = own_matrix(len(final))[:2000]
    nulls = 0
    for s in SEEDS:
        agg = rd_json(os.path.join(run, 'seed', str(s), 'SEED_AGGREGATES.json'))
        st = agg['items_1_8']
        sa = scene_arrays(co, final, s)
        nulls += sum(1 for x in sa['boundary'] if x is None)
        for k, vals in sa.items():
            ref = cl197_ref(vals, M2000, k in ('E', 'H', 'Hdel', 'W'))
            chk['cl197_all_fields_%s_%d' % (k, s)] = compare_cl197(ref, st.get(k))
        rf = ratio_fields(sa['H'], sa['E'], sa['Hcomb'], M2000)
        for k, ref in rf.items():
            p = st.get(k) or {}
            chk['cl197_ratio_fields_%s_%d' % (k, s)] = p.get('n') == ref['n'] and absclose(ref['value'], p.get('value')) \
                and pairclose(ref['ci95'], p.get('ci95'))
        g = agg['gate']
        ref = cl197_ref(sa['model_minus_CV'], M2000, False)
        ok_g = g['n'] == ref['n'] and absclose(g['point'], ref['mean'])
        if ref['n'] > 4:
            ok_g &= absclose(g['low'], ref['ci95'][0]) and absclose(g['high'], ref['ci95'][1]) and \
                g['pass'] == bool(ref['ci95'][1] < 0)
        chk['gate_point_both_endpoints_pass_%d' % s] = bool(ok_g)
        chk['boundary_defined_count_%d' % s] = agg['counts']['boundary_defined'] == \
            sum(1 for x in sa['boundary'] if x is not None)
    chk['null_distance_case_exercised'] = nulls > 0 and any(
        any(o['current_distance'] is None for o in co.stage0[w]['outside'] + co.stage0[w]['context']) for w in final)
    return chk


def strict_mean_band(Mfull, v):
    """Addendum strict family: per-draw mean over the finite support with multiplicity; any undefined draw -> None."""
    fin = np.isfinite(v)
    vv = np.where(fin, v, 0.0)
    n = len(v)
    out = np.empty(len(Mfull))
    for b, row in enumerate(Mfull):
        c = np.bincount(row, minlength=n).astype(np.float64)
        cs = float(c[fin].sum())
        if cs == 0:
            return None
        out[b] = float(c @ vv) / cs
    return [float(q) for q in np.quantile(out, [0.025, 0.975])]


# ------------------------------------------------------------------------------------------------ step 1a (F19/F14)
def step1a_all(cfg, run, passers=SEEDS, label=''):
    """Every STEP1A_COMPONENTS row the reference covers, all 20,000 draws: sums, counts, value, defined state; both
    directed ordinary series on the 2,000-row prefix against the joint's recorded comparison."""
    from standin import ref_step1a as RS
    chk = {}
    fin = rd_json(os.path.join(run, 'seed', str(SEEDS[0]), 'FINAL_IDS.json'))['ids']
    ref = RS.compute(cfg, fin, passers=passers)
    n = ref['_n']
    rows = {}
    for r in rd_csv(os.path.join(run, 'joint', 'STEP1A_COMPONENTS.csv')):
        rows[(r['statistic'], r['target'], r['source'], r['epsilon'], r['draw'])] = r
    ok_all, missing = True, 0
    for (stat, B, A, eps), (num, den) in ref['_comps'].items():
        for b in range(len(num)):
            r = rows.get((stat, B, A, eps, str(b)))
            if r is None:
                missing += 1
                ok_all = False
                continue
            defined = den[b] != 0
            ok_all &= absclose(float(r['num_sum']), num[b], TOL * n) and absclose(float(r['den_sum']), den[b], TOL * n) \
                and int(r['num_count']) == n and int(r['den_count']) == n and int(r['defined']) == int(defined)
            if defined:
                ok_all &= absclose(float(r['value']), num[b] / den[b])
            else:
                ok_all &= r['value'] == ''
    keys_prod = {k[:4] for k in rows}
    chk['step1a_every_draw_component%s' % label] = bool(ok_all) and missing == 0
    chk['step1a_component_keys_exact%s' % label] = keys_prod == set(ref['_comps'])
    integ = rd_json(os.path.join(run, 'joint', 'INTEGRITY.json'))
    ok_s = True
    for B in passers:
        for A in ref[str(B)]['sources']:
            pc = integ['prefix_check'].get('%d->%d' % (A, B))
            tr, hb = ref[str(B)]['ordinary']['_series_%d' % A]
            num, den = ref['_comps'][('Q', str(B), str(A), 'original')]
            with np.errstate(divide='ignore', invalid='ignore'):
                o_ratio = np.where(hb != 0, tr / hb, np.nan)
                a_ratio = np.where(den[:2000] != 0, num[:2000] / den[:2000], np.nan)
            ok_s &= pc is not None and pc['defined_state_equal'] is True and pc['draws'] == 2000 and \
                bool(np.array_equal(np.isfinite(o_ratio), np.isfinite(a_ratio))) and \
                float(np.nanmax(np.abs(o_ratio - a_ratio))) <= TOL
    nexp = sum(len(ref[str(B)]['sources']) for B in passers)
    chk['step1a_prefix_series_both_paths%s' % label] = bool(ok_s) and len(integ['prefix_check']) == nexp
    rd = rd_json(os.path.join(run, 'joint', 'READINGS.json'))['step1a']['targets']
    ok_p = True
    for B in SEEDS:
        t, e = rd[str(B)], ref[str(B)]
        ok_p &= absclose(t['ordinary']['T'].get('point'), e['ordinary']['T'])
        for eps in ('0.01', '0.1'):
            ok_p &= absclose(t['eps'][eps]['R']['point'], e['eps'][eps]['R'])
            ok_p &= absclose(t['eps'][eps]['Tprime'].get('point'), e['eps'][eps]['Tprime'])
            ok_p &= absclose(t['eps'][eps]['Sprime'].get('point'), e['eps'][eps]['Sprime'])
        ok_p &= absclose(t['eps']['0.1'].get('S', {}).get('point'), e['eps']['0.1'].get('S'))
    chk['step1a_points_passing_sources_only%s' % label] = bool(ok_p)
    return chk, ref


# ------------------------------------------------------------------------------------------------ W identity (F19)
def w_identity(run, passers=SEEDS):
    arms = {s: rd_csv(os.path.join(run, 'seed', str(s), 'ARM_GAINS.csv')) for s in passers}
    col = lambda s, c: np.array([float(r[c]) for r in arms[s]])
    W1 = np.mean([col(s, 'S_F0_total_mm') - col(s, 'C_eval_minus_S0_mm') for s in passers], axis=0)
    W2 = np.mean([col(s, 'S_F0_total_mm') - col(s, 'N6_F0_total_mm') for s in passers], axis=0)
    W4 = np.mean([col(s, 'N6_F0_total_mm') - col(s, 'C_eval_minus_S0_mm') for s in passers], axis=0)
    n = len(W1)
    M = own_matrix(n)
    C = np.zeros((len(M), n))
    for b, row in enumerate(M):
        C[b] = np.bincount(row, minlength=n)
    d = C @ (W1 - (W2 + W4)) / n
    scene = float(np.max(np.abs(W1 - (W2 + W4))))
    point = abs(math.fsum(W1.tolist()) / n - (math.fsum(W2.tolist()) / n + math.fsum(W4.tolist()) / n))
    rd = rd_json(os.path.join(run, 'joint', 'READINGS.json'))
    ep = rd['endpoints']
    dm1 = C @ W1 / n
    b95 = [float(q) for q in np.quantile(dm1, [.025, .975])]
    return {'W_identity_scene_independent': scene <= TOL, 'W_identity_point_independent': point <= TOL,
            'W_identity_every_draw_independent': float(np.max(np.abs(d))) <= TOL,
            'W1_point_and_both_A95_endpoints': absclose(ep['W1']['point'], math.fsum(W1.tolist()) / n) and
            pairclose(ep['W1']['A95'], b95)}


# ------------------------------------------------------------------------------------------------ arms (F19)
def arms_kernel(cfg, run, code):
    """Independent bound-kernel exercise on identical inputs: this harness assembles the arm inputs itself from the
    cohort files and the synthetic truth, calls cl298_core.score_ext, and compares every arm's per-scene totals and
    increments, C-train and C-eval gains and the per-fold choices with the production products."""
    import adapters as AD
    import analysis_core as ANC
    import cl240_core as C2
    import cl243_core as P
    import cl259_core as K9
    import cl298_core as X8
    import stand_in as SI
    from cl162 import core as PC
    from features import ALL_NAMES, S0_NAMES, assemble
    from womdr.arms import ARMS, strip_choice
    chk = {}
    co = RC.Cohort(cfg)
    _, final = co.eligibility()
    n = len(final)
    hist = {r['scenario_id']: r for r in rd_csv(cfg['history'][0])}
    fold = np.array([int(hashlib.sha256(('womd-fold-v1|' + w).encode('utf-8')).hexdigest(), 16) % 5 for w in final])
    L = np.array([co.meta[w]['L_w'] for w in final])
    idx = np.array([co.meta[w]['superset_index'] for w in final])
    for s in SEEDS:
        s0f = {r['scenario_id']: r for r in rd_csv(cfg['s0_features'][str(s)][0])}
        common = np.array([[float(hist[w][c]) for c in ALL_NAMES[:5]] for w in final])
        ctxm = np.array([[float(hist[w][c]) for c in AD.CTX_CSV_NAMES] for w in final if int(hist[w]['L_w']) >= 1])
        summary = np.array([[float(s0f[w][c]) for c in S0_NAMES] for w in final])
        dev = AD.womd_table(final, fold, common[:, 4], L, idx)
        _, rep = assemble(common, ctxm, summary, dev.repl)
        X = np.full((n, rep.shape[1]), np.nan)
        X[np.flatnonzero(dev.repl)] = rep
        Y0 = np.empty((n, 30, 2))
        acts = {}
        for i, w in enumerate(final):
            z = co.ledger(s, w)
            Y, kk = C2.top1_xy(z['traj'], z['probs'])
            Y0[i] = Y[0]
            if dev.repl[i]:
                acts[i] = {'Y': Y, 'kind': np.asarray(z['a_type']).astype(np.int64),
                           'M6': np.asarray(z['traj'][0])[:, :30, :2].astype(np.float64), 'k0': int(kk[0]), 'row_offset': 0}
        y = np.stack([co.truth[w][1] for w in final])
        E = Y0 - y
        zc = np.load(os.path.join(cfg['cl429']['dir'], 'C_TRAIN_%d.npz' % s))
        external = ANC.CorrectionTable(np.asarray(zc['cuts']), np.asarray(zc['values']))
        donor = K9.first_donor(P.stratum_p3(dev.v0), dev.day, dev.v0, list(dev.window_id), dev.repl)
        res = X8.score_ext(dev, X, Y0, E, acts, donor, PC, SI.scenario_agg, lambda a: ~np.isin(dev.fold, [a]),
                           strict_tables=True, external=external, n6_1se_units=X8.scenario_units, workers=1, chunk=64,
                           log=lambda m: None)
        prod = {r['scenario_id']: r for r in rd_csv(os.path.join(run, 'seed', str(s), 'ARM_GAINS.csv'))}
        ok = list(prod) == list(final)
        G = np.asarray(res.baseline, dtype=np.float64)
        for i, w in enumerate(final):
            r = prod[w]
            ok &= absclose(float(r['C_eval_minus_S0_mm']), G[i]) and \
                absclose(float(r['C_train_minus_S0_mm']), float(res.external[i]))
            for a in ARMS:
                nm = a.replace('|', '_')
                ok &= absclose(float(r['%s_total_mm' % nm]), float(res.totals[a][i])) and \
                    absclose(float(r['%s_increment_mm' % nm]), float(res.increments[a][i]))
        chk['arms_independent_kernel_gains_%d' % s] = bool(ok) and not any(c.endswith('_acted') for c in
                                                                           next(iter(prod.values())))
        agg = rd_json(os.path.join(run, 'seed', str(s), 'SEED_AGGREGATES.json'))['arms']
        mine = json.loads(json.dumps({a: strip_choice(res.per_fold[a]) for a in res.per_fold}))
        chk['arms_independent_kernel_fold_choices_gates_menus_%d' % s] = mine == agg['per_fold']
    return chk


# ------------------------------------------------------------------------------------------------ keyed scorer (F19)
def cl308_kernel_functions(code):
    """CL308's isolated array scorer, executed from its own bound bytes (cl308ref/cl308_kernel.py, 87dd559b)."""
    from cl131 import scoring as SC
    from cl131.model_adapter import top1 as top1_of
    src_path = os.path.join(code, 'cl308ref', 'cl308_kernel.py')
    src = open(src_path, encoding='utf-8').read()
    tree = ast.parse(src)
    keep = [nd for nd in tree.body if isinstance(nd, ast.FunctionDef) and
            nd.name in ('side_record', 'top1_ade_rows', 'prefix_mask', 'n1_scene', 'pseudo_truth_window')]
    ns = {'np': np, 'SC': SC, 'top1_of': top1_of}
    exec(compile(ast.Module(body=keep, type_ignores=[]), src_path, 'exec'), ns)
    return ns


def keyed_scorer(cfg, run, code):
    """Production scoring kernel vs CL308's isolated array scorer on matched synthetic inputs, keyed by
    (scene, action key) and (scene, method, amplitude, q): scorable state, every Top-1 ADE and every signed gain."""
    from womdr.seed_main import bound_modules
    from womdr import scoring as SG
    SCORING, ES, _ = bound_modules(cfg)
    K = cl308_kernel_functions(code)
    co = RC.Cohort(cfg)
    _, final = co.eligibility()
    mask = np.ones(30, dtype=bool)
    chk = {}
    n_keys = 0
    for s in SEEDS:
        ok = True
        prod_acts = {}
        for r in rd_csv(os.path.join(run, 'seed', str(s), 'original', 'actions.csv')):
            prod_acts[(r['window_id'], int(r['a_type']), int(r['o_slot']), int(r['i_index']))] = \
                (float(r['J_top1_mm']), float(r['D_mm']))
        for w in final:
            z = co.ledger(s, w)
            gt = co.truth[w][1]
            Jk = K['top1_ade_rows'](ES, z['traj'], z['probs'], gt, mask)
            sc = SG.score_ledger_window(SCORING, ES, z, w, co.meta[w]['slot_ids'], co.meta[w]['cand_ids'], gt, mask)
            ok &= bool(np.isfinite(Jk).all()) and len(Jk) == len(sc['J'])
            for j in range(len(Jk)):
                key = (w, int(z['a_type'][j]), int(z['o_slot'][j]), int(z['i_index'][j]))
                pj = prod_acts.get(key)
                ok &= pj is not None and float(sc['J'][j]) == float(Jk[j]) and pj[0] == float(Jk[j]) and \
                    absclose(pj[1], float(Jk[0] - Jk[j]))
                n_keys += 1
        chk['keyed_scorer_original_%d' % s] = bool(ok)
        ns = {}
        for r in rd_csv(os.path.join(run, 'seed', str(s), 'NOISE_SCORES.csv')):
            ns[(r['window_id'], r['method'], float(r['delta_m']), int(r['q']))] = (float(r['J_top1_mm']), float(r['gain_mm']))
        okn, cnt = True, 0
        for w in final:
            zo = co.ledger(s, w)
            J0 = float(K['top1_ade_rows'](ES, zo['traj'][:1], zo['probs'][:1], co.truth[w][1], mask)[0])
            for method in ('N1', 'N1b'):
                for ai, amp in enumerate((0.1, 0.3, 1.0, 3.0)):
                    zn = co.noise(s, method, ai, w)
                    if zn is None:
                        continue
                    Jn = K['top1_ade_rows'](ES, zn['traj'], zn['probs'], co.truth[w][1], mask)
                    for q, jj in enumerate(Jn):
                        p = ns.get((w, method, amp, q))
                        okn &= p is not None and p[0] == float(jj) and absclose(p[1], J0 - float(jj))
                        cnt += 1
        chk['keyed_scorer_noise_rows_%d' % s] = bool(okn) and cnt == len(ns)
    chk['keyed_scorer_keys_compared'] = n_keys > 0
    n2_keys = 0
    for s in SEEDS:
        for ei in range(2):
            prod = {}
            for r in rd_csv(os.path.join(run, 'seed', str(s), 'eps%d' % ei, 'actions.csv')):
                prod[(r['window_id'], int(r['a_type']), int(r['o_slot']), int(r['i_index']))] = \
                    (float(r['J_top1_mm']), float(r['D_mm']))
            ok, keys = True, set()
            for w in final:
                zn = co.noise(s, 'N2', ei, w)
                gt = co.truth[w][1]
                Jk = K['top1_ade_rows'](ES, zn['traj'], zn['probs'], gt, mask)
                native = [j for j in range(len(Jk)) if int(zn['a_type'][j]) == 0]
                ok &= len(native) == 1 and native[0] == 0 and bool(np.isfinite(Jk).all())   # scorable, own S0' first
                for j in range(len(Jk)):
                    key = (w, int(zn['a_type'][j]), int(zn['o_slot'][j]), int(zn['i_index'][j]))
                    keys.add(key)
                    p = prod.get(key)
                    ok &= p is not None and p[0] == float(Jk[j]) and absclose(p[1], float(Jk[0] - Jk[j]))
                    n2_keys += 1
            chk['keyed_scorer_N2_eps%d_%d' % (ei, s)] = bool(ok) and keys == set(prod)
    chk['keyed_scorer_N2_keys_compared'] = n2_keys > 0
    return chk


# ------------------------------------------------------------------------------------------------ run records (F1/F11/F12)
def run_records(run, release=None):
    chk = {}
    st = rd_json(os.path.join(run, 'run', 'STATUS.json'))['seeds']
    ok = True
    for s in SEEDS:
        e = st.get(str(s)) or {}
        mp = os.path.join(run, 'seed', str(s), 'SHA256SUMS.txt')
        ok &= e.get('state') == 'complete' and os.path.exists(mp) and \
            hashlib.sha256(open(mp, 'rb').read()).hexdigest() == e.get('products_sha256')
        acc = [json.loads(x) for x in open(os.path.join(run, 'run', 'ACCESS_%d.jsonl' % s), encoding='utf-8')]
        ok &= len(acc) == 1 and acc[0]['seed'] == s and acc[0]['attempt'] == 1
    chk['run_status_three_complete_products_bound_one_access_each'] = bool(ok)
    chk['no_per_seed_release_copies'] = not any(f.startswith('RELEASE_') for f in os.listdir(os.path.join(run, 'run')))
    if release is not None:
        rr = rd_json(os.path.join(run, 'run', 'RELEASE.json'))
        chk['run_release_record_once_by_first_seed'] = rr['release_sha256'] == release[1] and \
            rr['recorded_by_seed'] == SEEDS[0]
    return chk


def row_projections(run):
    """Item 4: R2 medians on rows 028 / 033 (F95 median band), none left on 026 / 032; row 002 counts all windows when
    the registered criterion holds; row 007 carries the gate state."""
    res = rd_csv(os.path.join(run, 'joint', 'RESULTS.csv'))
    chk = {}
    for s in SEEDS:
        st = rd_json(os.path.join(run, 'seed', str(s), 'SEED_AGGREGATES.json'))
        it = st['items_1_8']
        for row, key in (('028', 'R2'), ('033', 'holdout_R2')):
            r = [x for x in res if x['row'] == row and x['scope'] == str(s) and x['quantity'] == '%s median' % key]
            v = it.get(key) or {}
            chk['row%s_%s_median_band_%d' % (row, key, s)] = len(r) == 1 and \
                absclose(float(r[0]['point']), v['median']) and absclose(float(r[0]['low']), v['median_ci95'][0]) and \
                absclose(float(r[0]['high']), v['median_ci95'][1]) and r[0]['level'] == 'F95 median'
        chk['no_R2_median_on_026_032_%d' % s] = not [x for x in res if x['row'] in ('026', '032') and x['scope'] == str(s)
                                                     and x['quantity'].split('|')[-1] in ('median', 'q25', 'q75')]
        r2 = [x for x in res if x['row'] == '002' and x['scope'] == str(s)]
        W = st['receipts']['controls']['repeat_forward']['counts'][1]
        chk['row002_passing_count_is_all_windows_%d' % s] = len(r2) == 1 and int(float(r2[0]['point'])) == W and \
            r2[0]['status'] == 'pass'
        r7 = [x for x in res if x['row'] == '007' and x['scope'] == str(s)]
        g = st['gate']
        chk['row007_gate_state_%d' % s] = len(r7) == 1 and r7[0]['status'] == ('pass' if g['pass'] else 'fail') and \
            int(r7[0]['support']) == g['n']
    return chk


def small_gate_support(cfg, run):
    """Item 3: CV-supported pairs <= 4 -> the seed writes the gate without endpoints; the joint completes and row 007
    keeps n and the gate state with empty endpoints."""
    chk = {}
    res = rd_csv(os.path.join(run, 'joint', 'RESULTS.csv'))
    for s in SEEDS:
        g = rd_json(os.path.join(run, 'seed', str(s), 'SEED_AGGREGATES.json'))['gate']
        r7 = [x for x in res if x['row'] == '007' and x['scope'] == str(s)]
        chk['small_gate_suppressed_in_seed_%d' % s] = g['n'] <= 4 and g.get('suppressed_small_cell') is True and \
            'low' not in g and 'high' not in g and isinstance(g.get('pass'), bool)
        chk['small_gate_row007_no_endpoints_%d' % s] = len(r7) == 1 and r7[0]['low'] == '' and r7[0]['high'] == '' and \
            r7[0]['status'] in ('pass', 'fail') and int(r7[0]['support']) == g['n']
    chk['small_gate_joint_completed'] = os.path.exists(os.path.join(run, 'joint', 'DONE'))
    return chk


def tiny_final_set(cfg, run, threshold=False):
    """Item 3: with n <= the small-cell threshold every joint-path pooled point/band and every step-1a value is
    suppressed before the first write (threshold=True: the production joint ran with the threshold raised above n)."""
    chk = {}
    fin = rd_json(os.path.join(run, 'seed', str(SEEDS[0]), 'FINAL_IDS.json'))
    chk['tiny_branch_condition'] = threshold or fin['n'] <= 4
    chk['tiny_joint_completed'] = os.path.exists(os.path.join(run, 'joint', 'DONE'))
    res = rd_csv(os.path.join(run, 'joint', 'RESULTS.csv'))
    pooled = [x for x in res if x['scope'] == 'pooled' and x['row'] in ('209', '210', '213', '219', '232', '233', '234',
                                                                         '235', '224', '225', '226', '227')]
    rd0 = rd_json(os.path.join(run, 'joint', 'READINGS.json'))
    chk['tiny_pooled_rows_no_point_or_band'] = bool(pooled) and all(
        x['point'] == '' and x['low'] == '' and x['high'] == '' for x in pooled)
    if rd0['census']['n_passing'] >= 2:                      # the suppression, not the passer count, removed them
        chk['tiny_pooled_rows_marked_small_cell'] = all('suppressed_small_cell' in (x['status'] + x['note'])
                                                        for x in pooled)
    comps = rd_csv(os.path.join(run, 'joint', 'STEP1A_COMPONENTS.csv'))
    chk['tiny_step1a_components_suppressed'] = len(comps) == 1 and comps[0]['reason'] == 'suppressed_small_cell' and \
        comps[0]['num_sum'] == '' and comps[0]['value'] == ''
    rd = rd_json(os.path.join(run, 'joint', 'READINGS.json'))
    chk['tiny_step1a_targets_suppressed'] = all(rd['step1a']['targets'][str(s)].get('suppressed_small_cell') is True and
                                                'eps' not in rd['step1a']['targets'][str(s)] for s in SEEDS)
    chk['tiny_endpoints_NA'] = all(v.get('point') is None for v in rd['endpoints'].values())
    return chk


def row158_independent(run):
    """Row 158: every registered key enumerated here independently, mean of three or explicit NA."""
    r = rd_json(os.path.join(run, 'joint', 'READINGS.json'))
    agg = {s: rd_json(os.path.join(run, 'seed', str(s), 'SEED_AGGREGATES.json')) for s in SEEDS}
    tm = r['three_seed_means']

    def val(rec, stat):
        v = (rec or {}).get(stat)
        if isinstance(v, dict):
            v = v.get('point')
        return v if isinstance(v, (int, float)) and not isinstance(v, bool) else None
    want = {}
    for m in ('N1', 'N1b'):
        for amp in ('0.1', '0.3', '1', '3'):
            for stat in ('P_bar', 'signed_gain', 'worst_loss', 'rho', 'P_vs_H_spearman_replaceable', 'aligned_max'):
                want['search|%s|%s|%s' % (m, amp, stat)] = [val(agg[s]['noise']['search']['%s|%s' % (m, amp)], stat)
                                                            for s in SEEDS]
    for eps in ('0.01', '0.1'):
        for stat in ('R', 'H_vs_Hprime_spearman', 'within_D_agreement', 'D_agreement_exclusions', 'same_winner_fraction',
                     'native_error_change', 'Hprime_over_H'):
            want['N2|%s|%s' % (eps, stat)] = [val(r['n2']['%d|%s' % (s, eps)], stat) for s in SEEDS]
        for stat in ('R', 'Tprime', 'Sprime', 'Hprime_over_H') + (('S',) if eps == '0.1' else ()):
            want['step1a|%s|%s' % (eps, stat)] = [val(r['step1a']['targets'][str(s)]['eps'][eps], stat) for s in SEEDS]
    want['step1a|ordinary|T'] = [val(r['step1a']['targets'][str(s)]['ordinary'], 'T') for s in SEEDS]
    ok = set(tm) == set(want)
    scalar_keys = 0
    for k, v in want.items():
        got = tm.get(k) or {}
        if all(x is not None for x in v):
            ok &= absclose(got.get('mean'), sum(v) / 3)
        else:
            ok &= got.get('mean') is None and got.get('status') == 'NA'
        scalar_keys += 'spearman' in k or 'Hprime_over_H' in k
    return {'row158_registered_keys_mean_or_NA': bool(ok), 'row158_scalar_statistics_included': scalar_keys >= 4}
