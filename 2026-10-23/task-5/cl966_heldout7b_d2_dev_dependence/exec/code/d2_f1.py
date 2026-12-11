"""CL966 script 2: F1 descriptive dependence diagnostic (F1_SPEC_v1 sections 2-7, RULINGS 2026-11-02 14:40, dispatch
CL966 section 2) on the day table written by script 1.  Reads no label, no result file other than the day table.

Scopes: each system separately, and the three-system mean (days present for all three systems; the three day
contributions averaged day by day first; the mean scope is the reviewer's addition, dispatch section 2 bullet 2).
Schemes (global, unstratified): 2A literal vehicle-ID clusters, 2B literal date clusters, day reference (vehicle-days).
  Each scheme of each scope gets a fresh numpy Generator(PCG64(20261021)); one index matrix
  Generator.integers(0, G, size=(10000, G)) per scheme, shared by the four thetas.
  replicate mean = sum of the day contributions of all drawn clusters (with multiplicity) / number of day instances drawn.
SE = sample standard deviation (ddof = 1) of the 10,000 replicate means.  DE_veh = SE_2A^2 / SE_day^2,
DE_date = SE_2B^2 / SE_day^2 ("descriptive variance ratio under this resampling design").
NA (with reason), nothing dropped, redrawn or zero-filled: global effective clusters < 2; non-finite input or replicate;
SE zero or non-finite; DE denominator not positive.  One scheme's NA does not change another scheme's result.
2E: leave out one literal vehicle ID (all its days) or one date (all its days); recompute the day-equal mean; range of
the change and the unit with the largest absolute change (first in UTF-8 order on ties).  Not a confidence interval.
Cluster map: vehicle_day "DATE_VEH" split at the first '_' (date, vehicle), the rule of f1_facts/f1_cluster_structure.py;
analysis group = city_stratum, with the stratum '未认证' as the group '城市未知组' (f1_cluster_structure.json "note").
The map is checked against f1_cluster_structure.json (group sizes, clusters per group, clusters spanning groups):
mismatch -> rc 6, nothing computed.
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

THETAS = ('theta1', 'theta2', 'theta3', 'theta4')
SYSTEMS = ('20261006', '20261007', '20261008')
SEED = 20261021
B_DEFAULT = 10000
UNKNOWN_STRATUM, UNKNOWN_GROUP = '未认证', '城市未知组'
BOSTON_DISCLOSURE = 'Boston 仅 1 辆车；本结果不增加该城市的独立车辆证据，也不提供 Boston 特定的依赖估计。'
NAME_DE = '本重抽设计下的描述性方差比'
NOTE_COMPOSITION = '不按分析组份额合成；各组构成随 replicate 波动，这是本设计的特征。'
NOTE_2E = '2E 是留一影响范围，不是置信区间。'
NOTE_UNKNOWN = ('城市未知组保留，不猜城市、不删除；unauthenticated_test_archive 是来源状态，不是城市名。')


def ukey(s):
    return s.encode('utf-8')


def group_of(stratum):
    return UNKNOWN_GROUP if stratum == UNKNOWN_STRATUM else stratum


def split_vd(vd):
    date, veh = vd.split('_', 1)
    return date, veh


def read_day_table(path):
    with open(path, newline='', encoding='utf-8') as f:
        rows = list(csv.DictReader(f))
    tab = {}
    for r in rows:
        tab.setdefault(r['system'], {})[r['vehicle_day']] = (r['city_stratum'], [float(r[t]) for t in THETAS])
    return tab


def mapping_facts(vds, city):
    """The f1_cluster_structure.json quantities recomputed from the vehicle-day names and strata."""
    grp = {vd: group_of(city[vd]) for vd in vds}
    groups = sorted(set(grp.values()), key=ukey)
    out = {'group_vehicle_day_counts': {g: sum(1 for vd in vds if grp[vd] == g) for g in groups},
           'within_group_cluster_counts': {g: {'vehicle_days': sum(1 for vd in vds if grp[vd] == g),
                                               'vehicles': len({split_vd(vd)[1] for vd in vds if grp[vd] == g}),
                                               'dates': len({split_vd(vd)[0] for vd in vds if grp[vd] == g})}
                                           for g in groups}}
    dates = sorted({split_vd(vd)[0] for vd in vds}, key=ukey)
    vehs = sorted({split_vd(vd)[1] for vd in vds}, key=ukey)
    out['clusters_spanning_groups'] = {
        'dates': [d for d in dates if len({grp[vd] for vd in vds if split_vd(vd)[0] == d}) > 1],
        'vehicles': [v for v in vehs if len({grp[vd] for vd in vds if split_vd(vd)[1] == v}) > 1]}
    return out


def clusters(vds, scheme):
    """vds in UTF-8 order; returns (cluster keys, list of member row index arrays)."""
    if scheme == 'day':
        key = {vd: vd for vd in vds}
    elif scheme == '2A':
        key = {vd: split_vd(vd)[1] for vd in vds}
    elif scheme == '2B':
        key = {vd: split_vd(vd)[0] for vd in vds}
    else:
        raise ValueError(scheme)
    keys = sorted(set(key.values()), key=ukey)
    members = [np.array([j for j, vd in enumerate(vds) if key[vd] == k], dtype=np.int64) for k in keys]
    return keys, members


def replicate_means(X, members, idx):
    """X (N, K) day contributions; members per cluster; idx (B, G) drawn cluster indices.
    Replicate mean = sum of all day contributions of the drawn clusters (with multiplicity) / drawn day instances."""
    T = np.stack([X[m].sum(axis=0) for m in members])            # (G, K) cluster sums
    n = np.array([len(m) for m in members], dtype=np.float64)    # (G,) cluster sizes in days
    return T[idx].sum(axis=1) / n[idx].sum(axis=1)[:, None]


def draw(G, B, seed):
    rng = np.random.Generator(np.random.PCG64(seed))
    idx = rng.integers(0, G, size=(B, G))
    rec = {'bit_generator': 'PCG64', 'seed': seed, 'fresh_generator': True, 'G': G, 'B': B,
           'draw': 'Generator.integers(0, G, size=(B, G)), row b = replicate b',
           'index_sha256': hashlib.sha256(np.ascontiguousarray(idx, dtype='<i8').tobytes()).hexdigest(),
           'state_after': str(rng.bit_generator.state['state']['state'])}
    return idx, rec


def run_scheme(X, members, B, seed):
    """Returns (per-theta results, stream record).  Nothing is dropped: a non-finite replicate makes that theta NA."""
    G = len(members)
    res = {}
    if G < 2:
        for k, th in enumerate(THETAS):
            res[th] = {'se': None, 'na': 'global effective clusters < 2 (G = %d)' % G}
        return res, {'G': G, 'drawn': False}
    idx, srec = draw(G, B, seed)
    reps = replicate_means(X, members, idx)
    for k, th in enumerate(THETAS):
        col = X[:, k]
        if not np.isfinite(col).all():
            res[th] = {'se': None, 'na': 'non-finite input (%d day values)' % int(np.sum(~np.isfinite(col)))}
            continue
        r = reps[:, k]
        nf = int(np.sum(~np.isfinite(r)))
        if nf:
            res[th] = {'se': None, 'na': 'non-finite replicate (%d of %d)' % (nf, B), 'replicates': B}
            continue
        se = float(np.std(r, ddof=1))
        if not math.isfinite(se) or se == 0.0:
            res[th] = {'se': None, 'na': 'SE zero or non-finite (%r)' % se, 'replicates': B}
            continue
        res[th] = {'se': se, 'na': None, 'replicates': B, 'replicate_mean_of_means': float(np.mean(r))}
    return res, srec


def leave_one_out(X, vds, point, scheme):
    keys, members = clusters(vds, scheme)
    out = {}
    for k, th in enumerate(THETAS):
        if not np.isfinite(X[:, k]).all():
            out[th] = {'na': 'non-finite input'}
            continue
        ch = []
        for key, m in zip(keys, members):
            keep = np.ones(len(vds), dtype=bool)
            keep[m] = False
            if not keep.any():
                ch.append((key, None, None))
                continue
            est = math.fsum(X[keep, k].tolist()) / int(keep.sum())
            ch.append((key, est, est - point[th]))
        good = [c for c in ch if c[2] is not None]
        if not good:
            out[th] = {'na': 'no unit leaves a non-empty set'}
            continue
        big = max(good, key=lambda c: abs(c[2]))                  # first maximum in UTF-8 key order
        out[th] = {'units': len(keys), 'change_min': min(c[2] for c in good), 'change_max': max(c[2] for c in good),
                   'estimate_min': min(c[1] for c in good), 'estimate_max': max(c[1] for c in good),
                   'max_influence_unit': big[0], 'max_influence_change': big[2],
                   'units_leaving_empty_set': [c[0] for c in ch if c[2] is None]}
    return out


def analyse_scope(X, vds, city, B, seed):
    N = len(vds)
    point = {th: (math.fsum(X[:, k].tolist()) / N if np.isfinite(X[:, k]).all() else None)
             for k, th in enumerate(THETAS)}
    sch, streams = {}, {}
    for scheme in ('2A', '2B', 'day'):
        _, members = clusters(vds, scheme)
        sch[scheme], streams[scheme] = run_scheme(X, members, B, seed)       # fresh generator per scheme
        if scheme == '2A':
            for th in THETAS:
                sch[scheme][th]['fixed_disclosure'] = BOSTON_DISCLOSURE
    de = {}
    for th in THETAS:
        dd = sch['day'][th]['se']
        for name, scheme in (('DE_veh', '2A'), ('DE_date', '2B')):
            sn = sch[scheme][th]['se']
            if dd is None or not (dd * dd > 0.0) or not math.isfinite(dd * dd):
                r = {'value': None, 'na': 'DE denominator not positive or day-reference SE NA (%s)'
                     % sch['day'][th]['na']}
            elif sn is None:
                r = {'value': None, 'na': 'numerator SE NA (%s: %s)' % (scheme, sch[scheme][th]['na'])}
            else:
                v = (sn * sn) / (dd * dd)
                r = {'value': v, 'na': None} if math.isfinite(v) else {'value': None, 'na': 'non-finite ratio'}
            r['name'] = NAME_DE
            if name == 'DE_veh':
                r['fixed_disclosure'] = BOSTON_DISCLOSURE
            de.setdefault(th, {})[name] = r
    loo = {'vehicle': leave_one_out(X, vds, point, '2A'), 'date': leave_one_out(X, vds, point, '2B')}
    unk = [j for j, vd in enumerate(vds) if group_of(city[vd]) == UNKNOWN_GROUP]
    unknown = {'group': UNKNOWN_GROUP, 'n_vehicle_days': len(unk), 'vehicle_days': [vds[j] for j in unk],
               'note': NOTE_UNKNOWN, 'per_theta': {}}
    for k, th in enumerate(THETAS):
        vals = X[unk, k].tolist()
        unknown['per_theta'][th] = {'group_mean': (math.fsum(vals) / len(vals)) if vals else None,
                                    'contribution_to_point': math.fsum(vals) / N}
    return {'n_vehicle_days': N, 'points': point, 'schemes': sch, 'DE': de, '2E': loo, 'city_unknown': unknown,
            'streams': streams}


def scope_matrices(tab):
    out = {}
    for sc in SYSTEMS:
        vds = sorted(tab[sc], key=ukey)
        out[sc] = (vds, {vd: tab[sc][vd][0] for vd in vds}, np.array([tab[sc][vd][1] for vd in vds], dtype=np.float64))
    common = sorted(set.intersection(*[set(tab[sc]) for sc in SYSTEMS]), key=ukey)
    Xm = np.array([[math.fsum(tab[sc][vd][1][k] for sc in SYSTEMS) / 3.0 for k in range(4)] for vd in common],
                  dtype=np.float64)
    out['mean3'] = (common, {vd: tab[SYSTEMS[0]][vd][0] for vd in common}, Xm)
    return out


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument('--day-table', required=True)
    ap.add_argument('--facts', required=True, help='f1_facts/f1_cluster_structure.json (b7ad2b86...)')
    ap.add_argument('--out', required=True)
    ap.add_argument('--replicates', type=int, default=B_DEFAULT)
    ap.add_argument('--seed', type=int, default=SEED)
    a = ap.parse_args(argv)
    os.makedirs(a.out, exist_ok=False)
    t0 = time.strftime('%Y-%m-%dT%H:%M:%S%z')
    with open(a.day_table, 'rb') as f:
        tsha = hashlib.sha256(f.read()).hexdigest()
    with open(a.facts, 'rb') as f:
        fb = f.read()
    facts = json.loads(fb.decode('utf-8'))
    tab = read_day_table(a.day_table)
    mats = scope_matrices(tab)
    vds, city, _ = mats[SYSTEMS[0]]
    mine = mapping_facts(vds, city)
    mcheck = {k: {'observed': mine[k], 'expected': facts[k], 'pass': mine[k] == facts[k]} for k in mine}
    for sc in SYSTEMS[1:] + ('mean3',):
        mcheck['same_days_and_strata_' + sc] = {'pass': mats[sc][0] == vds and mats[sc][1] == city}
    res = {'inputs': {'day_table': a.day_table, 'day_table_sha256': tsha, 'facts': a.facts,
                      'facts_sha256': hashlib.sha256(fb).hexdigest(), 'replicates': a.replicates, 'seed': a.seed,
                      'numpy': np.__version__, 'start': t0},
           'mapping_check': mcheck,
           'notes': {'DE_name': NAME_DE, 'composition': NOTE_COMPOSITION, '2E': NOTE_2E,
                     'mean3': 'three-system mean scope: added by the reviewer session (dispatch CL966 section 2), '
                              'to be confirmed at the gate'}}
    if not all(v['pass'] for v in mcheck.values()):
        res['stop'] = 'cluster map differs from f1_cluster_structure.json; nothing computed'
        with open(os.path.join(a.out, 'f1_results.json'), 'w', encoding='utf-8') as f:
            json.dump(res, f, indent=1, ensure_ascii=False, sort_keys=True)
        print('[d2_f1] STOP rc=6 cluster map mismatch', file=sys.stderr)
        return 6
    res['scopes'] = {}
    for sc in SYSTEMS + ('mean3',):
        v, c, X = mats[sc]
        res['scopes'][sc] = analyse_scope(X, v, c, a.replicates, a.seed)
    res['inputs']['end'] = time.strftime('%Y-%m-%dT%H:%M:%S%z')
    with open(os.path.join(a.out, 'f1_results.json'), 'w', encoding='utf-8') as f:
        json.dump(res, f, indent=1, ensure_ascii=False, sort_keys=True, allow_nan=True)
        f.write('\n')
    with open(os.path.join(a.out, 'f1_summary.csv'), 'w', newline='', encoding='utf-8') as f:
        w = csv.writer(f, lineterminator='\n')
        w.writerow(['scope', 'theta', 'point', 'SE_2A', 'SE_2B', 'SE_day', 'DE_veh', 'DE_date', 'NA_reasons',
                    '2E_vehicle_change_min', '2E_vehicle_change_max', '2E_vehicle_max_unit',
                    '2E_date_change_min', '2E_date_change_max', '2E_date_max_unit', 'fixed_disclosure_2A_DE_veh'])
        for sc, R in res['scopes'].items():
            for th in THETAS:
                S = R['schemes']
                nas = '; '.join('%s: %s' % (k, x) for k, x in (('2A', S['2A'][th]['na']), ('2B', S['2B'][th]['na']),
                                                               ('day', S['day'][th]['na']),
                                                               ('DE_veh', R['DE'][th]['DE_veh']['na']),
                                                               ('DE_date', R['DE'][th]['DE_date']['na'])) if x)
                lv, ld = R['2E']['vehicle'][th], R['2E']['date'][th]
                w.writerow([sc, th, repr(R['points'][th]), repr(S['2A'][th]['se']), repr(S['2B'][th]['se']),
                            repr(S['day'][th]['se']), repr(R['DE'][th]['DE_veh']['value']),
                            repr(R['DE'][th]['DE_date']['value']), nas,
                            repr(lv.get('change_min')), repr(lv.get('change_max')), lv.get('max_influence_unit'),
                            repr(ld.get('change_min')), repr(ld.get('change_max')), ld.get('max_influence_unit'),
                            BOSTON_DISCLOSURE])
    with open(os.path.join(a.out, 'DONE'), 'w', encoding='utf-8') as f:
        f.write('rc 0\n')
    print('[d2_f1] done rc=0', file=sys.stderr)
    return 0


if __name__ == '__main__':
    sys.exit(main())
