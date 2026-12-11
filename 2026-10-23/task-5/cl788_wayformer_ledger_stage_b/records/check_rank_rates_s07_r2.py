"""Acceptance checks for the Supplement 07 shared metric, source and two readbacks."""

import argparse
import ast
import base64
from collections import Counter, defaultdict
import csv
import io
import json
import math
from pathlib import Path
import sys

import numpy as np

from check_rank_rates_s06 import (fixture_agents, independent_distances, independent_rng, percentile,
                                  scalar_boundary, scalar_ordered)
from receive_autobot_s07 import payload

TASK = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(TASK / 'code'))

import rank_rates_s06 as original
import rank_rates_s07_r2 as rate
import export_autobot_s07 as source

S06_SUMMARY = TASK / 'records/s06_rank_rates_01/RANK_RATES_SUMMARY.json'
S06_SHA = '5100458985aecef7a669d2ff7148185c2effc01b78170c5ed0476d56882e553c'
GATE_K = TASK.parent / 'cl286_noise_controls_execution/stageB/fetched/s29/gates/GATE_K.json'
GATE_K_SHA = 'aaa496a92b76132ad9750b313f49eebca6304b89daf882f60fd386943bdab0ff'


def check(label, actual, expected):
    print(f'{label}: observed={actual!r} expected={expected!r}', flush=True)
    rate.check(label, actual, expected)


def rejected(call):
    try:
        call()
    except ValueError:
        return True
    return False


def scientific_code():
    def functions(path):
        return {node.name: node for node in ast.parse(Path(path).read_bytes()).body if isinstance(node, ast.FunctionDef)}

    class OccupiedSlots(ast.NodeTransformer):
        def visit_Name(self, node):
            if node.id == 'K':
                return ast.copy_location(ast.Name(id='k', ctx=node.ctx), node)
            return node

    old, new = functions(original.__file__), functions(rate.__file__)
    old['search'] = OccupiedSlots().visit(old['search'])
    names = ('frozen_functions', 'anchor', 'source_distance', 'shifted_distance', 'rank_violated',
             'valid_max', 'outside_min', 'boundary', 'search', 'n2_sources', 'n2', 'measure_window', 'aggregate')
    check('shared scientific functions with K parameterized', sum(ast.dump(old[name]) == ast.dump(new[name])
                                                               for name in names), len(names))


def fixture_projection(native, candidates):
    fields = {prefix + name: x for prefix, arrays in (('s0_', native), ('cand_', candidates)) for name, x in arrays.items()}
    extended = {}
    for name, arr in fields.items():
        extended[name] = np.repeat(arr, 7, axis=1) if arr.ndim == 3 or name.endswith('mask') else arr
    buffer = io.BytesIO()
    np.savez(buffer, **extended)
    buffer.seek(0)
    with np.load(buffer, allow_pickle=False) as shard:
        projected = source.project(shard, 14, 2)
    check('last history frame keeps the original bits', all(
        (projected[prefix + field].tobytes() == arr[:, -1:, :2].tobytes())
        for prefix, batch in (('s0_', native), ('cand_', candidates))
        for field, arr in batch.items() if field in ('obj_trajs', 'obj_trajs_pos')), True)
    batches = [{name: projected[prefix + name] for name in rate.AGENT_FIELDS} for prefix in ('s0_', 'cand_')]
    return rate.Window(*batches, 14, 2)


def independent_search(window, method, noise):
    k, L, a_idx, w_idx, amp = window.occupied, window.L, 3, 72, 3.0
    n = k * L
    angles = n if method == 'N1' else n * k
    deltas = independent_rng(method, a_idx, w_idx, angles, amp)
    plan = [(q, noise['noise_moves'](method, q, k, L, deltas)) for q in range(n)]
    full_rows = noise['build_noise_rows'](window.native, plan)
    before = independent_distances(window.native)[1:]
    outside = independent_distances(window.candidates)
    reference = Counter(inputs=n)
    histogram = Counter()
    for q, moves in plan:
        after = independent_distances({key: array[q] for key, array in full_rows.items()})[1:]
        reference.update(rank_violations=int(not scalar_ordered(after)), rank_violations_before=int(not scalar_ordered(before)))
        events = scalar_boundary(before, after, outside, outside)
        for field in ('boundary_inputs', 'boundary_comparable', 'boundary_outward', 'boundary_before'):
            reference[field] += events.get(field, 0)
        if method == 'N1':
            moved = moves[0][0] - 1
            histogram[sum(v < after[moved] for v in after) - sum(v < before[moved] for v in before)] += 1
    return dict(reference), dict(histogram)


