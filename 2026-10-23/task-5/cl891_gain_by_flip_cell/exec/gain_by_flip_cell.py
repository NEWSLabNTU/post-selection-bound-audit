# CL891 reuses the accepted CL887 r2 layout, shard, Top-1, ADE and selected-row checks.
# The run evaluates selected actions only and adds the dispatched weighted grouping.
import csv
import json
import sys
from collections import Counter, defaultdict
from math import fsum, isfinite
from pathlib import Path

import numpy as np

import count_overlap_r2 as cl887


CELLS = ('11', '10', '01', '00')
METRICS = ('U', 'U_switch', 'U_within')
POLICIES = cl887.POLICIES
TOL_Q2 = 1e-6
TOL_Q4 = 1e-9
WINDOW_FIELDS = ('system', 'strategy', 'window_id', 'cell', 'd_m_mm', 'd_0_mm', 'd_B_mm')


def weights(rows):
    day_recordings = defaultdict(set)
    recording_windows = Counter()
    for r in rows:
        day, recording = r['vehicle_day'], r['recording_id']
        day_recordings[day].add(recording)
        recording_windows[day, recording] += 1
    return {r['window_id']: 1 / (len(day_recordings) * len(day_recordings[r['vehicle_day']]) *
                                  recording_windows[r['vehicle_day'], r['recording_id']]) for r in rows}


def close(check, observed, expected, tol):
    error = abs(observed - expected)
    if not error <= tol:
        raise ValueError(f'{check}: observed {observed!r}; expected {expected!r}; error {error!r}; tolerance {tol}')
    return {'observed': observed, 'expected': expected, 'error_mm': error, 'tolerance_mm': tol}


def quintile_groups(values, edges):
    # Boundaries are inclusive on the lower group when a value equals an edge.
    return np.searchsorted(edges[1:-1], values, side='left')


def closure(context, n, cells, bins, u_cell, u_bin):
    cl887.equal(f'Q4 {context} cells coverage', cells, n)
    cl887.equal(f'Q4 {context} quintiles coverage', bins, n)
    return {'expected_n': n, 'cell_n': cells, 'quintile_n': bins,
            'U': close(f'Q4 {context} U closure', u_bin, u_cell, TOL_Q4)}


def sum_group(records):
    return {'n': len(records), 'weight': fsum(r[0] for r in records),
            **{name: fsum(r[0] * r[3][j] for r in records) for j, name in enumerate(METRICS)}}


def fractions(summary):
    for cell in summary['cells'].values():
        cell['acted_weight_share'] = cl887.ratio(cell['weight'], summary['acted_weight'])
        cell['U_share'] = cl887.ratio(cell['U'], summary['total_U'])
    for b in summary['quintiles']:
        b['U_share'] = cl887.ratio(b['U'], summary['total_U'])
    return summary


def summarize(context, records, n, expected, expected_cells):
    cells = {cell: sum_group([r for r in records if r[1] == cell]) for cell in CELLS}
    actual_cells = {cell: cells[cell]['n'] for cell in CELLS}
    cl887.equal(f'Q3 {context}', actual_cells, expected_cells)
    totals = {m: fsum(c[m] for c in cells.values()) for m in METRICS}
    q2 = {m: close(f'Q2 {context} {m}', totals[m], expected[m], TOL_Q2) for m in METRICS}
    d0 = [r[2] for r in records]
    edges = np.quantile(d0, [0, .2, .4, .6, .8, 1]).tolist()
    groups = [[] for _ in range(5)]
    for rec, j in zip(records, quintile_groups(d0, edges)):
        groups[j].append(rec)
    bins = []
    for j, group in enumerate(groups):
        count = Counter(r[1] for r in group)
        bins.append({'n': len(group), 'lower_mm': edges[j], 'upper_mm': edges[j + 1],
                     'U': fsum(r[0] * r[3][0] for r in group), 'cells': {cell: count[cell] for cell in CELLS}})
    q4 = closure(context, n, sum(actual_cells.values()), sum(b['n'] for b in bins), totals['U'], fsum(b['U'] for b in bins))
    return fractions({'acted_n': n, 'acted_weight': fsum(c['weight'] for c in cells.values()), 'total_U': totals['U'],
                      'cells': cells, 'quintiles': bins, 'checks': {'Q2': q2, 'Q3': {'observed': actual_cells,
                      'expected': expected_cells}, 'Q4': q4}})


