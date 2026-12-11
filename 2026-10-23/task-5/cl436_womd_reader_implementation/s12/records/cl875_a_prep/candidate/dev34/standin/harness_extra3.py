"""Third batch: CL168 rows 056-072 and N2 rows 144-145 by own enumeration on the synthetic cohort.

Own arithmetic through standin.ref_core / ref_step1a only; production values are read from the base run (pair/*/WRAPPER_VALUES
.json and joint/READINGS.json) as the objects under test. Nothing here imports a production (womdr) module.
"""
import json
import math
import os

import numpy as np

from standin import ref_core as RC
from standin import ref_step1a as RS

SEEDS = (20261006, 20261007, 20261008)
PAIRS = ((SEEDS[0], SEEDS[1]), (SEEDS[0], SEEDS[2]), (SEEDS[1], SEEDS[2]))
TOL = 1e-9


def rd_json(p):
    with open(p, encoding='utf-8') as f:
        return json.load(f)


def close(a, b, tol=TOL):
    if a is None or b is None:
        return a is None and b is None
    return abs(float(a) - float(b)) <= tol                    # absolute (supplement 02 finding 18)


def scene(co, s, w, kind='original', eps=None):
    """Own per-scene oracle record for one ledger: swap D in ledger order, deletion D by slot, winners, H, Hdel, J0."""
    z, J = RS.scene_scores(co, s, w, kind, eps)
    L = co.meta[w]['L_w']
    D = J[0] - J
    sw = [j for j in range(len(J)) if int(z['a_type'][j]) == 2]
    de = sorted([j for j in range(len(J)) if int(z['a_type'][j]) == 1], key=lambda j: int(z['o_slot'][j]))
    Ds = np.array([D[j] for j in sw])
    Dd = np.array([D[j] for j in de]) if L >= 1 else np.array([])
    dstar = None
    if len(Dd) and Dd.max() > 0:
        dstar = int(z['o_slot'][de[int(np.flatnonzero(Dd == Dd.max())[0])]])
    return {'z': z, 'J': J, 'D': D, 'Ds': Ds, 'H': max(0.0, float(Ds.max())) if len(Ds) else 0.0,
            'Hdel': max(0.0, float(Dd.max())) if len(Dd) else 0.0, 'a': RS.winner(z, J, co.meta[w]['cand_ids']),
            'dstar': dstar, 'del_by_slot': {int(z['o_slot'][j]): float(D[j]) for j in de}, 'L': L}


def cl168_values(co, final, S, T, m_mm):
    n = len(final)
    v = {}
    rep = [w for w in final if co.meta[w]['L_w'] >= 1]
    rho = [RC.spearman(S[w]['Ds'], T[w]['Ds']) for w in rep]
    ok = [x for x in rho if x is not None]
    v['T2|mean'] = math.fsum(ok) / len(ok) if ok else None
    v['T2|excluded'] = sum(1 for x in rho if x is None)
    v['T4|both_abstain'] = sum(1 for w in rep if S[w]['a'] is None and T[w]['a'] is None)
    v['T4|same'] = sum(1 for w in rep if S[w]['a'] is not None and S[w]['a'] == T[w]['a'])
    v['T4|same_incl_abstain'] = v['T4|same'] + v['T4|both_abstain']
    for d, src, dst in (('st', S, T), ('ts', T, S)):
        g = [RS.gain_at(dst[w]['z'], dst[w]['J'], src[w]['a']) for w in final]
        v['T3|%s|mean' % d] = math.fsum(g) / n
        hb = math.fsum(dst[w]['H'] for w in final) / n
        v['T3|%s|Hbar_dst' % d] = hb
        v['T3|%s|ratio' % d] = (v['T3|%s|mean' % d] / hb) if hb != 0 else None
        gs = [RS.gain_at(dst[w]['z'], dst[w]['J'], src[w]['a']) for w in final if src[w]['a'] is not None]
        v['T4|%s|>m' % d] = sum(1 for x in gs if x > m_mm)
        v['T4|%s|<-m' % d] = sum(1 for x in gs if x < -m_mm)
        v['T4|%s|within' % d] = sum(1 for x in gs if -m_mm <= x <= m_mm)
        v['T4|%s|eq_m' % d] = sum(1 for x in gs if abs(x) == m_mm)
        gd = [dst[w]['del_by_slot'][src[w]['dstar']] if src[w]['dstar'] is not None else 0.0 for w in final]
        v['T4|%s|gd_mean' % d] = math.fsum(gd) / n
        hd = math.fsum(dst[w]['Hdel'] for w in final) / n
        v['T4|%s|Hdel_dst' % d] = hd
        v['T4|%s|gd_ratio' % d] = (v['T4|%s|gd_mean' % d] / hd) if hd != 0 else None
    x = np.array([abs(S[w]['J'][0] - T[w]['J'][0]) for w in final])
    v['T4|absdJ0|scene'] = math.fsum(x.tolist()) / n
    v['T4|absdJ0|wmean'] = float(np.mean(x))
    v['T4|absdJ0|median'] = float(np.median(x))
    return v


