"""Run B1–B4 with independently generated synthetic actions and losses."""

import hashlib
import importlib.util
import json
import math
import sys
from dataclasses import replace
from pathlib import Path

import day_bands as day
import postlabel_analysis as entry


def load(name, path, expected):
    if hashlib.sha256(path.read_bytes()).hexdigest() != expected:
        raise ValueError(f'{name} digest does not match dispatch')
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    sys.modules[name] = module
    spec.loader.exec_module(module)
    return module


def fixture():
    packages, labels = {}, {}
    for s, system in enumerate(day.SYSTEMS):
        windows, observed_losses = [], {}
        for c, city in enumerate(day.CITIES):
            for j in range(8):
                k = f'{city}:{j}'
                v = j * .4 + c * .3 + s * .2
                windows.append({'key': k, 'city': city, 'vehicle_day': k, 'date': f'date-{j}', 'vehicle': f'car-{j % 3}',
                                'recording': k, 'arms': {name: name for name in {'S0', *(arm for pair in entry.CONTRASTS.values() for arm in pair)}},
                                's_acted': True, 's_menu': ['S', 'A2', 'A3'],
                                'p_del': {'action': 'd0', 'menu': [f'd{x}' for x in range(14)]},
                                'g_direct': {'action': 'g1', 'deletion': 'd0', 'same_slot_swaps': ['g1', 'g2']}})
                observed_losses[k] = {'S0': 70., 'C-med': 60., 'N6': 57. - v, 'S': 55. - v, 'M1': 58. - v,
                                      'M2': 57. + v, 'W-N6-system': 58. + v, 'W-N6-recording': 59. + v,
                                      'W-S-system': 57. + v, 'W-S-recording': 58. - v, 'A2': 57. - v, 'A3': 60. - v,
                                      'g1': 50. + v, 'g2': 54. + v, **{f'd{x}': 62. + x + v for x in range(14)}}
        packages[system] = {'windows': windows, 'unavailable': []}
        labels[system] = observed_losses
    return packages, labels