def independent_n2(window, noise):
    k, L, a_idx, w_idx, amp = window.occupied, window.L, 1, 72, 0.1
    vectors = independent_rng('N2', a_idx, w_idx, k + L, amp)
    native = {name: x.copy() for name, x in window.native.items()}
    candidates = {name: x.copy() for name, x in window.candidates.items()}
    for i, vector in enumerate(vectors[:k], 1):
        noise['shift_row'](native, i, vector)
    for i, vector in enumerate(vectors[k:]):
        noise['shift_row'](candidates, i, vector)
    before, after = independent_distances(window.native)[1:], independent_distances(native)[1:]
    outside_before, outside_after = independent_distances(window.candidates), independent_distances(candidates)
    totals = Counter()
    for remove in (None, *range(k)):
        for insert in ((None,) if remove is None else (None, *range(L))):
            inside0 = [x for i, x in enumerate(before) if i != remove]
            inside1 = [x for i, x in enumerate(after) if i != remove]
            if insert is not None:
                inside0.append(outside_before[insert])
                inside1.append(outside_after[insert])
            totals.update(inputs=1, rank_violations=int(not scalar_ordered(inside1)),
                          rank_violations_before=int(not scalar_ordered(inside0)))
            totals.update(scalar_boundary(inside0, inside1, [v for i, v in enumerate(outside_before) if i != insert],
                                          [v for i, v in enumerate(outside_after) if i != insert]))
    return dict(totals), {}


def fixture():
    scientific_code()
    tree = ast.parse(Path(rate.__file__).read_bytes())
    calls = [n for n in ast.walk(tree) if isinstance(n, ast.Call) and isinstance(n.func, ast.Name)
             and n.func.id == 'read_window']
    check('full-run window reader gets the configured slot budget',
          [[ast.unparse(arg) for arg in call.args] for call in calls], [['archive', 'row', 'max_slots']])
    frozen = json.loads(rate.verified_read(GATE_K, GATE_K_SHA))
    check('CL286 launch/cache binding', frozen['bindings']['cache_header_sha256'], source.CACHE_HEADER)
    check('CL286 three seeds and coverage', (frozen['passed'], frozen['cross_seed_identities_equal'],
          frozen['expected_formal_counts'], list(frozen['formal_counts'].values())),
          (True, True, source.EXPECTED, [source.EXPECTED] * 3))
    probe = b'cache bytes'
    digest = source.sha256(probe).hexdigest()
    check('bound bytes accepted', source.verified('fixture', probe, digest), probe)
    check('one changed cache byte refused', rejected(lambda: source.verified('fixture', b'Cache bytes', digest)), True)
    names = {key + '.npy' for key in source.HISTORY | source.CONTEXT | source.FEATURES}
    check('known label-free cache schema', source.history_fields(names), None)
    check('one extra unbound field refused', rejected(lambda: source.history_fields(names | {'unexpected.npy'})), True)
    check('one bounded archive payload', payload(b'S07_PAYLOAD ' + base64.b64encode(probe) +
          b'\nS07_REMOTE_DONE {"host":241}\n'), (probe, {'host': 241}))
    noise = rate.frozen_functions()
    check('14-slot angle counts N1/N1b/N2 for L=2', [noise['n_angles'](method, 14, 2) for method in rate.METHODS],
          [28, 392, 16])
    batch = noise['draw_vectors'](3, 0, 72, 14, 0.1)
    check('N1b joint displacement sqrt(14) times amplitude', math.isclose(np.linalg.norm(batch), math.sqrt(14) * 0.1), True)
    check('one changed amplitude ordinal changes random bytes', bool(
          batch.tobytes() != noise['draw_vectors'](3, 1, 72, 14, 0.1).tobytes()), True)
    native = fixture_agents([(0., 0.), *((i / 3, 0.) for i in range(1, 15))])
    candidates = fixture_agents([(4.7, 0.), (4.9, 0.)])
    native['obj_trajs_mask'][13, -1] = False
    window = rate.Window(native, candidates, 14, 2)
    projected = fixture_projection(native, candidates)
    for method in ('N1', 'N1b'):
        expected = independent_search(window, method, noise)
        check(method + ' projected metric vs full frozen input shifts',
              rate.search(projected, method, 3, 3.0, 72, noise), expected)
    check('N2 projected metric vs full independent S0/D/R enumeration',
          rate.n2(projected, 1, 0.1, 72, noise), independent_n2(window, noise))
    check('boundary tie', rate.boundary(9., 10., 10., 9.)['boundary_outward'], 0)
    check('one changed nearest candidate flips outcome', rate.boundary(9., 10., 9.99, 9.)['boundary_outward'], 1)
    check('ascending distances valid', bool(rate.rank_violated(np.array([1., 2., 3.]))), False)
    check('one changed distance inverts order', bool(rate.rank_violated(np.array([1., 2., 1.5]))), True)
    print('S07_FIXTURE_PASS', flush=True)


def regression(destination):
    expected = json.loads(rate.verified_read(S06_SUMMARY, S06_SHA))
    current = json.loads((destination / 'RANK_RATES_SUMMARY.json').read_bytes())
    keys = ('windows', 'rows', 'results', 'by_window_sha256')
    base = {key: expected[key] for key in keys}
    measured = {key: current[key] for key in keys}
    check('Wayformer byte-identical per-window CSV', rate.file_sha(destination / 'RANK_RATES_BY_WINDOW.csv'),
          expected['by_window_sha256'])
    check('Wayformer every reported count and rate group',
          [json.dumps(x, sort_keys=True) == json.dumps(y, sort_keys=True)
           for x, y in zip(measured['results'], base['results'])], [True] * 10)
    canonical = lambda value: json.dumps(value, sort_keys=True, ensure_ascii=False)
    check('all scientific summary fields exactly equal', canonical(measured) == canonical(base), True)
    measured['results'][0]['all']['rank_violations'] += 1
    check('one changed summary count fails exact comparison', canonical(measured) != canonical(base), True)
    print('S07_REGRESSION_PASS groups=10 partitions=30 windows=2915 csv_bytes_equal=true', flush=True)


