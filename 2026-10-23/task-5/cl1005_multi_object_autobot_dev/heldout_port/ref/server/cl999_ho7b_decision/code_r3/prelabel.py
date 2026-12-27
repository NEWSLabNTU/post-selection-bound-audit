"""M2 and M3: write the private package and return a single public bit."""

import hashlib
import json
import math
from collections import Counter
from pathlib import Path

import numpy as np

from displacement import SYSTEMS, TOL, _geometry


WEIGHT_RTOL = 1e-12


def _weight_check(windows):
    # Same day and recording identities as Windows.series.
    identities = list(zip(zip(windows.city, windows.day), windows.recording))
    windows_per_recording = Counter(identities)
    recordings_per_day = Counter(day for day, _ in windows_per_recording)
    expected = np.array([1.0 / (len(recordings_per_day) * recordings_per_day[day] * windows_per_recording[day, rec])
                         for day, rec in identities], dtype=np.float64)
    given = np.asarray(windows.alpha, dtype=np.float64)
    if given.shape != expected.shape:
        return {'passed': False, 'rtol': WEIGHT_RTOL, 'observed_shape': given.shape, 'expected_shape': expected.shape}
    relative = np.abs(given - expected) / expected
    mismatch = np.flatnonzero(~(relative <= WEIGHT_RTOL))
    return {'passed': len(mismatch) == 0, 'rtol': WEIGHT_RTOL,
            'mismatches': [{'window_key': windows.keys[i], 'observed': given[i], 'expected': expected[i],
                            'relative_error': relative[i]} for i in mismatch]}


def placebo_groups(windows, acted, size, system):
    seed = [20261204, 914, SYSTEMS.index(system) + 1]
    available = sorted(np.flatnonzero(acted), key=lambda i: windows.keys[i].encode('utf-8'))
    rng = np.random.Generator(np.random.PCG64(np.random.SeedSequence(seed)))
    groups = [np.sort(rng.choice(available, size=size, replace=False)).tolist() for _ in range(200)]
    return seed, groups


def group_check(geometry, acted):
    if not acted.any():
        return True
    expected_cut = float(np.quantile(geometry['distance'][acted], .80))
    expected = acted & (geometry['distance'] > expected_cut)
    return (geometry['cut'] == expected_cut and np.array_equal(geometry['members'], expected)
            and (not expected.any() or geometry['sigma'] >= geometry['pi']))


def placebo_check(groups, acted, size):
    available = set(np.flatnonzero(acted))
    return len(groups) == 200 and all(len(g) == size and len(set(g)) == size and set(g) <= available for g in groups)


def check_prelabel(windows, payload, system, seed, groups):
    a = payload['acted']
    if not a.any():
        return {'1': True, '2': True, '3': True}
    d1, d2 = payload['first'], payload['second']
    h = a & ~payload['n6_acted']
    size = int(d1['members'].sum())
    expected_seed, expected_members = placebo_groups(windows, a, size, system)
    return {'1': group_check(d1, a) and group_check(d2, a),
            '2': bool((np.abs(d2['distance'][h] - d1['distance'][h]) <= TOL).all()),
            '3': placebo_check(groups, a, size) and seed == expected_seed and groups == expected_members}


def _json(value):
    if isinstance(value, np.ndarray):
        return _json(value.tolist())
    if isinstance(value, np.generic):
        return _json(value.item())
    if isinstance(value, float) and not math.isfinite(value):
        return None
    if isinstance(value, (list, tuple)):
        return [_json(entry) for entry in value]
    if isinstance(value, dict):
        return {str(k): _json(v) for k, v in value.items()}
    return value


def _write(path, value):
    data = (json.dumps(_json(value), separators=(',', ':'), sort_keys=True, ensure_ascii=False, allow_nan=False) + '\n').encode('utf-8')
    with path.open('xb') as out:
        out.write(data)
    return hashlib.sha256(data).hexdigest()


def seal_prelabel(system_inputs, output_dir, code_digests):
    """Private directory is provided by the authorized caller; normal return is a single bool."""
    passed = True
    destination = Path(output_dir)
    manifest = {}
    for system in SYSTEMS:
        windows, ledger_digests, arrays = system_inputs[system]
        weights = None
        try:
            weights = _weight_check(windows)
            if not weights['passed']:
                raise ValueError('alpha differs from the three-level weights implied by the mapping')
            computed = _geometry(windows, **arrays)
            seed, groups = placebo_groups(windows, computed['acted'], int(computed['first']['members'].sum()), system)
            checks = check_prelabel(windows, computed, system, seed, groups)
            body = {**computed, 'placebo_seed': seed, 'placebo_members': groups, 'checks': checks}
            passed = passed and all(checks.values())
        except (ValueError, TypeError, IndexError, KeyError) as exc:
            body = {'checks': {'input_failure': str(exc)}}
            passed = False
        body.update(system=system, keys=windows.keys, alpha=windows.alpha, ledger_digests=ledger_digests, weight_check=weights,
                    mapping=list(zip(windows.keys, windows.recording, windows.day, windows.city, windows.vehicle, windows.date)),
                    weight_counts=windows.binding(), code_digests=code_digests)
        name = f'{system}.json'
        manifest[name] = _write(destination / name, body)
    _write(destination / 'sha256.json', manifest)
    return bool(passed)


def read_after_connection(system, directory, windows, ledger_digests):
    """Read and verify the private package at the caller's sole authorized post-connection stage."""
    root = Path(directory)
    manifest = json.loads((root / 'sha256.json').read_bytes())
    name = f'{system}.json'
    data = (root / name).read_bytes()
    if hashlib.sha256(data).hexdigest() != manifest[name]:
        raise ValueError('sealed payload digest mismatch')
    body = json.loads(data)
    mapping = [list(row) for row in zip(windows.keys, windows.recording, windows.day, windows.city, windows.vehicle, windows.date)]
    if (body['system'] != system or body['mapping'] != mapping or body['keys'] != list(windows.keys)
            or body['ledger_digests'] != ledger_digests or not np.array_equal(windows.alpha, body['alpha'])
            or body['checks'] != {'1': True, '2': True, '3': True}):
        raise ValueError('sealed payload does not match the connected window identity')
    for k in ('acted', 'n6_acted', 'top1_change', 'nearest_change'):
        body[k] = np.array(body[k], dtype=bool)
    for group in ('first', 'second'):
        body[group]['distance'] = np.array(body[group]['distance'], dtype=np.float64)
        body[group]['members'] = np.array(body[group]['members'], dtype=bool)
    return body
