"""Check rank rates on a controlled fixture and read back the full CSV independently."""

from collections import Counter, defaultdict
import argparse
import csv
import itertools
import json
import math
from pathlib import Path
import sys
import tarfile

import numpy as np


TASK = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(TASK / 'code'))
import rank_rates_s06 as rate


def check(label, observed, expected):
    print(f'{label}: observed={observed!r}, expected={expected!r}', flush=True)
    rate.check(label, observed, expected)


def independent_rng(method, a_idx, w_idx, count, amplitude):
    seed = [20261117, {'N1': 1, 'N1b': 3, 'N2': 2}[method], a_idx, w_idx]
    rng = np.random.Generator(np.random.PCG64(np.random.SeedSequence(seed)))
    return np.array([(amplitude * np.cos(2.0 * np.pi * u), amplitude * np.sin(2.0 * np.pi * u))
                     for u in (rng.random() for _ in range(count))])


def fixture_agents(positions):
    positions = np.array(positions, dtype=np.float32)
    data = np.arange(len(positions) * 3 * 4, dtype=np.float32).reshape(-1, 3, 4)
    data[:, -1, :2] = positions
    mask = np.ones(data.shape[:2], dtype=bool)
    mask[1::7, 1] = False
    xyz = data[..., :3].copy()
    last = xyz[:, -1].copy()
    return dict(obj_trajs=data, obj_trajs_mask=mask, obj_trajs_pos=xyz, obj_trajs_last_pos=last)


def scalar_ordered(values):
    return not any(first > second for first, second in itertools.combinations(values, 2))


def scalar_boundary(before, after, outside_before, outside_after):
    inside_before = max((v for v in before if v < 1e10), default=-math.inf)
    inside_after = max((v for v in after if v < 1e10), default=-math.inf)
    before_min = min((v for v in outside_before if v < 1e10), default=math.inf)
    after_min = min((v for v in outside_after if v < 1e10), default=math.inf)
    baseline = inside_before > before_min
    both = inside_after > after_min
    return dict(boundary_inputs=1, boundary_comparable=int(math.isfinite(inside_after) and math.isfinite(before_min)),
                boundary_outward=int(inside_after > before_min), boundary_inward=int(inside_before > after_min),
                boundary_both_moved=int(both), boundary_before=int(baseline),
                boundary_new_both_moved=int(both and not baseline))


def independent_distances(fields):
    history = fields['obj_trajs']
    mask = fields['obj_trajs_mask']
    return [float(np.linalg.norm(row[-1, :2], axis=-1)) if mask[i, -1] else 1e10 for i, row in enumerate(history)]


def compare_search(window, method, noise):
    k, L, w_idx, a_idx, amp = 31, 2, 72, 3, 3.0
    n = k * L
    vectors = independent_rng(method, a_idx, w_idx, noise['n_angles'](method, k, L), amp)
    plan = [(q, noise['noise_moves'](method, q, k, L, vectors)) for q in range(n)]
    actual_rows = noise['build_noise_rows'](window.native, plan)
    before = independent_distances(window.native)[1:]
    nearest = min(v for v in independent_distances(window.candidates) if v < 1e10)
    invalid = 0
    boundary = 0
    histogram = Counter()
    for i, moves in plan:
        after = independent_distances({name: array[i] for name, array in actual_rows.items()})[1:]
        invalid += not scalar_ordered(after)
        boundary += max(v for v in after if v < 1e10) > nearest
        if method == 'N1':
            moved = moves[0][0] - 1
            histogram[sum(v < after[moved] for v in after) - sum(v < before[moved] for v in before)] += 1
    result, rank_change = rate.search(window, method, a_idx, amp, w_idx, noise)
    check(method + ' vectorized output vs actual frozen full-input shifts',
          (result['inputs'], result['rank_violations'], result['boundary_outward'], rank_change),
          (n, invalid, boundary, dict(histogram)))


