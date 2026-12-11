# CL900 uses the digest-bound CL894 Analysis, alignment and averaging helpers.
# CL247 gains and CL891 displacements replace CL259 inputs and simulated groups.
import csv
import json
import math
import sys
from pathlib import Path

import numpy as np

import preread_resolution as registered
from preread_resolution import Analysis, SEEDS, TOL, align, avg_days, close, equal, halfwidth, hashes


POLICIES = ('S-PI-med', 'S-PI-mean')
GROUPS = ('top20', '10', '11')
GEOMETRY_TOL_MM = 1e-6
INPUT_HASHES = {
    'PER_WINDOW_s20261006.csv': '00d8b15f0d658b122447d6b03998dc48e2ef68c5244dcd224d495dc3bef9c341',
    'PER_WINDOW_s20261007.csv': 'a5ced2feb484be1c4e32a3933c5810d31070fbc51303e1f22c8eaf6d58af2ade',
    'PER_WINDOW_s20261008.csv': '1d36c4ffb6e695a8a481876b904fca2fc01f267b6f126550baf4a1f80d75b517',
    'SUMMARY.json': 'fa78d9fda529a4f5e709f156696712abba6bd14fb72835e96de590d112465bdc',
    'WINDOWS_CL891.csv': '8b54d3c53cae9e82c4dccdb561e7d90cc6fe83394b92523db576c54442ab9b88',
    'RESULTS_CL891.json': '5e5639ec78d06b3e4bfbed3e45ddb5bc8d867f0aebcb93cf81ce59464a9afa0a',
    'preread_resolution.py': '55805c2e72b11ce01a4cd48d49d7e6536678b6dd542b378eda09fbe77eb11e5d',
}


def read_csv(path):
    with Path(path).open(encoding='utf-8', newline='') as f:
        return list(csv.DictReader(f))


def read_displacements():
    joined = {(str(s), p): {} for s in SEEDS for p in POLICIES}
    for row in read_csv('WINDOWS_CL891.csv'):
        key = (row['system'], row['strategy'])
        window = row['window_id']
        equal(f'Q4 CL891 recognized system and strategy {key}', key in joined, True)
        equal(f'Q4 CL891 {key}/{window} duplicate', window in joined[key], False)
        d = float(row['d_0_mm'])
        equal(f'{key}/{window} valid d_0_mm', math.isfinite(d) and d >= 0, True)
        cell = row['cell']
        equal(f'{key}/{window} valid cell', cell in ('00', '01', '10', '11'), True)
        joined[key][window] = (d, cell)
    return joined


def check_members(context, ids, observed):
    missing, extra = set(ids) - set(observed), set(observed) - set(ids)
    equal(f'Q4 {context} CL891 membership', (len(missing), len(extra), sorted(missing)[:1], sorted(extra)[:1]), (0, 0, [], []))
    return {'expected': len(ids), 'observed': len(observed), 'missing': 0, 'extra': 0, 'duplicates': 0}


def top_group(d, edge):
    return d > edge


def check_group(context, n, value, expected):
    equal(f'Q3 {context} n', n, expected['n'])
    return {'n': {'observed': n, 'expected': expected['n']},
            'U_mm': close(f'Q3 {context} U', value, expected['U'])}


def truth_free_masks(flags, joined, dev):
    acted = np.flatnonzero(flags)
    d = np.array([joined[dev.window_id[i]][0] for i in acted], dtype=np.float64)
    cells = np.array([joined[dev.window_id[i]][1] for i in acted])
    alpha = dev.alpha[acted]
    edge = float(np.quantile(d, .80))
    masks = {'top20': top_group(d, edge), '10': cells == '10', '11': cells == '11'}
    return acted, d, alpha, masks


def share(numerator, denominator):
    return numerator / denominator if denominator else None


def band_summary(point, band):
    if not band['usable']:
        return {'point_mm': point, 'low_mm': '-Infinity', 'high_mm': 'Infinity', 'halfwidth_mm': 'Infinity',
                'usable': False, 'reasons': band['reasons']}
    return {'point_mm': point, 'low_mm': band['ci_low'], 'high_mm': band['ci_high'], 'halfwidth_mm': halfwidth(band),
            'usable': True}


def means(vals):
    return math.fsum(vals) / 3.0


def render_ratios(entry):
    entry['pi'] = share(entry['group_weight'], entry['acted_weight'])
    entry['sigma'] = share(entry['group_displacement_mass_mm'], entry['acted_displacement_mass_mm'])
    entry['group_gain_per_mm'] = share(entry['group_U_mm'], entry['group_displacement_mass_mm'])
    entry['acted_gain_per_mm'] = share(entry['acted_U_mm'], entry['acted_displacement_mass_mm'])
    return entry


