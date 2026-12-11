"""Only the synthetic cases requested by CL949/CL950."""

import contextlib
import copy
import ast
import hashlib
import importlib.util
import io
import json
import sys
import tempfile
from dataclasses import replace
from pathlib import Path
from unittest.mock import patch

import numpy as np

import displacement
from bands import (CITIES, REPLICATES, SEED, allocate_bundles, cluster_band, day_band,
                   paired_mean, point, registered_batch, signature)
from displacement import SYSTEMS, Windows, _geometry, ade_mm, apply_increments, group_geometry
from postlabel import check_anchor, check_closure, check_geometry, placebo
from prelabel import check_prelabel, placebo_groups, read_after_connection, seal_prelabel
from run_r1 import compare, exact


def fixture():
    count = 120
    j = np.arange(count)
    days = j // 4
    names = tuple(f'day-{d:02}' for d in days)
    city = tuple(CITIES[d // 6] for d in days)
    vehicle = tuple(f'v-{d % 5}' for d in days)
    date = tuple(f'2000-01-{d // 5 + 1:02}' for d in days)
    recordings = tuple(f'{names[i]}-rec-{int(i % 4 != 0)}' for i in j)
    alpha = np.where(j % 4 == 0, 1 / 60, 1 / 180)
    windows = Windows(tuple(f'fixture-{i:03}' for i in j), alpha, recordings, names, city, vehicle, date)
    a, n = j % 11 != 0, j % 3 != 0
    s = np.where(a, 0.001 * (5 + (j * 7) % 103), 0.0)
    n6 = np.where(n, 0.001 * (3 + (j * 13) % 90), 0.0)

    def line(q):
        result = np.zeros(np.shape(q) + (30, 2))
        result[..., 0] = np.asarray(q)[..., None]
        return result

    native = line(np.tile(np.array([0., .04, .08]), (count, 1)))
    selected = line(s[:, None] + np.array([0., -.04, .04]))
    priors = np.tile([.80, .10, .10], (count, 1))
    probabilities = np.where((j % 2 == 0)[:, None], priors, priors[:, [1, 0, 2]])
    selected[j % 2 != 0, 1] = line(s)[j % 2 != 0]
    truth = line(.001 * (18 + (j * 11) % 107))
    arrays = dict(rows=np.where(a, j * 2, -1), acted=a, n6_acted=n, selected_modes=selected,
                  selected_probs=probabilities, s0_modes=native, s0_probs=priors, s_output=line(s), n6_output=line(n6))
    x_prime = ade_mm(line(np.zeros(count)), truth) - ade_mm(line(s), truth)
    x = ade_mm(line(n6), truth) - ade_mm(line(s), truth)
    return windows, arrays, x_prime, x


def load_stats(path):
    expected = 'f102a34b8bc02e156a229cf4bc926c5401947efbba14ce254ff9701d061a89df'
    if hashlib.sha256(path.read_bytes()).hexdigest() != expected:
        raise ValueError('fixture statistics source digest mismatch')
    spec = importlib.util.spec_from_file_location('cl949_fixture_statistics', path)
    module = importlib.util.module_from_spec(spec)
    sys.modules[spec.name] = module
    spec.loader.exec_module(module)
    return module


def input_scan(stats_path):
    words = ('/mnt/evo', '/table_real', '/unlock/', '.h5', 'h5py', 'open_label_table', 'check_split', 'H5Truth')
    paths = [Path(name) for name in ('displacement.py', 'prelabel.py', 'postlabel.py', 'bands.py', 'run_r1.py')]
    paths += [stats_path]
    core = stats_path.parents[1] / 'cl162'
    paths += [core / 'report.py', core / 'core.py']

    def banned(source, file):
        hits = set()
        tree = ast.parse(source)
        if file == 'core.py':
            tree.body = [n for n in tree.body if isinstance(n, (ast.Import, ast.ImportFrom)) or getattr(n, 'name', '') in
                         ('Dev', 'ukey', 'sha256_file', 'fsum_mean')]
        if file == 'report.py':
            tree.body = [n for n in tree.body if isinstance(n, (ast.Import, ast.ImportFrom)) or getattr(n, 'name', '') == 'load_stat_inference']
        for node in ast.walk(tree):
            token = getattr(node, 'id', None) or getattr(node, 'attr', None) or getattr(node, 'value', None)
            if isinstance(token, str) and any(w in token for w in words):
                hits.add(token)
        return sorted(hits)

    observed = {p.name: banned(p.read_text(encoding='utf-8'), p.name) for p in paths}
    injected = banned('H5Truth()', 'fixture')
    if any(observed.values()) or injected != ['H5Truth']:
        raise ValueError(f'P1: observed={observed}, injected={injected}; expected empty and one prohibited call')
    return {'observed': observed, 'expected_forbidden': [], 'injected': injected}


def fails(fn):
    try:
        fn()
    except ValueError as exc:
        return str(exc)
    raise ValueError('required counterexample passed')


def main(stat):
    w, a, xp, x = fixture()
    m = _geometry(w, **a)
    seed, groups = placebo_groups(w, m['acted'], int(m['first']['members'].sum()), SYSTEMS[0])
    good = check_prelabel(w, m, SYSTEMS[0], seed, groups)
    observed = {'1': {'valid': good['1']}, '2': {'valid': good['2']}, '3': {'valid': good['3']}}
    reversed_group = copy.deepcopy(m)
    eligible = np.flatnonzero(m['acted'])
    smallest = eligible[np.argsort(m['first']['distance'][eligible])[:len(groups[0])]]
    reversed_group['first']['members'][:] = False
    reversed_group['first']['members'][smallest] = True
    observed['1']['mutated'] = check_prelabel(w, reversed_group, SYSTEMS[0], seed, groups)['1']
    step = copy.deepcopy(a)
    wrong = int(np.flatnonzero(a['acted'] & ~a['n6_acted'])[0])
    step['s_output'][wrong, :, 0] += .099
    observed['2']['mutated'] = check_prelabel(w, _geometry(w, **step), SYSTEMS[0], seed, groups)['2']
    bad_groups = copy.deepcopy(groups)
    bad_groups[0][0] = int(np.flatnonzero(~m['acted'])[0])
    observed['3'].update(mutated=check_prelabel(w, m, SYSTEMS[0], seed, bad_groups)['3'], draws=len(groups),
                         repeat_equal=placebo_groups(w, m['acted'], len(groups[0]), SYSTEMS[0]) == (seed, groups))

    empty = {**a, 'acted': np.zeros_like(a['acted'])}
    zero = _geometry(w, **empty)
    zseed, zgroup = placebo_groups(w, zero['acted'], 0, SYSTEMS[0])
    empty_pass = check_prelabel(w, zero, SYSTEMS[0], zseed, zgroup)
    if empty_pass != {'1': True, '2': True, '3': True}:
        raise ValueError(f'empty A: observed={empty_pass}; expected all true')

    # Only the caller's normal return and streams are public at this stage.
    sandbox = Path.cwd()
    code = {name: hashlib.sha256(Path(name).read_bytes()).hexdigest()
            for name in ('displacement.py', 'prelabel.py', 'postlabel.py', 'bands.py')}
    ledgers = {'action': hashlib.sha256(b'synthetic actions').hexdigest()}
    with tempfile.TemporaryDirectory(dir=sandbox) as tmp:
        on = Path(tmp) / 'on'
        off = Path(tmp) / 'off'
        weight_fault = Path(tmp) / 'weight_fault'
        on.mkdir()
        off.mkdir()
        weight_fault.mkdir()
        std, err = io.StringIO(), io.StringIO()
        bad_weights = replace(w, alpha=np.full(len(w.keys), 1 / len(w.keys)))
        bad_inputs = {s: (w, ledgers, a) for s in SYSTEMS}
        bad_inputs[SYSTEMS[0]] = (bad_weights, ledgers, a)
        with contextlib.redirect_stdout(std), contextlib.redirect_stderr(err):
            bit = seal_prelabel({s: (w, ledgers, a) for s in SYSTEMS}, on, code)
            empty_bit = seal_prelabel({s: (w, ledgers, empty) for s in SYSTEMS}, off, code)
            bad_weight_bit = seal_prelabel(bad_inputs, weight_fault, code)
        payload = read_after_connection(SYSTEMS[0], on, w, ledgers)
        bad_private = json.loads((weight_fault / f'{SYSTEMS[0]}.json').read_bytes())
        weight_checks = {'aligned_bit': bit, 'equal_window_weight_bit': bad_weight_bit,
                         'private_integrity_failure': 'input_failure' in bad_private['checks'],
                         'private_mismatch_details': bool(bad_private['weight_check']['mismatches']),
                         'stdout_bytes': len(std.getvalue()), 'stderr_bytes': len(err.getvalue())}
        expected_weights = {'aligned_bit': True, 'equal_window_weight_bit': False,
                            'private_integrity_failure': True, 'private_mismatch_details': True,
                            'stdout_bytes': 0, 'stderr_bytes': 0}
        exact('CL952 weight input integrity', weight_checks, expected_weights)
        private_keys = {'selected_rows', 'acted', 'n6_acted', 'first', 'second', 'top1_change', 'nearest_change',
                        'placebo_seed', 'placebo_members', 'checks', 'system', 'keys', 'alpha', 'ledger_digests',
                        'mapping', 'weight_counts', 'weight_check', 'code_digests'}
        boundary = {'public_types': [type(bit).__name__, type(empty_bit).__name__], 'normal_bits': [bit, empty_bit],
                    'stdout_bytes': len(std.getvalue()), 'stderr_bytes': len(err.getvalue()),
                    'private_fields_exact': set(payload) == private_keys}
        expected_boundary = {'public_types': ['bool', 'bool'], 'normal_bits': [True, True],
                             'stdout_bytes': 0, 'stderr_bytes': 0, 'private_fields_exact': True}
        if boundary != expected_boundary:
            raise ValueError(f'P4: observed={boundary}; expected={expected_boundary}')

    run = apply_increments(w, payload, xp, x)
    series = run['anchors']
    sig = signature(series['x_prime'])
    bundles = allocate_bundles(series.values(), stat)
    binding = (sig, bundles[sig])
    cases = dict(series, average=paired_mean([series['x_prime']] * 3))
    refs = {k: {'days': days, 'point': point(days), 'day': day_band(days, binding, stat), 'cluster': cluster_band(days)}
            for k, days in cases.items()}
    checks = [check_anchor(days, refs[k], binding, stat) for k, days in cases.items()]
    # Replace the registered recording weighting with equal weighting of windows within each day.
    bad_day = {key: (float(np.mean(xp[np.array(w.day) == key[1]])), *series['x_prime'][key][1:]) for key in sig}
    fault = check_anchor(bad_day, refs['x_prime'], binding, stat)
    observed['4'] = {'valid': all(c['passed'] for c in checks), 'mutated': fault['passed'], 'mutated_day_error_mm': fault['max_day_error_mm']}

    adjacent = copy.deepcopy(a)
    broken = int(np.flatnonzero((xp > 5) & a['acted'])[0])
    adjacent['rows'][broken] += 1
    adjacent['selected_modes'][broken] = adjacent['s0_modes'][broken, 0]
    broken_payload = _geometry(w, **adjacent)
    bad_bounds = check_geometry(apply_increments(w, broken_payload, xp, x))
    good_bounds = check_geometry(run)
    observed['5'] = {'valid': good_bounds['passed'], 'mutated': bad_bounds['passed'], 'observed': good_bounds['observed'],
                     'mutated_counts': bad_bounds['observed']}
    observed['6'] = {'observed': placebo(w, payload, xp, binding, stat),
                     'zero_denominator': placebo(w, payload, np.zeros_like(xp), binding, stat)}
    closed = check_closure(w, payload, xp, x, run)
    original_use_group = displacement.use_group

    def use_wrong_sigma(windows, increment, acted, geometry):
        if geometry is payload['second']:
            geometry = {**geometry, 'sigma': payload['first']['sigma']}
        return original_use_group(windows, increment, acted, geometry)

    with patch.object(displacement, 'use_group', use_wrong_sigma):
        broken_result = apply_increments(w, payload, xp, x)
    bad_closed = check_closure(w, payload, xp, x, broken_result)
    observed['7'] = {'valid': all(c['passed'] for c in closed.values()), 'mutated': bad_closed['V_double']['passed'],
                     'values': closed, 'fault_values': bad_closed}
    exact('CL952 closure results with fault', {k: v['passed'] for k, v in bad_closed.items()},
          {'V_prime': True, 'V_double': False, 'V': True})

    for k in ('1', '2', '3', '4', '5', '7'):
        if not observed[k]['valid'] or observed[k]['mutated']:
            raise ValueError(f'case {k}: observed={observed[k]}; expected valid=True, mutated=False')
    if not observed['3']['repeat_equal'] or observed['3']['draws'] != 200:
        raise ValueError(f'case 3 replay: observed={observed["3"]}; expected 200 equal groups')
    normal, zeros = observed['6']['observed'], observed['6']['zero_denominator']
    if normal['draws'] != 200 or normal['excludes_zero_fraction'] is None or zeros != {'draws': 200, 'finite_bands': 0, 'excludes_zero_fraction': None}:
        raise ValueError(f'case 6 output: observed={observed["6"]}; expected finite report and zero denominator branch')

    other_stream = np.random.default_rng(SEED)
    counts = {c: 6 for c in CITIES}
    stat.make_index_bundle(counts, REPLICATES, SEED, rng=other_stream)
    wrongly_shared = stat.make_index_bundle(counts, REPLICATES, SEED, rng=other_stream).sha256
    sys_inputs = {s: run['band_series'] for s in SYSTEMS}
    batch = registered_batch(sys_inputs, stat)
    own = batch['bundles'][0]['sha256']
    expected = stat.make_index_bundle(counts, REPLICATES, SEED).sha256
    zero_cluster = cluster_band({k: (0., *v[1:]) for k, v in series['x_prime'].items()})
    if own != expected or own == wrongly_shared or zero_cluster['usable']:
        raise ValueError(f'P5: own={own}; fresh={expected}; wrongly shared={wrongly_shared}; zero={zero_cluster}')
    d = np.arange(6, dtype=np.float64)
    tie_geometry = group_geometry(np.ones(6, dtype=bool), d, np.full(6, 1 / 6))
    tied = np.flatnonzero(d == tie_geometry['cut'])
    exact('CL952 tie fixture', len(tied), 1)
    tied_in_group = bool(tie_geometry['members'][tied[0]])
    exact('CL952 equality enters production high group', tied_in_group, False)
    selected_count = int(tie_geometry['members'].sum())
    wrongly_included = int(np.count_nonzero(d >= tie_geometry['cut']))
    tie_check = {'cut_mm': tie_geometry['cut'], 'tied_membership': tied_in_group, 'expected_membership': False,
                 'production_count': selected_count, 'non_strict_count': wrongly_included}
    p2 = {'equal_weights': fails(lambda: compare('P2 fixture equal weighting', point(bad_day), refs['x_prime']['point'], 1e-9)),
          'cut_tie': fails(lambda: exact('P2 fixture boundary moved upward', wrongly_included, selected_count))}
    print(json.dumps({'checks': observed, 'empty_A': empty_pass, 'boundary': boundary, 'P2_counterexamples': p2,
                      'weight_integrity': {'observed': weight_checks, 'expected': expected_weights}, 'cut_tie': tie_check,
                      'batch': {'fresh': own, 'expected': expected, 'wrong_shared': wrongly_shared,
                                'signatures': len(batch['bundles']), 'effects': list(batch['effects']),
                                'zero_cluster': zero_cluster}}, allow_nan=False))


if __name__ == '__main__':
    stats_path = Path(sys.argv[1])
    print(json.dumps({'P1': input_scan(stats_path)}, ensure_ascii=True))
    main(load_stats(stats_path))
