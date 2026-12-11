import csv
import hashlib
import json
import math
import struct
import sys
from collections import Counter
from pathlib import Path

import numpy as np


SEEDS = (20261006, 20261007, 20261008)
FRACTIONS = (.20, .12, .02)
METHODS = ('random', 'magnitude')
REPEATS = 200
TOL = 1e-9
PAIR = 'K6: S(F0) - N6(F0)'
CODE = Path('/home/thsxw/cl131/policy_pipeline_v1_2_cl224/supp01/code')
FEATURES = Path('/home/thsxw/cl131/policy_pipeline_v1_0/features')
SOURCE_HASHES = {
    'cl162/core.py': '933547dfeb81e5cd035ca8416772cae0f255fd37bece3e6b106a4d9cad1b6a60',
    'cl162/report.py': '96f859966533474638c144a3a2a90a2e8dcce50582d58d50c41f5d889c70c2fa',
    'inputs/stat_inference.py': 'f102a34b8bc02e156a229cf4bc926c5401947efbba14ce254ff9701d061a89df',
}
INPUT_HASHES = {
    'PER_WINDOW_s20261006.csv': 'c8f7b5d6662fb666963ab8eaeb1c34429975c009136ef3ad60d7a4d154bd5b15',
    'PER_WINDOW_s20261007.csv': 'a6c09657bf82675dd78f80c88d6992e273c2baa5ba1063132a39b84f4d8bf025',
    'PER_WINDOW_s20261008.csv': '9f40002edc5b052acd06bd52d6d9477108cf9eed86279fedd3dc121613c5a6f5',
    'SUMMARY.json': '937d30047be19ca1a91f6667b22bad515cd0ce3e533841651dec1338ad50361b',
}


def equal(label, observed, expected):
    if observed != expected:
        raise ValueError(f'{label}: observed={observed!r}; expected={expected!r}')


def close(label, observed, expected):
    error = abs(observed - expected)
    if not error <= TOL:
        raise ValueError(f'{label}: observed={observed!r}; expected={expected!r}; error={error!r}; tolerance={TOL}')
    return {'observed': observed, 'expected': expected, 'error_mm': error, 'tolerance_mm': TOL}


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def hashes(base, expected):
    observed = {name: digest(base / name) for name in expected}
    for name in expected:
        equal(str(base / name), observed[name], expected[name])
    return observed


def align(seed, observed, expected):
    equal(f'Q3 {seed} row count', len(observed), len(expected))
    for j, (got, want) in enumerate(zip(observed, expected)):
        equal(f'Q3 {seed} row {j} window_id', got, want)
    return {'observed_rows': len(observed), 'expected_rows': len(expected), 'mismatches': 0}


def sample(tx, size, entropy, probability=None):
    rng = np.random.default_rng(entropy)
    return np.sort(rng.choice(tx, size=size, replace=False, p=probability))


def check_group(group, acted, size, label):
    equal(f'Q4 {label} group size', len(group), size)
    equal(f'Q4 {label} distinct members', len(np.unique(group)), size)
    equal(f'Q4 {label} members outside A', int(np.count_nonzero(~acted[group])), 0)


def halfwidth(band):
    return (band['ci_high'] - band['ci_low']) / 2


def replay_bytes(group, widths):
    return group.astype('<i8', copy=False).tobytes() + b''.join(struct.pack('<d', v) for v in widths)


def read_system(seed, dev):
    with Path(f'PER_WINDOW_s{seed}.csv').open(encoding='utf-8', newline='') as f:
        rows = list(csv.DictReader(f))
    q3 = align(seed, [r['window_id'] for r in rows], dev.window_id)
    x = np.array([float(r['total|S|F0']) - float(r['total|N6|F0']) for r in rows], dtype=np.float64)
    flags = [int(r['act|S|F0']) for r in rows]
    equal(f'{seed} invalid act flags', sum(v not in (0, 1) for v in flags), 0)
    acted = np.array(flags, dtype=bool)
    eligible = np.flatnonzero(acted)
    magnitudes = np.abs(x[eligible])
    return {'x': x, 'acted': acted, 'eligible': eligible, 'magnitudes': magnitudes, 'q3': q3}


def avg_days(day_series):
    first = day_series[0]
    for d in day_series[1:]:
        equal('average day coverage', set(d), set(first))
    return {k: math.fsum(d[k] for d in day_series) / 3.0 for k in first}


