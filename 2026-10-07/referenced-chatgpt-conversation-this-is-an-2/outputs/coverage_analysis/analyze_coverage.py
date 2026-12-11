#!/usr/bin/env python3
"""Read-only offline diagnosis of frozen BASE/COVERAGE results. No torch/imported runner."""
import argparse
import csv
import hashlib
import json
import re
import sys
from pathlib import Path
import numpy as np

SEEDS = [20261006, 20261007, 20261008, 20261009, 20261010]
BLOCKS = ['add_distance', 'remove_distance_loss', 'net_distance',
          'add_distance_reduction', 'remove_reduction_loss', 'net_distance_reduction']


def require(condition, message):
    if not condition:
        raise ValueError(message)


def scalar(v):
    if isinstance(v, np.generic):
        return v.item()
    if isinstance(v, Path):
        return str(v)
    raise TypeError(type(v).__name__)


def dump(path, value):
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(value, ensure_ascii=False, indent=2,
                               default=scalar, allow_nan=False), encoding='utf-8')


def table(path, records):
    if not records:
        return
    columns = list(dict.fromkeys(k for r in records for k in r))
    with Path(path).open('w', newline='', encoding='utf-8-sig') as f:
        writer = csv.DictWriter(f, fieldnames=columns)
        writer.writeheader()
        writer.writerows(records)


def fingerprint(path):
    p = Path(path)
    return {'path': str(p.resolve()), 'sha256': hashlib.sha256(p.read_bytes()).hexdigest()}


def read_rows(path):
    """Accepted: JSON list/{rows: list}, JSONL, CSV, columnar NPZ (no pickle)."""
    p = Path(path)
    if p.suffix.lower() == '.csv':
        with p.open(encoding='utf-8-sig', newline='') as f:
            rows = list(csv.DictReader(f))
    elif p.suffix.lower() == '.npz':
        with np.load(p, allow_pickle=False) as z:
            require(all(z[k].ndim == 1 for k in z.files), 'NPZ needs 1D row columns')
            sizes = {len(z[k]) for k in z.files}
            require(len(sizes) == 1, 'NPZ column lengths differ')
            rows = [{k: z[k][i].item() for k in z.files} for i in range(next(iter(sizes)))]
    elif p.suffix.lower() in ('.jsonl', '.ndjson'):
        rows = [json.loads(t) for t in p.read_text(encoding='utf-8-sig').splitlines() if t.strip()]
    else:
        value = json.loads(p.read_text(encoding='utf-8-sig'))
        rows = value.get('rows') if isinstance(value, dict) else value
    require(isinstance(rows, list) and rows, 'No raw rows. A summary JSON cannot recover scene decisions; do not rerun training.')
    return rows


def parse_bool(value):
    if isinstance(value, (bool, np.bool_)):
        return bool(value)
    if value in (0, 1):
        return bool(value)
    if isinstance(value, str) and value.lower() in ('true', 'false', '0', '1'):
        return value.lower() in ('true', '1')
    raise ValueError('Invalid swapped boolean')