def compare_n2(window, noise):
    k, L, w_idx, a_idx, amp = 31, 2, 72, 1, 0.1
    vectors = independent_rng('N2', a_idx, w_idx, k + L, amp)
    native = {name: x.copy() for name, x in window.native.items()}
    candidates = {name: x.copy() for name, x in window.candidates.items()}
    for i, vector in enumerate(vectors[:k], start=1):
        noise['shift_row'](native, i, vector)
    for i, vector in enumerate(vectors[k:]):
        noise['shift_row'](candidates, i, vector)
    reference_before, reference_after = independent_distances(window.native)[1:], independent_distances(native)[1:]
    candidates_before, candidates_after = independent_distances(window.candidates), independent_distances(candidates)
    deltas = Counter()
    for removed in [None, *range(k)]:
        keep = [i for i in range(k) if i != removed]
        for inserted in ([None] if removed is None else [None, *range(L)]):
            inside_before = [reference_before[i] for i in keep]
            inside_after = [reference_after[i] for i in keep]
            if inserted is not None:
                inside_before.append(candidates_before[inserted])
                inside_after.append(candidates_after[inserted])
            deltas.update(inputs=1, rank_violations=int(not scalar_ordered(inside_after)),
                          rank_violations_before=int(not scalar_ordered(inside_before)))
            deltas.update(scalar_boundary(inside_before, inside_after,
                                          [v for i, v in enumerate(candidates_before) if i != inserted],
                                          [v for i, v in enumerate(candidates_after) if i != inserted]))
    result, _ = rate.n2(window, a_idx, amp, w_idx, noise)
    check('N2 S0/D/R and both boundary directions vs independent full-action enumeration', result, dict(deltas))


def check_shift(window, noise):
    source = window.native
    delta = np.array([0.1234567891, -0.2345678912], dtype=np.float64)
    expected = {name: array.copy() for name, array in source.items()}
    slot = 1
    frames = np.flatnonzero(source['obj_trajs_mask'][slot])
    for name in ('obj_trajs', 'obj_trajs_pos'):
        for frame in frames:
            for j in (0, 1):
                expected[name][slot, frame, j] = float(source[name][slot, frame, j]) + float(delta[j])
    for j in (0, 1):
        expected['obj_trajs_last_pos'][slot, j] = float(source['obj_trajs_last_pos'][slot, j]) + float(delta[j])
    actual = {name: array.copy() for name, array in source.items()}
    noise['shift_row'](actual, slot, delta)
    moved = [name for name in source if actual[name].tobytes() != expected[name].tobytes()]
    check('frozen shift updates designated fields and leaves every other byte intact', moved, [])
    actual['obj_trajs'][0, 0, 0] += 1
    check('single changed ego value is detected',
          [name for name in source if actual[name].tobytes() != expected[name].tobytes()], ['obj_trajs'])