class Analysis:
    def __init__(self, dev, agg3, opts, si):
        self.dev, self.agg3, self.opts, self.si = dev, agg3, opts, si
        self.cities = sorted(set(dev.day_city.values()), key=lambda s: s.encode('utf-8'))
        sizes = dict(Counter(dev.day_city.values()))
        self.bundle = si.make_index_bundle(sizes, replicates=opts.replicates, seed=opts.seed)

    def band(self, day_values):
        rows = [{'city': self.dev.day_city[d], 'vehicle_day': self.dev.day_names[d], 'B': 1.0, 'D': float(v)}
                for d, v in sorted(day_values.items())]
        expected = self.cities if self.opts.band_strata == 'dev' else sorted({r['city'] for r in rows}, key=lambda s: s.encode())
        return self.si.analyze_effect(rows, replicates=self.opts.replicates, seed=self.opts.seed,
                                      expected_cities=expected, bundle=self.bundle)

    def series(self, vals):
        return self.agg3(self.dev, vals)

    def comparison(self, label, point, band, expected):
        equal(f'Q2 {label} usable interval', band['usable'], True)
        out = {'value': close(f'Q2 {label} value', point, expected['value']),
               'low': close(f'Q2 {label} low', band['ci_low'], expected['band']['low']),
               'high': close(f'Q2 {label} high', band['ci_high'], expected['band']['high'])}
        equal(f'Q2 {label} bootstrap index', band['bootstrap_index_sha256'], expected['band']['bootstrap_index_sha256'])
        out['bootstrap_index_sha256'] = {'observed': band['bootstrap_index_sha256'],
                                         'expected': expected['band']['bootstrap_index_sha256']}
        return out

    def effects(self, item, group):
        x, eligible = item['x'], item['eligible']
        g = np.zeros_like(x)
        g[group] = x[group]
        pi = math.fsum(self.dev.alpha[group]) / math.fsum(self.dev.alpha[eligible])
        totals = item['t_values']
        return {name: self.series(y) for name, y in (('E', g - pi * totals), ('M', 2 * g - totals))}


def encode(v):
    return 'Infinity' if v == math.inf else float(v)


def percentile(values, f):
    # Linear rank with extended-real treatment when the registered band is unbounded.
    if all(math.isfinite(v) for v in values):
        return float(np.quantile(values, f))
    ordered = sorted(values)
    pos = f * (len(ordered) - 1)
    lo, hi = math.floor(pos), math.ceil(pos)
    return encode(ordered[lo] if lo == hi else ordered[lo] + (ordered[hi] - ordered[lo]) * (pos - lo)) \
        if math.isfinite(ordered[hi]) or lo == hi else 'Infinity'


def run_sampling(inp, analysis, systems):
    reports, replays = {}, {}
    for method_num, method in enumerate(METHODS):
        reports[method], replays[method] = {}, {}
        for fi, f in enumerate(FRACTIONS):
            key = f'{f:.2f}'
            parts = {name: {s: [] for s in (*SEEDS, 'average')} for name in ('E', 'M')}
            points = {name: [] for name in ('E', 'M')}
            excluded = dict.fromkeys(('E', 'M'), 0)
            replay_first = {}
            sizes = {s: round(f * len(inp[s]['eligible'])) for s in SEEDS}
            probabilities = {s: None for s in SEEDS}
            if method == 'magnitude':
                for s in SEEDS:
                    magnitude = inp[s]['magnitudes']
                    nonzero = int(np.count_nonzero(magnitude))
                    if nonzero < sizes[s]:
                        raise ValueError(f'{s}/{key} nonzero x: observed={nonzero}; expected at least={sizes[s]}')
                    probabilities[s] = magnitude / np.sum(magnitude)

            def trial(i):
                members, effects, bands = {}, {}, {}
                for s in SEEDS:
                    item = inp[s]
                    group = sample(item['eligible'], sizes[s], [20261204, s, method_num, fi, i], probabilities[s])
                    check_group(group, item['acted'], sizes[s], f'{method}/{key}/{s}/{i}')
                    members[s] = group
                    effects[s] = analysis.effects(item, group)
                    bands[s] = {n: analysis.band(v['day_values']) for n, v in effects[s].items()}
                avg = {n: avg_days([effects[s][n]['day_values'] for s in SEEDS]) for n in ('E', 'M')}
                bands['average'] = {n: analysis.band(days) for n, days in avg.items()}
                estimates = {n: math.fsum(effects[s][n]['mean'] for s in SEEDS) / 3 for n in ('E', 'M')}
                return members, bands, estimates

            def packed(members, bands):
                return b''.join(replay_bytes(members[s], [halfwidth(bands[s][n]) for n in ('E', 'M')]) for s in SEEDS) + \
                    replay_bytes(np.array([], dtype=np.int64), [halfwidth(bands['average'][n]) for n in ('E', 'M')])

            for i in range(REPEATS):
                members, bands, estimates = trial(i)
                if i < 5:
                    replay_first[i] = packed(members, bands)
                for n in ('E', 'M'):
                    for s in (*SEEDS, 'average'):
                        parts[n][s].append(halfwidth(bands[s][n]))
                    points[n].append(estimates[n])
                    avg = bands['average'][n]
                    excluded[n] += int(avg['ci_low'] > 0 or avg['ci_high'] < 0)
            repeat_digest, initial_digest = hashlib.sha256(), hashlib.sha256()
            for i in range(5):
                members, bands, _ = trial(i)
                repeat = packed(members, bands)
                equal(f'Q5 {method}/{key}/{i} packed members and halfwidth', repeat == replay_first[i], True)
                initial_digest.update(replay_first[i])
                repeat_digest.update(repeat)
            replays[method][key] = {'trials_replayed': 5, 'members_and_halfwidth_equal': 5,
                                     'expected_equal': 5, 'original_sha256': initial_digest.hexdigest(),
                                     'replayed_sha256': repeat_digest.hexdigest()}
            reports[method][key] = {'draws': REPEATS, 'group_sizes': sizes, 'metrics': {}}
            for n in ('E', 'M'):
                item = {'average_halfwidth_mm': {name: percentile(parts[n]['average'], pct)
                                                 for name, pct in (('p05', .05), ('median', .50), ('p95', .95))},
                        'system_median_halfwidth_mm': {s: percentile(parts[n][s], .50) for s in SEEDS}}
                if method == 'random':
                    item['average_band_excludes_zero'] = {'count': excluded[n], 'denominator': REPEATS,
                                                         'fraction': excluded[n] / REPEATS}
                else:
                    item['average_point_mm'] = {'mean': math.fsum(points[n]) / REPEATS,
                                                'p05': percentile(points[n], .05), 'p95': percentile(points[n], .95)}
                reports[method][key]['metrics'][n] = item
            print(f'validated method={method} f={key} draws={REPEATS} systems={len(systems)} Q5=5/5',
                  file=sys.stderr, flush=True)
    return reports, replays