def pair_rows(rows, seeds, n_scenes, n_folds, eps):
    lookup, scene_fold, j0 = {}, {}, {}
    for raw in rows:
        r = dict(raw)
        require(all(k in r for k in ('seed', 'fold', 'scene', 'variant', 'U')), 'Row needs seed/fold/scene/variant/U')
        seed, fold, sid = int(r['seed']), int(r['fold']), str(r['scene'])
        require(seed in seeds, f'Unexpected seed {seed}')
        require(0 <= fold < n_folds, f'Unexpected fold {fold}')
        require(r['variant'] in ('BASE', 'COVERAGE'), 'Unexpected variant')
        key = seed, sid, r['variant']
        require(key not in lookup, f'Duplicate row {key}')
        require(sid not in scene_fold or scene_fold[sid] == fold, f'Scene changes fold: {sid}')
        scene_fold[sid] = fold
        r.update(seed=seed, fold=fold, scene=sid, U=float(r['U']))
        require(np.isfinite(r['U']), 'Nonfinite U')
        if 'J0' in r and r['J0'] not in ('', None):
            value = float(r['J0'])
            require(np.isfinite(value), 'Nonfinite J0')
            require(sid not in j0 or np.isclose(j0[sid], value, rtol=0, atol=1e-8), f'J0 differs: {sid}')
            j0[sid] = value
        if r.get('swapped') not in ('', None):
            r['swapped'] = parse_bool(r['swapped'])
            require(r['swapped'] or abs(r['U']) <= 1e-10, 'No-op has nonzero U')
        else:
            r.pop('swapped', None)
        if r.get('action_index') not in ('', None):
            r['action_index'] = int(r['action_index'])
        else:
            r.pop('action_index', None)
        lookup[key] = r
    scenes = sorted(scene_fold)
    require(len(scenes) == n_scenes, f'Expected {n_scenes} scenes, found {len(scenes)}')
    require(set(scene_fold.values()) == set(range(n_folds)), 'Incomplete fold coverage')
    require(len(lookup) == 2 * len(seeds) * len(scenes), 'Missing pairs/seeds')
    delta = np.empty((len(scenes), len(seeds)))
    records = []
    for i, sid in enumerate(scenes):
        values = {arm: [lookup[(s, sid, arm)] for s in seeds] for arm in ('BASE', 'COVERAGE')}
        delta[i] = [c['U'] - b['U'] for b, c in zip(values['BASE'], values['COVERAGE'])]
        d = delta[i]
        record = dict(scene=sid, fold=scene_fold[sid], delta_mean=float(d.mean()),
                      delta_std=float(d.std(ddof=1)) if len(d) > 1 else 0.,
                      delta_variance=float(d.var(ddof=1)) if len(d) > 1 else 0.,
                      delta_min=float(d.min()), delta_max=float(d.max()),
                      positive_seeds=int((d > 0).sum()), negative_seeds=int((d < 0).sum()),
                      seed_sign_consistency=float(max((d > 0).sum(), (d < 0).sum()) / len(d)))
        if sid in j0:
            record['baseline_ADE_J0'] = j0[sid]
        for s, v in zip(seeds, d):
            record[f'delta_seed_{s}'] = float(v)
        for arm, arr in values.items():
            record[arm + '_U_mean'] = float(np.mean([r['U'] for r in arr]))
            if all('swapped' in r for r in arr):
                selected = [r['U'] for r in arr if r['swapped']]
                record[arm + '_swap_count'] = len(selected)
                record[arm + '_no_op_rate'] = 1 - len(selected) / len(arr)
                record[arm + '_selected_beneficial_rate_strict'] = float(np.mean(np.array(selected) > 0)) if selected else None
                record[arm + '_selected_beneficial_rate_eps'] = float(np.mean(np.array(selected) > eps)) if selected else None
        records.append(record)
    return scenes, delta, records, lookup


def trimmed(x, fraction):
    a = np.sort(np.asarray(x), axis=-1)
    cut = int(a.shape[-1] * fraction)
    return a[..., cut:a.shape[-1] - cut].mean(axis=-1)


def winsorized(x, fraction):
    a = np.sort(np.asarray(x), axis=-1)
    cut = int(a.shape[-1] * fraction)
    return np.clip(a, a[..., cut:cut+1], a[..., -cut-1:a.shape[-1]-cut]).mean(axis=-1)


def stat(x, name):
    if name == 'mean':
        return np.mean(x, axis=-1)
    if name == 'median':
        return np.median(x, axis=-1)
    kind, pct = name.split('_')
    return (trimmed if kind == 'trim' else winsorized)(x, int(pct) / 100)


def bootstrap(x, draws=5000, rng_seed=20261020, names=None, strata=None):
    """Scene is sampling unit; each element already averages all fixed seeds."""
    names = names or ['mean']
    x = np.asarray(x)
    require(len(x) > 0, 'Empty bootstrap population')
    rng = np.random.default_rng(rng_seed)
    distributions = {name: [] for name in names}
    for begin in range(0, draws, 256):
        size = min(256, draws - begin)
        if strata is None:
            ix = rng.integers(0, len(x), size=(size, len(x)))
        else:
            ix = np.concatenate([rng.choice(np.flatnonzero(strata == g),
                                size=(size, int(np.sum(strata == g)))) for g in np.unique(strata)], axis=1)
        sample = x[ix]
        for name in names:
            distributions[name].extend(np.asarray(stat(sample, name)).tolist())
    return {name: {'estimate': float(stat(x, name)),
                   'ci95': np.quantile(distributions[name], [.025, .975]).tolist()}
            for name in names}


def cluster_bootstrap(x, groups, draws, rng_seed):
    unique = sorted(set(groups))
    if len(unique) < 2:
        return {'status': 'unavailable: fewer than 2 groups'}
    sums = np.array([x[np.array(groups) == g].sum() for g in unique])
    counts = np.array([sum(v == g for v in groups) for g in unique])
    rng = np.random.default_rng(rng_seed)
    estimates = []
    for _ in range(draws):
        ix = rng.integers(0, len(unique), len(unique))
        estimates.append(float(sums[ix].sum() / counts[ix].sum()))
    return dict(estimate=float(x.mean()), ci95=np.quantile(estimates, [.025, .975]).tolist(),
                n_groups=len(unique), sampling_unit='existing protocol group', weighting='scene-weighted ratio')