def fixture():
    noise = rate.frozen_functions()
    check('CL447 train plan and CL133 development source', rate.writer_provenance()['equal'], True)
    for method in rate.METHODS:
        observed = noise['draw_vectors'](noise['EXP'][method], 1, 72, 93, 0.1)
        expected = independent_rng(method, 1, 72, 93, 0.1)
        check(method + ' frozen and independently reconstructed vectors match', observed.tobytes() == expected.tobytes(), True)
        wrong_index = independent_rng(method, 0, 72, 93, 0.1)
        check(method + ' one changed amplitude index is detected', observed.tobytes() == wrong_index.tobytes(), False)
    check('31-slot angle counts N1/N1b/N2', [noise['n_angles'](method, 31, 2) for method in rate.METHODS], [62, 1922, 33])
    batch = noise['draw_vectors'](3, 0, 0, 31, 0.1)
    check('N1b joint magnitude equals sqrt(31)*delta', math.isclose(float(np.linalg.norm(batch)), math.sqrt(31) * 0.1), True)

    tied = np.array([1.0, 1.0, 1e10, 1e10], dtype=np.float32)
    check('equal distances and equal invalid sentinels are allowed', bool(rate.rank_violated(tied)), False)
    check('invalid sentinel followed by a nearer valid row is an inversion', bool(rate.rank_violated(tied[[0, 2, 1, 3]])), True)
    check('top-K edge excludes invalid candidates', float(rate.outside_min(np.array([1e10]), np.array([False]))[0]), math.inf)
    check('top-K edge excludes the inserted candidate', rate.outside_min(np.array([10.0, 12.0]), np.array([True, True]))[1].tolist(), [12., 10.])
    check('exact boundary tie does not cross', rate.boundary(9., 10., 10., 9.)['boundary_outward'], 0)
    check('one nearest-candidate distance change crosses', rate.boundary(9., 10., 9.99, 9.)['boundary_outward'], 1)
    check('past outside crossing broadcasts to all given inputs', rate.boundary(11., np.array([9., 12.]), 10.)['boundary_before'], 2)

    native = fixture_agents([(0., 0.), *((i / 3, 0.) for i in range(1, 32))])
    candidates = fixture_agents([(10.4, 0.), (11.8, 0.)])
    native['obj_trajs_mask'][31, -1] = False
    window = rate.Window(native, candidates, 31, 2)
    check_shift(window, noise)
    compare_search(window, 'N1', noise)
    compare_search(window, 'N1b', noise)
    compare_n2(window, noise)
    zero_l = rate.Window(native, {name: array[:0] for name, array in candidates.items()}, 31, 0)
    check('L=0 keeps N2 S0/D inputs and has no N1/N1b draws',
          (rate.search(zero_l, 'N1', 0, 0.1, 0, noise)[0]['inputs'],
           rate.search(zero_l, 'N1b', 0, 0.1, 0, noise)[0]['inputs'],
           rate.n2(zero_l, 0, 0.01, 0, noise)[0]['inputs']), (0, 0, 32))

    i3 = json.loads(rate.verified_read(TASK / 'records/i3_r5_actual/I3_SUMMARY.json',
                                     '670bf6352a37b05b3852d37cae3306f61609fbf8ce2b8bd63e905b8282a0f44c'))
    i3_rows = {row['wid']: row for row in i3['rows']}
    check('I3 binding has four prior windows', len(i3_rows), 4)
    inversion_confirmed = False
    with tarfile.open(rate.ARCHIVE, 'r:') as archive:
        rehearsal = [row for row in rate.cache_index(archive) if row['window_id'] in i3_rows]
        check('found all four I3 windows in the full archive', len(rehearsal), 4)
        for row in rehearsal:
            window = rate.read_window(archive, row)
            xy, valid = rate.anchor(window.native, slice(1, window.occupied + 1))
            before = rate.source_distance(xy, valid)
            check('I3 native ' + row['window_id'], int(rate.rank_violated(before)), i3_rows[row['window_id']]['violating_actions']['S0'])
            check('I3 native expected zero ' + row['window_id'], int(rate.rank_violated(before)), 0)
            pairs = np.flatnonzero(valid[:-1] & valid[1:] & (before[:-1] < before[1:]))
            if not inversion_confirmed and pairs.size:
                first = int(pairs[0])
                swapped_xy = xy.copy()
                swapped_xy[[first, first + 1]] = swapped_xy[[first + 1, first]]
                check(f'real I3 reverse adjacent valid slots {first+1}/{first+2}',
                      bool(rate.rank_violated(rate.source_distance(swapped_xy, valid))), True)
                inversion_confirmed = True
    check('real-window inversion witness', inversion_confirmed, True)
    print('S06_FIXTURE_PASS', flush=True)


def percentile(values, fraction):
    values = sorted(values)
    if not values:
        return None
    p = (len(values) - 1) * fraction
    low = math.floor(p)
    high = math.ceil(p)
    return values[low] + (p - low) * (values[high] - values[low])


