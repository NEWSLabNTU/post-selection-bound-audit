# CL889: replace v1 line 98's three-column assumption with check_index_layout.
# Keep v1 line 145's per-action identity comparison on the first three columns.
# read_layout/main carry the observed file shape into the machine-readable output.
import csv
import hashlib
import io
import json
import sys
from pathlib import Path

import numpy as np


BASE = Path('/home/thsxw/cl131')
FEATURES = BASE / 'policy_pipeline_v1_0/features'
SEEDS = (20261006, 20261007, 20261008)
POLICIES = ('S-PI-med', 'S-PI-mean')
CELLS = ('00', '01', '10', '11')
TOL_MM = 1e-6


def equal(check, observed, expected):
    if observed != expected:
        raise ValueError(f'{check}: observed {observed!r}; expected {expected!r}')


def verified_bytes(path, expected):
    data = path.read_bytes()
    equal(str(path), hashlib.sha256(data).hexdigest(), expected)
    return data


def csv_rows(data):
    return list(csv.DictReader(io.StringIO(data.decode('utf-8'), newline='')))


def shard(ledger, entry):
    relative = Path(entry['file'])
    path = (ledger / relative).resolve()
    equal('ledger shard directory', path.parent, (ledger / 'w').resolve())
    equal('ledger shard extension', path.suffix, '.npz')
    data = verified_bytes(path, entry['sha256'])
    with np.load(io.BytesIO(data), allow_pickle=False) as z:
        return tuple(z[key] for key in ('a_type', 'traj', 'probs', 'top1', 'o_slot', 'i_index'))


def top_modes(probs):
    return np.argmax(np.asarray(probs, dtype=np.float64), axis=1)


def distances(traj, replace, s0, kb):
    native = traj[s0, :, :30, :2].astype(np.float64)
    chosen = traj[replace, kb, :30, :2].astype(np.float64)
    return 1000.0 * np.linalg.norm(native[None] - chosen[:, None], axis=-1).sum(axis=-1) / 30


def check_selected(context, row, offset, m, d, expected_m, expected_d):
    j = row - offset
    if not 0 <= j < len(m):
        raise ValueError(f'P2 {context}: observed row {row}; expected [{offset}, {offset + len(m)})')
    equal(f'P2 {context} m at row {row}', int(m[j]), expected_m)
    error = abs(float(d[j]) - expected_d)
    if not error <= TOL_MM:
        raise ValueError(f'P2 {context} row {row}: observed {d[j]} mm; expected {expected_d} mm ± {TOL_MM}')
    return j, error


def ratio(numerator, denominator):
    return numerator / denominator if denominator else None


def summary(counts, same):
    c00, c01, c10, c11 = map(int, counts)
    n = c00 + c01 + c10 + c11
    a, b = c10 + c11, c01 + c11
    return {'n': n, 'cells': dict(zip(CELLS, (c00, c01, c10, c11))),
            'A': ratio(a, n), 'B': ratio(b, n), 'intersection_over_union': ratio(c11, c01 + c10 + c11),
            'B_given_A': ratio(c11, a), 'A_given_B': ratio(c11, b),
            'm_eq_kB_in_B_count': int(same), 'm_eq_kB_given_B': ratio(int(same), b)}


def quantiles(values, probabilities):
    return np.quantile(values, probabilities).tolist() if len(values) else [None] * len(probabilities)


def check_index_layout(index, counts):
    equal('replacement index dimensions', index.ndim, 2)
    equal('replacement index rows', index.shape[0], sum(counts))
    if index.shape[1] < 3:
        raise ValueError(f'replacement index columns: observed {index.shape[1]}; expected at least 3')
    windows = np.repeat(np.arange(len(counts)), counts)
    mismatches = np.flatnonzero(index[:, 0] != windows)
    if len(mismatches):
        row = int(mismatches[0])
        raise ValueError(f'replacement index window at row {row}: observed {index[row, 0]}; expected {windows[row]}')
    return {'observed_shape': list(index.shape), 'expected_rows': sum(counts), 'minimum_columns': 3,
            'window_column_rows_compared': len(windows), 'window_column_mismatches': 0}