def coverage(X):
    require(X.ndim == 2 and X.shape[1] == 184 and len(X) > 0 and len(X) % 18 == 0, 'Invalid 184D action cache')
    R = X.reshape(18, len(X) // 18, 184)
    fs, fi = R[:, 0, 120:136], R[0, :, 136:152]
    require(np.max(np.abs(R[:, :, 120:136] - fs[:, None])) < 1e-5, 'Outgoing action order differs')
    require(np.max(np.abs(R[:, :, 136:152] - fi[None])) < 1e-5, 'Incoming action order differs')
    ds, rs, di, ri = fs[:, :6], fs[:, 6:12], fi[:, :6], fi[:, 6:12]
    old_d, old_r = ds.min(0), rs.max(0)
    chunks = []
    for out in range(18):
        keep = np.arange(18) != out
        rd, rr = ds[keep].min(0), rs[keep].max(0)
        nd, nr = np.minimum(rd, di), np.maximum(rr, ri)
        chunks.append(np.concatenate([rd-nd, np.broadcast_to(rd-old_d, nd.shape), old_d-nd,
                                     nr-rr, np.broadcast_to(old_r-rr, nr.shape), nr-old_r], axis=1))
    return np.concatenate(chunks).astype(np.float32)


def collect_cache(root, eps, provenance):
    root = Path(root)
    protocol_path = root / 'protocol.json'
    protocol = json.loads(protocol_path.read_text(encoding='utf-8'))
    provenance.append(fingerprint(protocol_path))
    metadata = {str(e['scene_id']): e for e in protocol['entries']}
    records, seen = [], set()
    for split_path in sorted(root.glob('folds/*/splits.json')):
        provenance.append(fingerprint(split_path))
        fold = int(split_path.parent.name)
        split = json.loads(split_path.read_text(encoding='utf-8'))
        for sid in split['outer_test']:
            sid = str(sid)
            require(sid not in seen, 'Repeated held-out scene in splits')
            require('/' not in sid and '\\' not in sid and sid not in ('.', '..'), 'Unsafe scene identifier')
            seen.add(sid)
            gf = root / 'prepared' / sid / 'gains.npz'
            xf = split_path.parent / 'features' / 'test' / (sid + '.npz')
            provenance.extend([fingerprint(gf), fingerprint(xf)])
            with np.load(gf, allow_pickle=False) as z:
                D, j0 = np.asarray(z['D']), float(z['J0'])
            with np.load(xf, allow_pickle=False) as z:
                X = z['X'].astype(np.float32)
            require(np.isfinite(X).all() and np.isfinite(D).all() and np.isfinite(j0), 'Nonfinite cache')
            require(D.shape == (18, len(X) // 18), 'D/action shape mismatch')
            C = coverage(X)
            entry = metadata[sid]
            if 'N' in entry:
                require(len(X) == 18 * (int(entry['N']) - 18), 'Metadata action count mismatch')
            require(int(protocol['folds'][sid]) == fold, 'Protocol/split fold mismatch')
            r = dict(scene=sid, fold=fold, baseline_ADE_J0=j0,
                     oracle_G1=max(0., float(D.max())), raw_best_swap_gain=float(D.max()),
                     action_space_size=int(D.size), incoming_count=int(D.shape[1]),
                     all_action_beneficial_rate_strict=float((D > 0).mean()),
                     all_action_beneficial_rate_eps=float((D > eps).mean()))
            for key in ('group', 'location', 'scenario_type', 'logfile'):
                if key in entry and isinstance(entry[key], (str, int, float)):
                    r[key] = entry[key]
            for label, array in [('x184', X), ('coverage', C)]:
                for k in range(array.shape[1]):
                    name = f'{label}_d{k:03d}' if label == 'x184' else f'coverage_{BLOCKS[k//6]}_t{k%6+1}'
                    r[name + '_action_mean'] = float(array[:, k].mean())
                    r[name + '_action_std'] = float(array[:, k].std())
            for b, name in enumerate(BLOCKS):
                r['coverage_' + name + '_positive_action_fraction'] = float((C[:, 6*b:6*b+6] > 0).any(axis=1).mean())
            records.append(r)
    require(set(metadata) == seen, 'Held-out cache does not cover protocol panel')
    return records


def compare_folds(records, focus):
    """Equal weight per scene, no pseudo-replication of actions or seeds."""
    numeric = [k for k in dict.fromkeys(k for r in records for k in r)
               if k not in ('scene', 'fold') and any(isinstance(r.get(k), (int, float, np.number)) for r in records)]
    populations = [('fold_' + str(f), [r for r in records if r['fold'] == f]) for f in sorted({r['fold'] for r in records})]
    populations.append(('other_folds', [r for r in records if r['fold'] != focus]))
    output, differences = [], []
    for metric in numeric:
        arrays = {}
        for name, population in populations:
            a = np.array([float(r[metric]) for r in population if r.get(metric) is not None and np.isfinite(r[metric])])
            arrays[name] = a
            if len(a):
                output.append(dict(population=name, metric=metric, n=len(a), mean=float(a.mean()),
                                   median=float(np.median(a)), std=float(a.std(ddof=1)) if len(a) > 1 else None,
                                   q10=float(np.quantile(a, .1)), q90=float(np.quantile(a, .9))))
        a, b = arrays.get('fold_' + str(focus), []), arrays['other_folds']
        if len(a) and len(b):
            pooled = np.sqrt((a.var() + b.var()) / 2)
            differences.append(dict(metric=metric, n_focus=len(a), n_other=len(b),
                                    focus_mean=float(a.mean()), other_mean=float(b.mean()),
                                    mean_difference=float(a.mean() - b.mean()),
                                    standardized_mean_difference=float((a.mean() - b.mean()) / pooled) if pooled > 0 else None))
    return output, differences


def group_tables(records, draws, rng_seed):
    output, composition = [], []
    for key in ('group', 'location', 'scenario_type'):
        if not any(key in r for r in records):
            continue
        for category in sorted({str(r[key]) for r in records if key in r}):
            subset = [r for r in records if str(r.get(key)) == category]
            row = dict(field=key, category=category, n_scenes=len(subset))
            if all('delta_mean' in r for r in subset):
                x = np.array([r['delta_mean'] for r in subset])
                row.update(delta_mean=float(x.mean()), delta_median=float(np.median(x)), win_rate=float((x > 0).mean()))
                if len(x) >= 2:
                    row.update(zip(('ci_low', 'ci_high'), bootstrap(x, draws, rng_seed)['mean']['ci95']))
                row['small_group'] = len(x) < 5
            for metric in ('baseline_ADE_J0', 'oracle_G1', 'action_space_size'):
                available = [r[metric] for r in subset if metric in r]
                if available:
                    row[metric + '_mean'] = float(np.mean(available))
            output.append(row)
            for fold in sorted({r['fold'] for r in records}):
                n_fold = sum(r['fold'] == fold for r in records)
                count = sum(r['fold'] == fold for r in subset)
                composition.append(dict(field=key, category=category, fold=fold, n_scenes=count,
                                        fraction_within_fold=count / n_fold))
    return output, composition


def aggregate_log(path, seeds, n_folds, focus):
    """Only fold means: assumes verified equal-size folds, never fabricates scenes."""
    lookup, seed = {}, None
    for line in Path(path).read_text(encoding='utf-8', errors='replace').splitlines():
        match = re.match(r'\s*SEED\s+(\d+)\s*$', line)
        if match:
            seed = int(match[1])
        match = re.match(r'\s*(BASE|COVERAGE)\s+fold\s+(\d+):\s+U=([+\-\d.eE]+)', line)
        if match:
            require(seed is not None, 'Fold before seed in log')
            arm, f, u = match.groups()
            key = seed, int(f), arm
            require(key not in lookup, 'Duplicate fold result in log')
            lookup[key] = float(u)
    expected = {(s, f, v) for s in seeds for f in range(n_folds) for v in ('BASE', 'COVERAGE')}
    require(set(lookup) == expected, 'Incomplete/unexpected aggregate log results')
    delta = np.array([[lookup[s, f, 'COVERAGE'] - lookup[s, f, 'BASE'] for s in seeds] for f in range(n_folds)])
    report = []
    for f in range(n_folds):
        report.append(dict(omitted_fold=f, mean_delta=float(np.delete(delta, f, 0).mean()),
                           **{f'seed_{s}': float(np.delete(delta, f, 0)[:, j].mean()) for j, s in enumerate(seeds)}))
    full = float(delta.mean())
    return dict(status='aggregate_only; fold values rounded to 6 decimals; equal-size folds',
                mean_delta=full, focus_fold_mean_delta=float(delta[focus].mean()),
                focus_contribution_to_overall=float(delta[focus].mean() / n_folds),
                focus_net_contribution_share=float(delta[focus].sum() / delta.sum()) if delta.sum() != 0 else None,
                without_focus_mean_delta=float(np.delete(delta, focus, 0).mean()),
                fold_mean_delta=delta.mean(1).tolist(), leave_one_fold_out=report)


def analyze_paired(delta, records, args):
    x = delta.mean(1)
    folds = np.array([r['fold'] for r in records])
    names = ['mean', 'median', 'trim_10', 'trim_20', 'winsor_10', 'winsor_20']
    result = dict(status='scene_paired', n_scenes=len(x), n_seeds=delta.shape[1],
                  mean_delta=float(x.mean()), median_delta=float(np.median(x)),
                  win_rate_strict=float((x > 0).mean()), tie_rate_strict=float((x == 0).mean()),
                  win_rate_eps=float((x > args.eps).mean()), tie_rate_eps=float((abs(x) <= args.eps).mean()),
                  seed_mean_delta=delta.mean(0).tolist(), positive_seeds=int((delta.mean(0) > 0).sum()),
                  bootstrap=bootstrap(x, args.draws, args.bootstrap_seed, names),
                  bootstrap_fold_stratified=bootstrap(x, args.draws, args.bootstrap_seed, ['mean'], folds),
                  robust_per_seed={name: [float(stat(delta[:, j], name)) for j in range(delta.shape[1])] for name in names})
    robust = []
    for name, data in result['bootstrap'].items():
        robust.append(dict(statistic=name, estimate=data['estimate'], ci_low=data['ci95'][0], ci_high=data['ci95'][1]))
    table(args.out / 'robust_statistics.csv', robust)
    lofo = []
    for f in sorted(set(folds)):
        keep = folds != f
        ci = bootstrap(x[keep], args.draws, args.bootstrap_seed)['mean']['ci95']
        lofo.append(dict(omitted_fold=int(f), n_scenes=int(keep.sum()), mean_delta=float(x[keep].mean()),
                         median_delta=float(np.median(x[keep])), ci_low=ci[0], ci_high=ci[1],
                         positive_seeds=int((delta[keep].mean(0) > 0).sum()),
                         **{f'seed_{s}': float(v) for s, v in zip(args.seeds, delta[keep].mean(0))}))
    table(args.out / 'leave_one_fold_out.csv', lofo)
    result['leave_one_fold_out'] = lofo
    sensitivity = []
    for population in ('all', 'without_focus_fold'):
        population_ix = np.flatnonzero(np.ones(len(x), dtype=bool) if population == 'all' else folds != args.focus_fold)
        for rank_by in ('absolute_delta', 'positive_delta'):
            rank = sorted(population_ix, key=lambda i: (-(abs(x[i]) if rank_by == 'absolute_delta' else x[i]), records[i]['scene']))
            if rank_by == 'positive_delta':
                rank = [i for i in rank if x[i] > 0]
            for k in args.top_k:
                if k > len(rank):
                    continue
                removed = rank[:k]
                keep = np.array([i for i in population_ix if i not in set(removed)])
                if not len(keep):
                    continue
                ci = bootstrap(x[keep], args.draws, args.bootstrap_seed)['mean']['ci95']
                sensitivity.append(dict(population=population, rank_by=rank_by, k=k, n_remaining=len(keep),
                                        mean_delta=float(x[keep].mean()), ci_low=ci[0], ci_high=ci[1],
                                        positive_seeds=int((delta[keep].mean(0) > 0).sum()),
                                        removed_scenes=';'.join(records[i]['scene'] for i in removed),
                                        **{f'seed_{s}': float(v) for s, v in zip(args.seeds, delta[keep].mean(0))}))
    table(args.out / 'top_k_sensitivity.csv', sensitivity)
    focus_sum = x[folds == args.focus_fold].sum()
    total = x.sum()
    result.update(focus_fold_mean_delta=float(x[folds == args.focus_fold].mean()),
                  without_focus_mean_delta=float(x[folds != args.focus_fold].mean()),
                  focus_contribution_to_overall=float(focus_sum / len(x)),
                  focus_net_contribution_share=float(focus_sum / total) if total != 0 else None,
                  top_positive_5_gross_share=float(np.sort(x[x > 0])[-5:].sum() / x[x > 0].sum()) if (x > 0).any() else None)
    if all('group' in r for r in records):
        result['group_cluster_bootstrap'] = cluster_bootstrap(x, [str(r['group']) for r in records], args.draws, args.bootstrap_seed)
    return result


def validate_actions(records, lookup, root):
    for r in records:
        sid = r['scene']
        with np.load(Path(root) / 'prepared' / sid / 'gains.npz', allow_pickle=False) as z:
            d = z['D'].astype(np.float32).ravel()
        require(np.isclose(r['baseline_ADE_J0'], float(zero_safe_j0(root, sid)), atol=1e-8, rtol=0), 'J0/cache mismatch')
        with np.load(Path(root) / 'folds' / str(r['fold']) / 'features' / 'test' / (sid + '.npz'), allow_pickle=False) as z:
            C = coverage(z['X'].astype(np.float32))
        selected_coverage = {'BASE': [], 'COVERAGE': []}
        for (seed, scene, arm), row in lookup.items():
            if scene != sid:
                continue
            require(row['U'] <= max(0, d.max()) + 1e-6, 'U exceeds exact r=1 oracle')
            if 'action_index' in row and row.get('swapped') is True:
                ix = row['action_index']
                require(0 <= ix < len(d), 'Invalid selected action index')
                require(np.isclose(row['U'], d[ix], rtol=0, atol=1e-6), 'Selected action gain mismatch')
                selected_coverage[arm].append(C[ix])
        for arm, chosen in selected_coverage.items():
            if chosen:
                mean = np.array(chosen).mean(0)
                for k, value in enumerate(mean):
                    r[f'{arm}_selected_coverage_{BLOCKS[k//6]}_t{k%6+1}'] = float(value)


def policy_rates(lookup, eps, focus):
    output = []
    folds = sorted({r['fold'] for r in lookup.values()})
    seeds = sorted({r['seed'] for r in lookup.values()})
    for population in ['all', 'other_folds'] + [f'fold_{f}' for f in folds]:
        subset = [r for r in lookup.values() if population == 'all' or
                  (population == 'other_folds' and r['fold'] != focus) or population == f"fold_{r['fold']}"]
        for seed in [None] + seeds:
            for arm in ('BASE', 'COVERAGE'):
                rows = [r for r in subset if r['variant'] == arm and (seed is None or r['seed'] == seed)]
                if not rows or not all('swapped' in r for r in rows):
                    continue
                swaps = [r for r in rows if r['swapped']]
                output.append(dict(population=population, seed='all_fixed_seeds' if seed is None else seed,
                                   variant=arm, n_scene_seed=len(rows), n_swaps=len(swaps),
                                   no_op_rate=1-len(swaps)/len(rows),
                                   selected_beneficial_rate_strict=sum(r['U'] > 0 for r in swaps)/len(swaps) if swaps else None,
                                   selected_beneficial_rate_eps=sum(r['U'] > eps for r in swaps)/len(swaps) if swaps else None,
                                   harmful_swap_rate=sum(r['U'] < -eps for r in swaps)/len(swaps) if swaps else None))
    return output


def associations(records, focus):
    """Exploratory Spearman correlations; no 440-feature significance mining."""
    def rank(a):
        order = np.argsort(a, kind='stable')
        ranks = np.empty(len(a), dtype=float)
        start = 0
        while start < len(a):
            stop = start + 1
            while stop < len(a) and a[order[stop]] == a[order[start]]:
                stop += 1
            ranks[order[start:stop]] = (start + stop - 1) / 2
            start = stop
        return ranks
    output = []
    metrics = ['baseline_ADE_J0', 'oracle_G1', 'action_space_size'] + [
        'coverage_' + name + '_positive_action_fraction' for name in BLOCKS]
    for label, population in [('all', records), ('focus_fold', [r for r in records if r['fold'] == focus]),
                              ('other_folds', [r for r in records if r['fold'] != focus])]:
        for metric in metrics:
            subset = [r for r in population if metric in r and 'delta_mean' in r]
            if len(subset) < 3:
                continue
            a, b = rank(np.array([r[metric] for r in subset])), rank(np.array([r['delta_mean'] for r in subset]))
            rho = float(np.corrcoef(a, b)[0, 1]) if a.std() > 0 and b.std() > 0 else None
            output.append(dict(population=label, metric=metric, n_scenes=len(subset), spearman_rho=rho))
    return output


def zero_safe_j0(root, sid):
    with np.load(Path(root) / 'prepared' / sid / 'gains.npz', allow_pickle=False) as z:
        return float(z['J0'])


def write_report(args, result, missing, differences):
    share = result.get('focus_net_contribution_share')
    lines = ['# Coverage 离线诊断', '', f"数据状态：{result['status']}。",
             f"平均 paired ΔU={result['mean_delta']:+.6f} m；fold{args.focus_fold} 平均 ΔU={result['focus_fold_mean_delta']:+.6f} m；",
             f"去掉 fold{args.focus_fold} 后 ΔU={result['without_focus_mean_delta']:+.6f} m。"]
    if share is not None:
        lines += [f'fold{args.focus_fold} 的净贡献为总净收益的 {share:.1%}（超过 100% 表示其余 folds 合计抵消收益）。']
    if result['without_focus_mean_delta'] <= 0 < result['mean_delta']:
        lines += [f'当前样本的正均值依赖 fold{args.focus_fold}；这尚不能判定依赖该 fold 内少数 scene。']
    if 'bootstrap' in result:
        lines += ['', '|估计量|ΔU (m)|scene bootstrap 95% CI|', '|---|---:|---|']
        for name, data in result['bootstrap'].items():
            lo, hi = data['ci95']
            lines += [f"|{name}|{data['estimate']:+.6f}|[{lo:+.6f}, {hi:+.6f}]|"]
        lines += ['', 'trim/winsor 每尾 10%/20%；bootstrap 内重新计算截尾边界。top-k 删除集固定，CI 仅描述剩余场景，不能用于选择 k 后的显著性宣称。']
    if differences:
        lines += ['', f'fold{args.focus_fold} 与其他 folds 的缓存差异（每个 scene 等权）：', '', '|指标|fold 均值|其他均值|', '|---|---:|---:|']
        for key in ('baseline_ADE_J0', 'oracle_G1', 'action_space_size', 'all_action_beneficial_rate_eps'):
            d = next((d for d in differences if d['metric'] == key), None)
            if d:
                lines += [f"|{key}|{d['focus_mean']:.6f}|{d['other_mean']:.6f}|"]
    if 'cache_focus_summary' in result:
        audit = result['cache_focus_summary']
        lines += ['', f"fold{args.focus_fold} 的 oracle_G1 中位数 {audit['focus_oracle_median']:.6f} m；其他 folds {audit['other_oracle_median']:.6f} m。",
                  f"前三个 oracle 场景占该 fold oracle 总量 {audit['top3_oracle_share']:.1%}。这是 headroom 集中度，不能替代 ΔU 集中度。",
                  '优先核查场景：' + '、'.join(audit['top3_oracle_scenes']) + '（按 oracle 排序，不是按 Coverage 收益排序）。',
                  f"真实 group 字段有 {audit['n_groups']} 个不同值；单场景 group 无法估计组内稳定性。"]
    lines += ['', '缺失项：' + ('；'.join(missing) if missing else '无核心结果缺失。'), '',
              '结论模板：',
              '1. 总均值 [ ]、去掉 fold2 [ ]；top-1/3/5/10 删除后 [ ]；10%/20% trim [ ]、winsor [ ]。判为 [依赖 fold2 / 依赖少数 scene / 对这些删除稳健]，CI [跨零/不跨零]。',
              '2. fold2 内 top positive/negative scenes [ ]；跨 seed 方差与正向次数 [ ]；按真实 group/category 的贡献 [ ]。',
              '3. fold2 的 J0/G1/action-space [ ]，Coverage 相对 BASE 的 no-op/beneficial rate [ ]；现有 coverage 分量差异 [ ]。这些是描述关联，机制仍需逐场景选择记录支持。',
              '4. fold2 教会我们 [高 headroom / 特定场景组成 / 更少有害 swap / 更好利用 coverage]，仅填写数据支持的内容；不增加 feature，不据探索性分析宣称因果。', '',
              'scene bootstrap 固定已训练的 5 seeds；不包含重新训练不确定性。同 group scene 可能相关，另报 group cluster bootstrap；本轮仍是已观察 Val100 的探索性诊断。']
    (args.out / 'REPORT.md').write_text('\n'.join(lines) + '\n', encoding='utf-8')


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('--root', type=Path, default=Path('/root/autodl-tmp/skill_context_selector_workspace_v2'))
    p.add_argument('--rows', type=Path, help='Existing raw BASE/COVERAGE rows; never the summary')
    p.add_argument('--reference-summary', type=Path, help='Optional reproduction gate against archived v3 summary')
    p.add_argument('--log', type=Path, default=Path('/root/autodl-tmp/coverage_multiseed_v3.log'))
    p.add_argument('--out', type=Path, default=Path('coverage_diagnostics'))
    p.add_argument('--aggregate-only', action='store_true', help='Explicitly allow incomplete analysis from fold log + caches')
    p.add_argument('--seeds', type=int, nargs='+', default=SEEDS)
    p.add_argument('--n-scenes', type=int, default=100)
    p.add_argument('--n-folds', type=int, default=5)
    p.add_argument('--focus-fold', type=int, default=2)
    p.add_argument('--eps', type=float, default=1e-5)
    p.add_argument('--draws', type=int, default=5000)
    p.add_argument('--bootstrap-seed', type=int, default=20261020)
    p.add_argument('--top-k', type=int, nargs='+', default=[0, 1, 2, 3, 5, 10, 20])
    args = p.parse_args()
    require(len(args.seeds) == len(set(args.seeds)), 'Repeated seeds')
    require(args.draws >= 100 and 0 <= args.focus_fold < args.n_folds and args.eps >= 0, 'Invalid analysis arguments')
    require(all(k >= 0 for k in args.top_k), 'Negative top-k')
    args.out.mkdir(parents=True, exist_ok=True)
    provenance, missing = [], []
    provenance.append(fingerprint(__file__))
    cache = collect_cache(args.root, args.eps, provenance) if args.root.exists() else []
    records = cache
    if args.rows:
        scenes, delta, paired, lookup = pair_rows(read_rows(args.rows), args.seeds, args.n_scenes, args.n_folds, args.eps)
        provenance.append(fingerprint(args.rows))
        if cache:
            by_scene = {r['scene']: r for r in cache}
            require(set(scenes) == set(by_scene), 'Row/cache scene sets differ')
            records = []
            for row in paired:
                c = by_scene[row['scene']]
                require(row['fold'] == c['fold'], 'Row/cache fold mismatch')
                if 'baseline_ADE_J0' in row:
                    require(np.isclose(row['baseline_ADE_J0'], c['baseline_ADE_J0'], atol=1e-8, rtol=0), 'Row/cache J0 mismatch')
                records.append({**c, **row})
            validate_actions(records, lookup, args.root)
            for r in records:
                if r['oracle_G1'] > args.eps:
                    r['delta_over_oracle_G1'] = r['delta_mean'] / r['oracle_G1']
                    for arm in ('BASE', 'COVERAGE'):
                        r[arm + '_oracle_capture'] = r[arm + '_U_mean'] / r['oracle_G1']
        else:
            records = paired
            missing.append('184D/coverage/oracle 缓存')
        result = analyze_paired(delta, records, args)
        if args.reference_summary:
            reference = json.loads(args.reference_summary.read_text(encoding='utf-8'))
            require(reference['seeds'] == args.seeds, 'Archived summary seed order differs')
            for actual, expected in [(result['mean_delta'], reference['mean_paired_delta']),
                                     (result['seed_mean_delta'], reference['seed_mean_delta']),
                                     (result['median_delta'], reference['median_paired_delta']),
                                     (result['win_rate_strict'], reference['scene_win_rate'])]:
                require(np.allclose(actual, expected, atol=1e-8, rtol=0), 'Raw rows fail archived summary reproduction gate')
            provenance.append(fingerprint(args.reference_summary))
            result['archived_summary_gate'] = 'PASS (point estimates; CI depends on resampling sequence)'
        ranked = sorted(records, key=lambda r: (-r['delta_mean'], r['scene']))
        for i, row in enumerate(ranked, 1):
            row['rank_delta'] = i
            row['overall_mean_contribution'] = row['delta_mean'] / len(ranked)
        table(args.out / 'scene_ranking.csv', ranked)
        focused = [r for r in ranked if r['fold'] == args.focus_fold]
        table(args.out / 'focus_scene_ranking.csv', focused)
        for prefix, population in [('all', ranked), ('focus', focused)]:
            table(args.out / (prefix + '_top_positive.csv'), [r for r in population if r['delta_mean'] > 0][:10])
            table(args.out / (prefix + '_top_negative.csv'), sorted([r for r in population if r['delta_mean'] < 0], key=lambda r: (r['delta_mean'], r['scene']))[:10])
        if not all('swapped' in r for r in lookup.values()):
            missing.append('完整 swapped 标记；U=0 不等价于 no-op')
        if not all('action_index' in r for r in lookup.values() if r.get('swapped')):
            missing.append('selected action_index；无法检查所选 coverage 分量')
        table(args.out / 'paired_rows.csv', list(lookup.values()))
        table(args.out / 'policy_rates.csv', policy_rates(lookup, args.eps, args.focus_fold))
        table(args.out / 'mechanism_associations.csv', associations(records, args.focus_fold))
    else:
        require(args.aggregate_only, 'Raw rows not specified. Supply --rows, or explicitly use --aggregate-only for partial fold/cache analysis. No training is allowed.')
        result = aggregate_log(args.log, args.seeds, args.n_folds, args.focus_fold)
        provenance.append(fingerprint(args.log))
        if cache:
            counts = [sum(r['fold'] == f for r in cache) for f in range(args.n_folds)]
            require(len(cache) == args.n_scenes and len(set(counts)) == 1, 'Aggregate weighting needs complete equal-size folds')
        else:
            missing.append('fold 大小尚未从缓存验证，aggregate 假设等大')
        table(args.out / 'leave_one_fold_out.csv', result['leave_one_fold_out'])
        missing += ['逐场景 ΔU/跨seed方差/top scenes', 'trim/winsor/top-k sensitivity/scene bootstrap',
                    'BASE/COVERAGE selected beneficial rate 与 no-op rate', 'group paired ΔU（仅有组成与缓存统计）']
    if records:
        table(args.out / 'scene_metrics.csv', records)
        stats, differences = compare_folds(records, args.focus_fold)
        table(args.out / 'fold_metric_statistics.csv', stats)
        table(args.out / 'focus_vs_other_metrics.csv', differences)
        groups, composition = group_tables(records, args.draws, args.bootstrap_seed)
        table(args.out / 'group_analysis.csv', groups)
        table(args.out / 'group_fold_composition.csv', composition)
        if cache:
            focus_cache = sorted([r for r in cache if r['fold'] == args.focus_fold], key=lambda r: (-r['oracle_G1'], r['scene']))
            table(args.out / 'focus_oracle_ranking.csv', focus_cache)
            oracle_total = sum(r['oracle_G1'] for r in focus_cache)
            result['cache_focus_summary'] = dict(
                focus_oracle_median=float(np.median([r['oracle_G1'] for r in focus_cache])),
                other_oracle_median=float(np.median([r['oracle_G1'] for r in cache if r['fold'] != args.focus_fold])),
                top3_oracle_share=sum(r['oracle_G1'] for r in focus_cache[:3])/oracle_total if oracle_total else 0.,
                top3_oracle_scenes=[r['scene'] for r in focus_cache[:3]],
                n_groups=len({r['group'] for r in cache if 'group' in r}))
    else:
        differences = []
    result['missing'] = missing
    dump(args.out / 'summary.json', result)
    dump(args.out / 'provenance.json', dict(arguments=vars(args), sources=provenance, numpy_version=np.__version__))
    write_report(args, result, missing, differences)
    print(json.dumps({k: result[k] for k in ('status', 'mean_delta', 'focus_fold_mean_delta', 'without_focus_mean_delta', 'missing')}, ensure_ascii=False, indent=2))
    return 0


if __name__ == '__main__':
    if hasattr(sys.stdout, 'reconfigure'):
        sys.stdout.reconfigure(encoding='utf-8')
    try:
        raise SystemExit(main())
    except (ValueError, FileNotFoundError, KeyError) as e:
        raise SystemExit('Analysis blocked: ' + str(e))