def readback(destination):
    csv_path = destination / 'RANK_RATES_BY_WINDOW.csv'
    summary = json.loads((destination / 'RANK_RATES_SUMMARY.json').read_bytes())
    check('CSV bytes', rate.file_sha(csv_path), summary['by_window_sha256'])
    with csv_path.open(encoding='utf-8', newline='') as source:
        result_rows = list(csv.DictReader(source))
    check('CSV row count', len(result_rows), 29150)
    groups, windows = defaultdict(list), {}
    for row in result_rows:
        j = int(row['window_index'])
        window_id = row['window_id']
        L, k = int(row['L']), int(row['occupied_slots'])
        rate.check('same window identity within ten rows', windows.setdefault(j, (window_id, L, k)), (window_id, L, k))
        method = row['experiment']
        expected = k * L if method != 'N2' else 1 + k + k * L
        rate.check('action denominator for ' + window_id, int(row['inputs']), expected)
        rate.check('boundary denominator for ' + window_id, int(row['boundary_inputs']), expected if L else 0)
        for field in rate.RATE_FIELDS:
            if field.endswith('_inputs') or field == 'inputs':
                continue
            denominator = int(row['boundary_inputs']) if field.startswith('boundary_') else expected
            rate.check(field + ' within denominator', 0 <= int(row[field]) <= denominator, True)
        groups[(method, int(row['amplitude_index']), float(row['amplitude_m']))].append(row)
    check('all indices present', sorted(windows) == list(range(2915)), True)
    check('UTF-8 window order', all(windows[j][0].encode('utf-8') < windows[j+1][0].encode('utf-8') for j in range(2914)), True)
    check('L=0 window count', sum(L == 0 for _, L, _ in windows.values()), 1000)
    check('all experiment/amplitude groups', len(groups), 10)
    for entry in summary['results']:
        key = (entry['experiment'], entry['amplitude_index'], entry['amplitude_m'])
        rows = groups.pop(key)
        check(f'{key} has unique windows', (len(rows), len({row['window_id'] for row in rows})), (2915, 2915))
        expected_total = 2563170 if key[0] == 'N2' else 2484681
        check(f'{key} total inputs', sum(int(row['inputs']) for row in rows), expected_total)
        for tag, group in (('all', rows), ('L0', [row for row in rows if int(row['L']) == 0]),
                           ('positive_L', [row for row in rows if int(row['L']) > 0])):
            found = entry[tag]
            fractions = [int(row['rank_violations']) / int(row['inputs']) for row in group if int(row['inputs'])]
            for field in rate.RATE_FIELDS:
                rate.check(f'{key} {tag} {field} sum', found[field], sum(int(row[field]) for row in group))
            rate.check(f'{key} {tag} window support', (found['windows'], found['windows_with_inputs']), (len(group), len(fractions)))
            rate.check(f'{key} {tag} rate', found['rank_fraction'],
                       found['rank_violations'] / found['inputs'] if found['inputs'] else None)
            for field, fraction in found['boundary_fractions'].items():
                rate.check(f'{key} {tag} {field} rate', fraction,
                           found[field] / found['boundary_inputs'] if found['boundary_inputs'] else None)
            comparison = [percentile(fractions, p) for p in (0.5, 0.9, 1.0)]
            measured = [found[field] for field in ('window_median', 'window_p90', 'window_max')]
            rate.check(f'{key} {tag} window quantiles',
                       all(a == b or math.isclose(a, b, abs_tol=2e-16) for a, b in zip(comparison, measured)), True)
            histogram = Counter()
            for row in group:
                if row['rank_delta_counts']:
                    histogram.update(json.loads(row['rank_delta_counts']))
            rate.check(f'{key} {tag} rank changes', dict(histogram), found['rank_delta_counts'])
            if key[0] == 'N1':
                rate.check(f'{key} {tag} move count', sum(histogram.values()), found['inputs'])
        print('S06_GROUP', json.dumps(dict(experiment=key[0], amplitude_m=key[2], overall=entry['all'], L0=entry['L0']),
                                     ensure_ascii=True), flush=True)
    check('matched all reported groups', len(groups), 0)
    print('S06_READBACK_PASS', flush=True)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--readback', type=Path)
    args = parser.parse_args()
    if args.readback is None:
        fixture()
    else:
        readback(args.readback)
