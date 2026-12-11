"""Development adapter: CL900 storage and comparison conventions, outside production."""

import csv
import hashlib
import json
import math
import sys
from collections import defaultdict
from pathlib import Path

import numpy as np

from bands import allocate_bundles, cluster_band, day_band, paired_mean, point, signature
from displacement import GEOMETRY_TOL, SYSTEMS, Windows, group_geometry, mean_description, use_group
from postlabel import close


REFERENCE = '964f38de99f92ded95f75e06a20abc04fa6bc73b4616a5119b1dde221155cff8'
POLICY = 'S-PI-med'
CODE = Path('/home/thsxw/cl131/policy_pipeline_v1_2_cl224/supp01/code')
FEATURES = Path('/home/thsxw/cl131/policy_pipeline_v1_0/features')
CODE_SHA = {'cl162/core.py': '933547dfeb81e5cd035ca8416772cae0f255fd37bece3e6b106a4d9cad1b6a60',
            'cl162/report.py': '96f859966533474638c144a3a2a90a2e8dcce50582d58d50c41f5d889c70c2fa',
            'inputs/stat_inference.py': 'f102a34b8bc02e156a229cf4bc926c5401947efbba14ce254ff9701d061a89df'}


def exact(label, observed, expected):
    if observed != expected:
        raise ValueError(f'{label}: observed {observed!r}; expected {expected!r}')
    return {'observed': observed, 'expected': expected}


def compare(label, observed, expected, tolerance):
    error = abs(observed - expected)
    if not error <= tolerance:
        raise ValueError(f'{label}: observed {observed!r}; expected {expected!r}; tolerance {tolerance}')
    return {'observed': observed, 'expected': expected, 'error': error, 'tolerance': tolerance}


def bytes_of(path, expected):
    data = path.read_bytes()
    exact(str(path), hashlib.sha256(data).hexdigest(), expected)
    return data


def read_csv(path, expected=None):
    if expected is not None:
        bytes_of(path, expected)
    with path.open(encoding='utf-8', newline='') as f:
        return list(csv.DictReader(f))


def comparisons(s, term, point_v, day, ref, counts, ratios):
    result = {'n': exact(f'{s}/n', counts, ref['n'])}
    for k, ref_k in (('pi', 'pi'), ('sigma', 'sigma'), ('group_per_mm', 'group_gain_per_mm'),
                     ('acted_per_mm', 'acted_gain_per_mm')):
        result[k] = compare(f'{s}/{k}', ratios[k], ref[ref_k], 1e-12)
    for k, ref_k in (('group_U', 'group_U_mm'), ('acted_U', 'acted_U_mm')):
        result[k] = compare(f'{s}/{k}', term[k], ref[ref_k], 1e-9)
    for k, observed in (('point_mm', point_v), ('low_mm', day['low']), ('high_mm', day['high'])):
        result[k] = compare(f'{s}/{k}', observed, ref['V'][k], 1e-9)
    return result


def main():
    for name, digest in CODE_SHA.items():
        bytes_of(CODE / name, digest)
    ref = json.loads(bytes_of(Path('RESULTS_CL900.json'), REFERENCE))
    sys.path.insert(0, str(CODE))
    from cl162.core import Dev
    from cl162.report import load_stat_inference

    dev = Dev(str(FEATURES), verify=True, load_x=False)
    stat = load_stat_inference(CODE / 'inputs/stat_inference.py')
    feat = read_csv(FEATURES / 'eval_windows.csv')
    exact('feature order', [r['window_id'] for r in feat], dev.window_id)
    days = tuple(r['vehicle_day'] for r in feat)
    dates, vehicles = zip(*(d.split('_', 1) for d in days))
    windows = Windows(tuple(dev.window_id), dev.alpha, tuple(r['recording_id'] for r in feat), days,
                      tuple(r['city_stratum'] for r in feat), tuple(vehicles), tuple(dates))
    displacement = defaultdict(dict)
    for row in read_csv(Path('WINDOWS_CL891.csv'), ref['input_sha256']['WINDOWS_CL891.csv']):
        if row['strategy'] == POLICY:
            records = displacement[row['system']]
            exact('duplicate displacement window', row['window_id'] in records, False)
            records[row['window_id']] = float(row['d_0_mm'])
    terms, geometry = {}, {}
    for seed in SYSTEMS:
        s = str(seed)
        name = f'PER_WINDOW_s{s}.csv'
        rows = read_csv(Path(name), ref['input_sha256'][name])
        exact('CL247 order', [r['window_id'] for r in rows], dev.window_id)
        acted = np.array([int(r[f'{POLICY}|act']) == 1 for r in rows])
        idx = np.flatnonzero(acted)
        exact('acted membership', set(displacement[s]), {dev.window_id[i] for i in idx})
        d = np.array([displacement[s].get(w, np.nan) for w in dev.window_id])
        x = np.array([float(r[f'{POLICY}|U_w']) if on else 0.0 for r, on in zip(rows, acted)])
        geo = group_geometry(acted, d, dev.alpha)
        terms[s] = use_group(windows, x, acted, geo)
        geometry[s] = exact('R1 first displacement violations', int(np.count_nonzero(acted & (np.abs(x) > d + GEOMETRY_TOL))), 0)
        exact('R1 closure', close(terms[s]['V'], terms[s]['group_U'] - terms[s]['sigma'] * terms[s]['acted_U']), True)

    ordered = list(terms.values())
    avg_days = paired_mean([t['days'] for t in ordered])
    bundles = allocate_bundles([t['days'] for t in ordered] + [avg_days], stat)
    keys = ('pi', 'sigma', 'group_per_mm', 'acted_per_mm')
    checks, clusters = {}, {}
    for s, term in terms.items():
        days = term['days']
        day = day_band(days, (signature(days), bundles[signature(days)]), stat)
        checks[s] = comparisons(s, term, term['V'], day, ref['systems'][s][POLICY]['top20'], term['counts']['windows'], term)
        checks[s]['bootstrap_sha256'] = exact(f'{s}/bundle', day['index_sha256'], ref['Q2'][s][POLICY]['bootstrap_index_sha256']['expected'])
        cluster = cluster_band(days)
        clusters[s] = {k: cluster[k] for k in ('usable', 'reasons')}

    # CL950: only this comparison adapter uses CL900's ratio-of-means convention.
    m = lambda k: math.fsum(t[k] for t in ordered) / 3
    registered = mean_description(ordered, keys)
    counts = math.fsum(t['counts']['windows'] for t in ordered) / 3
    old = {'pi': m('weight') / m('acted_weight'), 'sigma': m('mass') / m('acted_mass'),
           'group_per_mm': m('group_U') / m('mass'), 'acted_per_mm': m('acted_U') / m('acted_mass')}
    band = day_band(avg_days, (signature(avg_days), bundles[signature(avg_days)]), stat)
    checks['average'] = comparisons('average', {k: m(k) for k in ('group_U', 'acted_U')}, point(avg_days), band,
                                    ref['average'][POLICY]['top20'], counts, old)
    checks['average']['bootstrap_sha256'] = exact('average/bundle', band['index_sha256'],
                                                   ref['Q2']['average'][POLICY]['bootstrap_index_sha256']['expected'])
    cluster = cluster_band(avg_days)
    clusters['average'] = {k: cluster[k] for k in ('usable', 'reasons')}
    print(json.dumps({'comparisons': checks, 'first_constraint': geometry, 'cluster': clusters,
                      'v1_1_average': registered, 'CL900_average_ratios': old}, allow_nan=False))


if __name__ == '__main__':
    main()