def extra_checks3(cfg, run):
    out = {'Pair': {}, 'Noise': {}}
    co = RC.Cohort(cfg)
    _, final = co.eligibility()
    rd = rd_json(os.path.join(run, 'joint', 'READINGS.json'))
    m_mm = rd['thresholds']['m_mm']
    sc = {s: {w: scene(co, s, w) for w in final} for s in SEEDS}
    keys = ('T2|mean', 'T2|excluded', 'T4|both_abstain', 'T4|same_incl_abstain', 'T3|st|Hbar_dst', 'T3|ts|Hbar_dst',
            'T3|st|ratio', 'T3|ts|ratio', 'T4|st|>m', 'T4|st|<-m', 'T4|st|within', 'T4|st|eq_m', 'T4|ts|>m',
            'T4|ts|<-m', 'T4|ts|within', 'T4|ts|eq_m', 'T4|st|gd_mean', 'T4|ts|gd_mean', 'T4|st|Hdel_dst',
            'T4|ts|Hdel_dst', 'T4|st|gd_ratio', 'T4|ts|gd_ratio', 'T4|absdJ0|scene', 'T4|absdJ0|wmean',
            'T4|absdJ0|median')
    for a, b in PAIRS:
        got = rd_json(os.path.join(run, 'pair', '%d_%d_cl168' % (a, b), 'WRAPPER_VALUES.json'))['values']
        mine = cl168_values(co, final, sc[a], sc[b], m_mm)
        for k in keys:
            if isinstance(mine[k], int) and not isinstance(mine[k], bool):
                out['Pair']['CL168_%s_%d_%d' % (k, a, b)] = got.get(k) == mine[k]
            else:
                out['Pair']['CL168_%s_%d_%d' % (k, a, b)] = close(mine[k], got.get(k))
    # N2 rows 144-145: within-scene D agreement and exclusions, original -> perturbed, per seed and amplitude
    for s in SEEDS:
        for ei, eps in enumerate((0.01, 0.1)):
            P = {w: scene(co, s, w, 'n2', ei) for w in final}
            rho = [RC.spearman(sc[s][w]['Ds'], P[w]['Ds']) for w in final if co.meta[w]['L_w'] >= 1]
            ok = [x for x in rho if x is not None]
            r2 = rd['n2']['%d|%g' % (s, eps)]
            out['Noise']['N2_within_D_agreement_%d_%g' % (s, eps)] = \
                close((float(np.mean(ok)) if ok else None), r2['within_D_agreement']['point']) and \
                r2['within_D_agreement']['support'] == len(ok)
            out['Noise']['N2_D_exclusions_%d_%g' % (s, eps)] = r2['D_agreement_exclusions']['point'] == \
                sum(1 for x in rho if x is None)
    return out