def count_seed(seed, eval_rows, layout, index, wts, cfg, ref247, ref887, writer):
    ledger = cl887.BASE / f'formal_s{seed}/ledger'
    source = cfg['seeds'][str(seed)]
    cl887.verified_bytes(ledger / 'HEADER.json', source['header'])
    entries = [json.loads(line) for line in cl887.verified_bytes(ledger / 'LEDGER.jsonl', source['ledger']).splitlines()]
    by_window = {entry['window_id']: entry for entry in entries}
    windows = [row['window_id'] for row in eval_rows]
    cl887.equal(f'{seed} ledger uniqueness', len(by_window), len(entries))
    cl887.equal(f'{seed} ledger coverage', set(by_window), set(windows))
    csv_path = cl887.BASE / f'cl247_bias/real/out/PER_WINDOW_s{seed}.csv'
    rows = cl887.csv_rows(cl887.verified_bytes(csv_path, source['csv']))
    cl887.equal(f'{seed} CSV order', [r['window_id'] for r in rows], windows)
    records = {policy: [] for policy in POLICIES}
    for ordinal, row in enumerate(rows, 1):
        if ordinal % 250 == 0:
            print(f'progress seed={seed} windows_checked={ordinal - 1}/{len(rows)}', file=sys.stderr, flush=True)
        policies = [p for p in POLICIES if row[f'{p}|act'] == '1']
        if not policies:
            continue
        window = row['window_id']
        context = f'{seed}/{window}'
        kind, traj, probs, stored, slots, candidates = cl887.shard(ledger, by_window[window])
        widx, offset, count = layout[window]
        replace = np.flatnonzero(kind == 2)
        cl887.equal(f'{context} replacements', len(replace), count)
        identity = np.column_stack((np.full(count, widx), slots[replace], candidates[replace]))
        cl887.equal(f'{context} indexed row identities', bool(np.array_equal(identity, index[offset:offset + count])), True)
        s0_rows = np.flatnonzero(kind == 0)
        cl887.equal(f'{context} S0 row count', len(s0_rows), 1)
        s0 = int(s0_rows[0])
        k0 = int(cl887.top_modes(probs[s0:s0 + 1])[0])
        cl887.equal(f'{context} stored S0', k0, int(stored[s0]))
        cl887.equal(f'{context} CSV S0', k0, int(row['k0']))
        for policy in policies:
            best = int(row[f'{policy}|best'])
            j = best - offset
            cl887.equal(f'Q3 {context}/{policy} selected row in window', 0 <= j < count, True)
            action = replace[j:j + 1]
            kb = cl887.top_modes(probs[action])
            cl887.equal(f'{context}/{policy} stored replacement top1', int(kb[0]), int(stored[action[0]]))
            d = cl887.distances(traj, action, s0, kb)[0]
            m = int(np.argmin(d))
            cl887.check_selected(f'{context}/{policy}', best, best, [m], [d[m]],
                                 int(row[f'decomp|{policy}|m']), float(row[f'decomp|{policy}|ADE_to_m']))
            dm, d0, db = float(d[m]), float(d[k0]), float(d[kb[0]])
            cell = f'{int(m != k0)}{int(kb[0] != k0)}'
            amounts = (float(row[f'{policy}|U_w']), float(row[f'decomp|{policy}|Dsw']), float(row[f'decomp|{policy}|Din']))
            cl887.equal(f'{context}/{policy} finite stored values', all(map(isfinite, (*amounts, dm, d0, db))), True)
            records[policy].append((wts[window], cell, d0, amounts))
            writer.writerow((seed, policy, window, cell, dm, d0, db))
        del kind, traj, probs, stored, slots, candidates
    output = {}
    for policy in POLICIES:
        n = sum(row[f'{policy}|act'] == '1' for row in rows)
        decomp = ref247[f'decomposition|{policy}']
        expected = {m: decomp[m]['value'] for m in METRICS}
        output[policy] = summarize(f'{seed}/{policy}', records[policy], n, expected, ref887[policy]['cells'])
        print(json.dumps({'system': seed, 'policy': policy, 'checks': output[policy]['checks']}, allow_nan=False),
              file=sys.stderr, flush=True)
    return output


def average_systems(systems, policy):
    rows = [s[policy] for s in systems.values()]
    n = len(rows)
    cells = {cell: {key: fsum(r['cells'][cell][key] for r in rows) / n
                    for key in ('n', 'weight', *METRICS)} for cell in CELLS}
    bins = []
    for j in range(5):
        source = [r['quintiles'][j] for r in rows]
        b = {key: fsum(s[key] for s in source) / n for key in ('n', 'lower_mm', 'upper_mm', 'U')}
        b['cells'] = {cell: fsum(s['cells'][cell] for s in source) / n for cell in CELLS}
        bins.append(b)
    return fractions({'acted_n': fsum(r['acted_n'] for r in rows) / n,
                      'acted_weight': fsum(r['acted_weight'] for r in rows) / n,
                      'total_U': fsum(r['total_U'] for r in rows) / n, 'cells': cells, 'quintiles': bins})


def main(cfg, overlap, summary_hash):
    config = json.loads(Path(cfg).read_text(encoding='utf-8'))
    ref = json.loads(cl887.verified_bytes(Path(overlap), '7a401191eda5417f59a59c6d480bece55e73bd08a382fceaafb546a0742be210'))
    cl887.equal('CL887 input manifest', config, ref['input_hashes'])
    sum_path = cl887.BASE / 'cl247_bias/real/out/SUMMARY.json'
    section2 = json.loads(cl887.verified_bytes(sum_path, summary_hash))['results']['section2']
    eval_rows, layout, index, _ = cl887.read_layout(config)
    cl887.equal('all evaluation windows for weights', len(eval_rows), 2915)
    wts = weights(eval_rows)
    with Path('WINDOWS_CL891.csv').open('x', encoding='utf-8', newline='') as f:
        writer = csv.writer(f, lineterminator='\n')
        writer.writerow(WINDOW_FIELDS)
        systems = {seed: count_seed(seed, eval_rows, layout, index, wts, config, section2[str(seed)],
                                   ref['systems'][str(seed)]['selected'], writer) for seed in cl887.SEEDS}
    output = {'systems': systems, 'system_mean': {p: average_systems(systems, p) for p in POLICIES},
              'Q1': {'static_expected_forbidden': [], 'forbidden_data_inputs_opened': 0},
              'cl247_summary_sha256': summary_hash, 'input_hashes': config}
    print(json.dumps(output, allow_nan=False))


if __name__ == '__main__':
    main(*sys.argv[1:])
