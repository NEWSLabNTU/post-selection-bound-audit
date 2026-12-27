"""Label-free window counts, fixed control lists, and the post-forward comparison."""
from collections import Counter
import hashlib
from pathlib import Path

import numpy as np

from wfledger.history import K, load_cache_index, load_window
from wfledger.preflight import check_autobot_reference, compare_permutation, verify_compaction, window_counts
from wfledger.storage import file_sha, json_new, json_verified

PERM_SEED = 20261111


def registered_id(key):
    return f"{key['recording_id']}|{key['anchor_us']}|{key['center_id']}"


def speed_rows(rows):
    ranked = sorted((r for r in rows if r['L'] > 0), key=lambda r: (r['L'], r['id'].encode()))
    width, extra = divmod(len(ranked), 4)
    start, result = 0, []
    for level in range(4):
        end = start + width + (level < extra)
        keys = [(hashlib.sha256(('swap-throughput-v1|' + r['id']).encode()).hexdigest(), r['id'], r['L'])
                for r in ranked[start:end]]
        keys.sort(key=lambda r: (r[0], r[1].encode()))
        result.extend(dict(stratum=level, rank=i, id=wid, L=lval, selection_sha256=sha)
                      for i, (sha, wid, lval) in enumerate(keys[:25], 1))
        start = end
    return result


def group_counts(rows):
    lengths = [r['L'] for r in rows]
    return dict(n=len(rows), zero_l=sum(v == 0 for v in lengths),
                zero_l_share=sum(v == 0 for v in lengths)/len(rows) if rows else None,
                L_median=float(np.quantile(lengths, 0.5, method='linear')) if rows else None,
                L_p90=float(np.quantile(lengths, 0.9, method='linear')) if rows else None,
                L_max=max(lengths, default=None), full_slot_nominal=sum(r['full_slot_nominal'] for r in rows),
                S0=sum(r['native'] for r in rows), D=sum(r['deletions'] for r in rows), R=sum(r['replacements'] for r in rows),
                underfull=sum(r['n_occ'] < K for r in rows), full_zero=sum(r['n_occ'] == K and r['L'] == 0 for r in rows),
                no_history_objects=sum(r['N'] == 0 for r in rows),
                invalid_anchor_candidates=sum(r['anchor_invalid_candidates'] for r in rows))


def input_preflight(cache, cache_sha, destination, autobot, scope, expected_source):
    index = load_cache_index(cache, cache_sha)
    if index['bindings'] != expected_source:
        raise ValueError('cache H5, source, whitelist or window bindings differ')
    ref = json_verified(autobot['path'], autobot['sha256'])
    if scope == 'full':
        check_autobot_reference(ref['positive_L'])
    rows = []
    for entry in index['windows']:
        window = load_window(cache, entry)
        counts = window_counts(window)
        rows.append(dict(id=registered_id(window.key), wid=window.identity,
                         day=window.vehicle_day, recording=window.key['recording_id'], **counts))
        verify_compaction(window)
    groups = {k: group_counts([r for r in rows if k == 'all' or r['coverage'] == ('filled' if k == 'added' else k)])
              for k in ('all', 'original', 'added')}
    if scope == 'full' and (groups['all']['n'], groups['original']['n'], groups['added']['n']) != (2915, 2132, 783):
        raise ValueError('registered development coverage differs')
    positives = [r['L'] for r in rows if r['L'] > 0]
    cuts = list(map(float, np.quantile(positives, [1/3, 2/3], method='linear'))) if positives else None
    memberships = Counter(1 if v <= cuts[0] else 2 if v <= cuts[1] else 3 for v in positives)
    day = {d: group_counts([r for r in rows if r['day'] == d]) for d in sorted({r['day'] for r in rows})}
    for r in rows:
        if not r['day'] or r['replacements'] != K*r['L']:
            raise ValueError('missing day or action count disagreement')
    destination = Path(destination)
    destination.mkdir()
    json_new(destination / 'WINDOW_COUNTS.json', rows)
    speed = speed_rows(rows)
    json_new(destination / 'SPEED_WINDOWS.json', speed)
    summary = dict(cache_sha256=cache_sha, bindings=expected_source, scope=scope, checks='pass',
                   speed_sha256=file_sha(destination / 'SPEED_WINDOWS.json'),
                   windows_sha256=file_sha(destination / 'WINDOW_COUNTS.json'), autobot_sha256=autobot['sha256'],
                   coverage=groups, days=day, positive_L_cuts=cuts,
                   positive_L_counts=[memberships[i] for i in (1, 2, 3)])
    if scope == 'full':
        from control04 import lock_orders
        summary['orders_sha256'] = lock_orders(index['windows'],speed,cache_sha,summary['speed_sha256'],destination)
    json_new(destination / 'INPUT_PREFLIGHT.json', summary)
    return summary