def main():
    input_hashes = hashes(Path('.'), INPUT_HASHES)
    code_hashes = hashes(registered.CODE, registered.SOURCE_HASHES)
    sys.path.insert(0, str(registered.CODE))
    from cl162.core import Dev, agg3
    from cl162.report import Options, load_stat_inference

    dev = Dev(str(registered.FEATURES), verify=True, load_x=False)
    equal('total evaluation windows', dev.n, 2915)
    opts = Options()
    analysis = Analysis(dev, agg3, opts, load_stat_inference(registered.CODE / 'inputs/stat_inference.py'))
    with Path('SUMMARY.json').open(encoding='utf-8') as f:
        refs247 = json.load(f)['results']['section2']
    with Path('RESULTS_CL891.json').open(encoding='utf-8') as f:
        refs891 = json.load(f)['systems']
    joined = read_displacements()
    q2, q3, q4 = {}, {}, {}
    inputs, systems, geometry, series = {}, {}, {}, {}
    baseline = {}
    for seed in SEEDS:
        s = str(seed)
        rows = read_csv(f'PER_WINDOW_s{seed}.csv')
        q4[s] = {'CL247_rows': align(seed, [r['window_id'] for r in rows], dev.window_id), 'policies': {}}
        q2[s], inputs[s] = {}, {}
        for p in POLICIES:
            flags = np.array([int(r[f'{p}|act']) for r in rows], dtype=np.int64)
            equal(f'{s}/{p} invalid act flags', int(np.count_nonzero((flags != 0) & (flags != 1))), 0)
            active = flags == 1
            q4[s]['policies'][p] = {'CL891_membership': check_members(f'{s}/{p}',
                [dev.window_id[i] for i in np.flatnonzero(active)], joined[s, p])}
            act_u = np.array([float(r[f'{p}|U_w']) if flag else 0.0 for r, flag in zip(rows, active)])
            base = analysis.series(act_u)
            baseline[s, p] = base
            q2[s][p] = analysis.comparison(f'{s}/{p}', base['mean'], analysis.band(base['day_values']),
                                           refs247[s][f'decomposition|{p}']['U'])
            inputs[s][p] = (active, act_u)
    q2['average'] = {}
    for p in POLICIES:
        values = [baseline[str(s), p] for s in SEEDS]
        q2['average'][p] = analysis.comparison(f'average/{p}', means(v['mean'] for v in values),
            analysis.band(avg_days([v['day_values'] for v in values])), refs247['average'][f'decomposition|{p}']['U'])
    print('Q2: 8/8 system or average × strategy comparisons matched', file=sys.stderr, flush=True)

    for s, policies in inputs.items():
        systems[s], q3[s], geometry[s] = {}, {}, {}
        for p, (active, act_u) in policies.items():
            acted, d, alpha, masks = truth_free_masks(active, joined[s, p], dev)
            mass = alpha * d
            all_mass = math.fsum(mass)
            equal(f'{s}/{p} positive displacement mass', all_mass > 0, True)
            act_weight = math.fsum(alpha)
            act_contrib = baseline[s, p]['mean']
            geometry[s][p] = {'observed_exceedances': int(np.count_nonzero(np.abs(act_u[acted]) > d + GEOMETRY_TOL_MM)),
                              'acted_windows': len(acted), 'tolerance_mm': GEOMETRY_TOL_MM}
            systems[s][p], q3[s][p] = {}, {}
            q4[s]['policies'][p]['V_closure_mm'] = {}
            expected = refs891[s][p]
            for name, in_group in masks.items():
                members = acted[in_group]
                g = np.zeros_like(act_u)
                g[members] = act_u[members]
                contrib = analysis.series(g)['mean']
                entry = render_ratios({'n': len(members), 'group_weight': math.fsum(alpha[in_group]),
                    'acted_weight': act_weight, 'group_displacement_mass_mm': math.fsum(mass[in_group]),
                    'acted_displacement_mass_mm': all_mass, 'group_U_mm': contrib, 'acted_U_mm': act_contrib})
                v = analysis.series(g - entry['sigma'] * act_u)
                ref = expected['quintiles'][4] if name == 'top20' else expected['cells'][name]
                q3[s][p][name] = check_group(f'{s}/{p}/{name}', len(members), contrib, ref)
                q4[s]['policies'][p]['V_closure_mm'][name] = close(f'Q4 {s}/{p}/{name} V closure', v['mean'],
                                                                 contrib - entry['sigma'] * act_contrib)
                entry['V'] = band_summary(v['mean'], analysis.band(v['day_values']))
                systems[s][p][name] = entry
                series[s, p, name] = v
    print('Q3: 18/18 group comparisons matched; Q4: ordering, membership and closure matched', file=sys.stderr, flush=True)

    average = {p: {} for p in POLICIES}
    for p in POLICIES:
        for name in GROUPS:
            entries = [systems[str(s)][p][name] for s in SEEDS]
            keys = ('n', 'group_weight', 'acted_weight', 'group_displacement_mass_mm', 'acted_displacement_mass_mm',
                    'group_U_mm', 'acted_U_mm')
            entry = render_ratios({k: means(e[k] for e in entries) for k in keys})
            v = [series[str(s), p, name] for s in SEEDS]
            entry['V'] = band_summary(means(c['mean'] for c in v), analysis.band(avg_days([c['day_values'] for c in v])))
            average[p][name] = entry
    print(json.dumps({'systems': systems, 'average': average, 'geometry_check': geometry, 'Q2': q2, 'Q3': q3, 'Q4': q4,
                      'options': opts.as_dict(), 'input_sha256': input_hashes, 'code_sha256': code_hashes}, allow_nan=False))


if __name__ == '__main__':
    main()