def read_layout(config):
    sources = config['features']
    eval_rows = csv_rows(verified_bytes(FEATURES / 'eval_windows.csv', sources['eval_windows.csv']))
    repl_rows = csv_rows(verified_bytes(FEATURES / 'windows_index.csv', sources['windows_index.csv']))
    index = np.load(io.BytesIO(verified_bytes(FEATURES / 'index_oi.npy', sources['index_oi.npy'])), allow_pickle=False)
    windows = [r['window_id'] for r in eval_rows]
    equal('evaluation order', windows, sorted(set(windows)))
    layout = {}
    offset = 0
    for widx, row in enumerate(repl_rows):
        equal('window index', int(row['widx']), widx)
        equal('replacement offset', int(row['row_offset']), offset)
        count = int(row['n_rows'])
        layout[row['window_id']] = (widx, offset, count)
        offset += count
    layout_check = check_index_layout(index, [int(row['n_rows']) for row in repl_rows])
    equal('replaceable windows', set(layout), {r['window_id'] for r in eval_rows if int(r['replaceable']) == 1})
    return eval_rows, layout, index[:, :3], layout_check


def count_seed(seed, config, eval_rows, layout, index):
    ledger = BASE / f'formal_s{seed}/ledger'
    source = config['seeds'][str(seed)]
    verified_bytes(ledger / 'HEADER.json', source['header'])
    entries = [json.loads(line) for line in verified_bytes(ledger / 'LEDGER.jsonl', source['ledger']).splitlines()]
    by_window = {entry['window_id']: entry for entry in entries}
    equal(f'{seed} ledger unique windows', len(by_window), len(entries))
    per_window = BASE / f'cl247_bias/real/out/PER_WINDOW_s{seed}.csv'
    rows = csv_rows(verified_bytes(per_window, source['csv']))
    windows = [row['window_id'] for row in eval_rows]
    equal(f'{seed} ledger coverage', set(by_window), set(windows))
    equal(f'{seed} CSV order', [row['window_id'] for row in rows], windows)
    all_counts = np.zeros(4, dtype=np.int64)
    all_same = 0
    expected_replacements = 0
    check_kb = 0
    shares_a, shares_b = [], []
    chosen = {p: [[] for _ in CELLS] for p in POLICIES}
    selected_same = dict.fromkeys(POLICIES, 0)
    max_error = dict.fromkeys(POLICIES, 0.0)
    for ordinal, (row, ev) in enumerate(zip(rows, eval_rows), 1):
        window = row['window_id']
        context = f'{seed}/{window}'
        kind, traj, probs, stored, slots, candidates = shard(ledger, by_window[window])
        equal(f'{context} shard row count', len(kind), by_window[window]['n_actions'])
        s0s = np.flatnonzero(kind == 0)
        equal(f'{context} S0 row count', len(s0s), 1)
        s0 = int(s0s[0])
        k0 = int(top_modes(probs[s0:s0 + 1])[0])
        equal(f'P3 {context} CSV k0', k0, int(row['k0']))
        equal(f'P3 {context} ledger k0', k0, int(stored[s0]))
        replace = np.flatnonzero(kind == 2)
        expected_replacements += int(np.count_nonzero(kind == 2))
        replaceable = window in layout
        equal(f'{context} replaceable CSV', int(row['replaceable']), int(replaceable))
        equal(f'{context} replacement presence', bool(len(replace)), replaceable)
        if replaceable:
            widx, offset, count = layout[window]
            equal(f'{context} widx', int(ev['widx']), widx)
            equal(f'{context} indexed replacements', len(replace), count)
            expected_index = index[offset:offset + count]
            expected_rows = np.column_stack((np.full(count, widx), slots[replace], candidates[replace]))
            equal(f'{context} indexed replacement identity', np.array_equal(expected_rows, expected_index), True)
            kb = top_modes(probs[replace])
            mismatch = np.flatnonzero(kb != stored[replace])
            if len(mismatch):
                j = int(mismatch[0])
                equal(f'P4 {context} replacement row {offset + j}', int(kb[j]), int(stored[replace[j]]))
            check_kb += len(kb)
            d = distances(traj, replace, s0, kb)
            equal(f'{context} finite ADE', bool(np.isfinite(d).all()), True)
            m = np.argmin(d, axis=1)
            dm = d[np.arange(count), m]
            a, b = m != k0, kb != k0
            cell = 2 * a.astype(np.int8) + b
            same = b & (m == kb)
            all_counts += np.bincount(cell, minlength=4)
            all_same += int(np.count_nonzero(same))
            shares_a.append(float(a.mean()))
            shares_b.append(float(b.mean()))
            for policy in POLICIES:
                if row[f'{policy}|act'] == '1':
                    j, err = check_selected(f'{context}/{policy}', int(row[f'{policy}|best']), offset, m, dm,
                                            int(row[f'decomp|{policy}|m']), float(row[f'decomp|{policy}|ADE_to_m']))
                    chosen[policy][cell[j]].append((dm[j], d[j, k0], d[j, kb[j]]))
                    selected_same[policy] += int(same[j])
                    max_error[policy] = max(max_error[policy], err)
        else:
            for policy in POLICIES:
                equal(f'{context} {policy} nonreplaceable act', row[f'{policy}|act'], '0')
        del kind, traj, probs, stored, slots, candidates
        if ordinal % 250 == 0 or ordinal == len(rows):
            print(f'progress seed={seed} windows={ordinal}/{len(rows)}', file=sys.stderr, flush=True)

    result = {'selected': {}, 'all_replacements': summary(all_counts, all_same)}
    checks = {'P2': {}, 'P3': {'observed': len(rows), 'expected': len(windows), 'mismatches': 0},
              'P4': {'observed': check_kb, 'expected': expected_replacements, 'mismatches': 0}, 'P5': {}}
    for policy, groups in chosen.items():
        stats = summary([len(group) for group in groups], selected_same[policy])
        acts = [row for row in rows if row[f'{policy}|act'] == '1']
        csv_a = sum(int(row[f'decomp|{policy}|m']) != int(row['k0']) for row in acts)
        count_a = stats['cells']['10'] + stats['cells']['11']
        equal(f'P5 {seed} {policy} act coverage', stats['n'], len(acts))
        equal(f'P5 {seed} {policy} A coverage', count_a, csv_a)
        checks['P2'][policy] = {'observed': stats['n'], 'expected': len(acts), 'm_mismatches': 0,
                                'max_error_mm': max_error[policy], 'tolerance_mm': TOL_MM}
        checks['P5'][policy] = {'n': stats['n'], 'expected_n': len(acts), 'A_count': count_a, 'expected_A_count': csv_a}
        stats['distance_mm'] = {key: {'n': len(group), **{
            name: quantiles([triple[j] for triple in group], [0, .25, .5, .75, 1])
            for j, name in enumerate(('d_m', 'd_0', 'd_B'))}} for key, group in zip(CELLS, groups)}
        result['selected'][policy] = stats
        if seed == SEEDS[0] and policy == POLICIES[0]:
            observed = f'{ratio(csv_a, len(acts)):.4f}'
            equal('CL247 A4 rounded CSV A share', observed, config['A4'])
            checks['A4'] = {'csv_A_count': csv_a, 'csv_act_count': len(acts), 'csv_A': ratio(csv_a, len(acts)),
                            'rounded': observed, 'expected': config['A4']}

    full = result['all_replacements']
    equal(f'P5 {seed} full ledger replacement count', full['n'], expected_replacements)
    equal(f'P5 {seed} full indexed replacement count', full['n'], len(index))
    equal(f'P5 {seed} replaceable window coverage', len(shares_a), len(layout))
    equal(f'P4 {seed} per-replacement coverage', check_kb, expected_replacements)
    checks['P5']['all_replacements'] = {'n': full['n'], 'expected_ledger_n': expected_replacements,
                                        'expected_index_n': len(index), 'windows': len(shares_a),
                                        'expected_windows': len(layout)}
    full.update(replaceable_windows=len(shares_a), windows_any_A=sum(v > 0 for v in shares_a),
                windows_any_B=sum(v > 0 for v in shares_b), window_A_quartiles=quantiles(shares_a, [.25, .5, .75]),
                window_B_quartiles=quantiles(shares_b, [.25, .5, .75]))
    print(json.dumps({'seed': seed, 'checks': checks}, allow_nan=False), file=sys.stderr, flush=True)
    result['checks'] = checks
    return result


def main(config_path):
    config = json.loads(Path(config_path).read_text(encoding='utf-8'))
    ev, layout, index, layout_check = read_layout(config)
    results = {seed: count_seed(seed, config, ev, layout, index) for seed in SEEDS}
    pooled = {}
    for policy in POLICIES:
        parts = [result['selected'][policy] for result in results.values()]
        pooled[policy] = summary([sum(p['cells'][c] for p in parts) for c in CELLS],
                                 sum(p['m_eq_kB_in_B_count'] for p in parts))
    print(json.dumps({'systems': results, 'pooled': pooled, 'input_hashes': config,
                      'replacement_index': layout_check}, allow_nan=False))


if __name__ == '__main__':
    main(sys.argv[1])