def readback(destination):
    summary = json.loads((destination / 'RANK_RATES_SUMMARY.json').read_bytes())
    csv_path = destination / 'RANK_RATES_BY_WINDOW.csv'
    check('AutoBot recorded CSV SHA', rate.file_sha(csv_path), summary['by_window_sha256'])
    groups, windows = defaultdict(list), {}
    with csv_path.open(encoding='utf-8', newline='') as file:
        for row in csv.DictReader(file):
            wid, i, k, L = row['window_id'], int(row['window_index']), int(row['occupied_slots']), int(row['L'])
            rate.check('consistent per-window identity', windows.setdefault(i, (wid, k, L)), (wid, k, L))
            method = row['experiment']
            counts = {key: int(row[key]) for key in rate.RATE_FIELDS}
            expected = (1 + k + k * L) if method == 'N2' else k * L
            rate.check('per-window input and boundary denominators',
                       (counts['inputs'], counts['boundary_inputs']), (expected, expected if L else 0))
            rate.check('no more than 14 occupied slots', (0 <= k <= 14, L > 0 and k != 14), (True, False))
            for key, value in counts.items():
                denominator = counts['boundary_inputs'] if key.startswith('boundary') else expected
                rate.check(key + ' within denominator', 0 <= value <= denominator, True)
            counts.update(wid=wid, L=L, moves=json.loads(row['rank_delta_counts'] or '{}'))
            groups[(method, int(row['amplitude_index']), float(row['amplitude_m']))].append(counts)
    check('unique 2915 indexed windows', sorted(windows) == list(range(2915)), True)
    check('UTF-8 window order', all(windows[i][0].encode('utf-8') < windows[i+1][0].encode('utf-8')
          for i in range(2914)), True)
    check('CL286 positive candidate count and L=0', sum(L == 0 for _, _, L in windows.values()), 460)
    check('ten full groups and 29150 CSV rows', (len(groups), sum(map(len, groups.values()))), (10, 29150))
    for entry in summary['results']:
        key = (entry['experiment'], entry['amplitude_index'], entry['amplitude_m'])
        rows = groups.pop(key)
        check(f'{key} unique windows and CL286 input totals',
              (len({row['wid'] for row in rows}), sum(row['inputs'] for row in rows)),
              (2915, source.EXPECTED['actions' if key[0] == 'N2' else 'sum_kL']))
        for tag, partition in (('all', rows), ('L0', [r for r in rows if not r['L']]),
                               ('positive_L', [r for r in rows if r['L']])):
            found = entry[tag]
            sums = {field: sum(row[field] for row in partition) for field in rate.RATE_FIELDS}
            rate.check(f'{key} {tag} summed counts', {field: found[field] for field in sums}, sums)
            fractions = [r['rank_violations']/r['inputs'] for r in partition if r['inputs']]
            rate.check(f'{key} {tag} window coverage', (found['windows'], found['windows_with_inputs']),
                       (len(partition), len(fractions)))
            rate.check(f'{key} {tag} rank fraction', found['rank_fraction'],
                       sums['rank_violations'] / sums['inputs'] if sums['inputs'] else None)
            for field, ratio in found['boundary_fractions'].items():
                rate.check(field + ' exact ratio', ratio, sums[field] / sums['boundary_inputs'] if sums['boundary_inputs'] else None)
            for field, p in (('window_median', 0.5), ('window_p90', 0.9), ('window_max', 1.)):
                value, expect = found[field], percentile(fractions, p)
                rate.check(field + ' recomputed', value == expect or math.isclose(value, expect, abs_tol=2e-16), True)
            histogram = Counter()
            for row in partition:
                histogram.update(row['moves'])
            rate.check('N1 individual rank change histogram', dict(histogram), found['rank_delta_counts'])
            if key[0] == 'N1':
                rate.check('N1 histogram denominator', sum(histogram.values()), sums['inputs'])
        print('S07_GROUP', json.dumps(dict(experiment=key[0], amplitude_m=key[2], overall=entry['all'],
                                         L0=entry['L0']), sort_keys=True), flush=True)
    check('all groups consumed', len(groups), 0)
    print('S07_READBACK_PASS groups=10 partitions=30 rows=29150', flush=True)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    modes = parser.add_mutually_exclusive_group()
    modes.add_argument('--regression', type=Path)
    modes.add_argument('--readback', type=Path)
    args = parser.parse_args()
    if args.regression:
        regression(args.regression)
    elif args.readback:
        readback(args.readback)
    else:
        fixture()