def main():
    input_digests = hashes(Path('.'), INPUT_HASHES)
    code_digests = hashes(CODE, SOURCE_HASHES)
    sys.path.insert(0, str(CODE))
    from cl162.core import Dev, agg3
    from cl162.report import Options, load_stat_inference

    dev = Dev(str(FEATURES), verify=True, load_x=False)
    equal('evaluation windows', dev.n, 2915)
    opts = Options()
    analysis = Analysis(dev, agg3, opts, load_stat_inference(CODE / 'inputs/stat_inference.py'))
    with Path('SUMMARY.json').open(encoding='utf-8') as f:
        reference = json.load(f)['results']
    inp = {s: read_system(s, dev) for s in SEEDS}
    overall, cohort, q2, q4 = {}, {}, {}, {}
    for s, item in inp.items():
        x, a = item['x'], item['acted']
        idx = item['eligible']
        cohort[s] = {'acted_windows': len(idx), 'acted_weight': math.fsum(dev.alpha[idx]),
                     'nonzero_x_in_acted': int(np.count_nonzero(item['magnitudes']))}
        overall[s] = analysis.series(x)
        q2[s] = analysis.comparison(s, overall[s]['mean'], analysis.band(overall[s]['day_values']),
                                     reference['systems'][str(s)]['pairs'][PAIR]['1_U'])
        item['t_values'] = np.where(a, x, 0.0)
        item['fixed'] = {'T': analysis.series(item['t_values']), 'X': analysis.series(np.where(a, 0.0, x))}
        errors = [abs(item['fixed']['T']['day_values'][d] + item['fixed']['X']['day_values'][d] - v)
                  for d, v in overall[s]['day_values'].items()]
        q4[s] = {'days': len(errors), 'daily_max_error_mm': close(f'Q4 {s} T+X', max(errors), 0.0),
                 'groups_checked': len(METHODS) * len(FRACTIONS) * REPEATS,
                 'out_of_A_members': 0, 'size_mismatches': 0}
    average_point = math.fsum(r['mean'] for r in overall.values()) / 3
    q2['average'] = analysis.comparison('average', average_point,
                                         analysis.band(avg_days([r['day_values'] for r in overall.values()])),
                                         reference['average']['pairs'][PAIR]['1_U'])
    print(json.dumps({'Q2': q2}, allow_nan=False), file=sys.stderr, flush=True)
    fixed = {n: {s: encode(halfwidth(analysis.band(inp[s]['fixed'][n]['day_values']))) for s in SEEDS} for n in ('T', 'X')}
    for n in ('T', 'X'):
        fixed[n]['average'] = encode(halfwidth(analysis.band(avg_days([inp[s]['fixed'][n]['day_values'] for s in SEEDS]))))
    reports, replays = run_sampling(inp, analysis, SEEDS)
    output = {'fixed_halfwidth_mm': fixed, 'samples': reports, 'cohort': cohort, 'options': opts.as_dict(),
              'Q2': q2, 'Q3': {s: inp[s]['q3'] for s in SEEDS}, 'Q4': q4, 'Q5': replays,
              'input_sha256': input_digests, 'code_sha256': code_digests, 'numpy': np.__version__}
    print(json.dumps(output, allow_nan=False))


if __name__ == '__main__':
    main()