def run(stat, bands, output):
    packages, labels = fixture()
    # Test inputs supply their reference catalog outside the frozen pairwise comparison catalog.
    theta_refs = {'theta1': (0., entry.DELTA), 'theta2': (0.,), 'theta3': (0.,), 'theta4': (0.,)}
    observed = entry.analyze(packages, labels, stat, theta_refs)
    tables = observed['tables']
    if len(tables) != 16 or len(observed['bundles']) != 1 or len(tables['N6-C-med']) != 4:
        raise AssertionError('registered family or index allocation')
    expected_as = (0. + 2. + 5.) / 3
    point_as = tables['S-A-S']['average']['point']
    want = {'S-A-S': expected_as, 'theta2': 6.5, 'theta3': 2.0, 'theta4': 12.0,
            'N6-allocation': -1.0}
    got = {name: tables[name]['average']['point'] for name in want}
    if any(not math.isclose(got[name], value, abs_tol=1e-12, rel_tol=0.) for name, value in want.items()):
        raise AssertionError(f'synthetic action signs or menu averaging: {got}')
    main = entry.daily(packages[day.SYSTEMS[0]], labels[day.SYSTEMS[0]], 'N6-C-med')
    shifted = [replace(row, identity=row.identity + ':other') for row in main]
    bound = day.allocate([main, main, shifted], stat)
    a, b = (bound[day.signature(rows)] for rows in (main, shifted))
    if len(bound) != 2 or a.bundle.sha256 == b.bundle.sha256:
        raise AssertionError('distinct same-size signatures shared a bundle')
    try:
        day.call(shifted, stat, a)
    except day.IntegrityError:
        p4 = 'REFUSED'
    else:
        raise AssertionError('wrong full signature reached frozen analyzer')
    try:
        day.call(main + [main[0]], stat, a)
    except day.IntegrityError:
        p5 = 'INTEGRITY_ERROR'
    else:
        raise AssertionError('duplicate day was treated as a missing band')
    missing = [row for row in main if row.city != day.CITIES[-1]]
    bind_missing = day.allocate([missing], stat)[day.signature(missing)]
    unavailable = day.call(missing, stat, bind_missing)
    if unavailable['usable'] or not unavailable['reasons'] or 'low' in unavailable:
        raise AssertionError('missing-city branch')

    for name, point in (('N6-C-med', main), ('S-N6', entry.daily(packages[day.SYSTEMS[0]], labels[day.SYSTEMS[0]], 'S-N6'))):
        counterpart = bands.cluster_band({(r.city, r.identity): (r.value, r.vehicle, r.date) for r in point})
        own = entry.two_way(point)
        fields = ('usable', 'reasons', 'low', 'high', 'se', 'df', 'fallback', 'components')
        if any(own.get(field) != counterpart.get(field) for field in fields):
            raise AssertionError(f'CL949 cluster comparison differs on {name}')
    constant = [replace(row, value=2.0) for row in main]
    positive_fallback = [day.Day(day.CITIES[0], str(i), f'veh-{i // 2}', f'date-{i % 2}', y)
                         for i, y in enumerate([1., -1., -1., 1.])]
    zero = entry.two_way(constant, theta=True)
    if not zero['frozen_zero_width'] or zero['low'] != zero['high'] or entry.two_way(constant)['usable']:
        raise AssertionError('zero-width family distinction')
    mirrored = entry.two_way(positive_fallback)
    # In this crossed alternating fixture only the vehicle-day component is positive.
    if not mirrored['usable'] or not mirrored['fallback'] or not mirrored['se'] > 0:
        raise AssertionError('positive largest-component fallback')

    bounds = lambda lo, hi, se: {'usable': True, 'low': lo, 'high': hi, 'se': se}
    positions = [entry.positions(0, d, c)[0] for d, c in [(bounds(1, 3, 1), bounds(0.5, 3.5, 1)),
                  (bounds(1, 3, 1), bounds(0, 4, 1)), (bounds(0, 4, 1), bounds(0, 4, 1)),
                  (bounds(0, 4, 1), bounds(1, 3, 1))]]
    if positions != ['i', 'ii', 'iii', 'iv']:
        raise AssertionError('four readings or inclusive endpoint')
    packages[day.SYSTEMS[2]]['unavailable'] = ['W-N6-recording']
    unsupported = entry.analyze(packages, labels, stat, theta_refs)
    if unsupported['tables']['N6-W-N6-recording']['average']['status'] != 'unavailable':
        raise AssertionError('missing W match propagated incorrectly')
    with output.open('x', encoding='utf-8') as handle:
        json.dump(observed, handle, indent=2, ensure_ascii=False, allow_nan=False)
    print(json.dumps({'contrasts': 12, 'theta': 4, 'outputs_per_effect': 4, 'B2_vs_CL949': 2,
                      'checks': {'expected': want, 'observed': got}, 'S-A-S_point': point_as,
                      'P4': {'expected': 'REFUSED', 'observed': p4, 'unique_bundles': len(bound)},
                      'P5': {'expected': 'INTEGRITY_ERROR', 'observed': p5, 'missing_city': 'unavailable'},
                      'four_positions': positions, 'theta_zero_width': True, 'positive_max_fallback': True}, sort_keys=True))


if __name__ == '__main__':
    folder, output = (Path(arg).resolve() for arg in sys.argv[1:])
    sys.path.insert(0, str(folder / 'cl949_heldout_v1_1_scripts/exec_r2'))
    stat = load('frozen_stat', folder / 'cl162_policy_pipeline_code/code/inputs/stat_inference.py',
                'f102a34b8bc02e156a229cf4bc926c5401947efbba14ce254ff9701d061a89df')
    bands = load('frozen_displacement_bands', folder / 'cl949_heldout_v1_1_scripts/exec_r2/bands.py',
                 '9d394c0ecb2e3f8a61afffb49feb2313f8185a6a411e9636aeb17eb79db8a80e')
    run(stat, bands, output)