def batch_for(window, fields=None):
    return {**{k: a[None] for k, a in (window.s0 if fields is None else fields).items()},
            **{k: np.asarray(a)[None] for k, a in window.maps.items()}}


def sorted_permutations(occupancy):
    occ = list(range(1, occupancy + 1))
    rng = np.random.Generator(np.random.PCG64(PERM_SEED))
    return [occ[::-1], *[list(map(int, rng.permutation(occ))) for _ in range(3)]]


def repeat_check(a, b):
    xy = a[0][:, :, :, :2].astype(np.float64) - b[0][:, :, :, :2].astype(np.float64)
    return dict(max_xy_m=float(np.hypot(xy[..., 0], xy[..., 1]).max()),
                max_probability=float(np.max(np.abs(a[1].astype(np.float64) - b[1].astype(np.float64)))),
                same_top1=bool(np.array_equal(a[2], b[2])))


def forward_controls(cache, cache_sha, adapter, input_preflight_path, input_preflight_sha, destination):
    inputs = json_verified(input_preflight_path, input_preflight_sha)
    if inputs['checks'] != 'pass' or inputs['cache_sha256'] != cache_sha:
        raise ValueError('label-free input check is absent')
    speed = json_verified(Path(input_preflight_path).with_name('SPEED_WINDOWS.json'), inputs['speed_sha256'])
    cache_rows = load_cache_index(cache, cache_sha)['windows']
    available = {registered_id(row['key']): row for row in cache_rows}
    if any(row['id'] not in available for row in speed):
        raise ValueError('fixed speed window missing from cache')
    # Coverage rehearsal runs on every rehearsed window. Full T5 and permutation
    # use the locked list; B10 writeback, T3 and changed-batch receipts are distinct.
    selected = cache_rows if inputs['scope'] == 'rehearsal' else [available[r['id']] for r in speed]
    if not selected:
        raise ValueError('no admissible controls')
    results = []
    for item in selected:
        window = load_window(cache, item)
        a = adapter.forward(batch_for(window))
        b = adapter.forward(batch_for(window))
        repeat = repeat_check(a, b)
        repeat_pass = repeat['max_xy_m'] <= 1e-5 and repeat['max_probability'] <= 1e-6 and repeat['same_top1']
        perms = [dict(order=order, **compare_permutation(adapter, window, order))
                 for order in sorted_permutations(window.occupancy)] if window.occupancy >= 2 else []
        results.append(dict(wid=window.identity, repeat=repeat, permutations=perms,
                            passed=bool(repeat_pass and all(p['passed'] for p in perms))))
    passed = all(r['passed'] for r in results)
    json_new(destination, dict(status='pass' if passed else 'hold', cache_sha256=cache_sha,
                               input_preflight_sha256=input_preflight_sha, speed_sha256=inputs['speed_sha256'],
                               model=adapter.identity, results=results))
    if not passed:
        raise ValueError('T5 or fixed permutation failed; raw results retained')
