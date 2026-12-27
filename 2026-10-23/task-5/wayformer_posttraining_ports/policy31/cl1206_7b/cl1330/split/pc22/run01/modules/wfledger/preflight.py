"""Label-free acceptance helpers for plan §5 and the registered controls."""
from collections import Counter, defaultdict
from pathlib import Path

import numpy as np

from .history import AGENT_FIELDS, ANCHOR, K, SLOTS, action_key, build_action, input_sha, load_cache_index, load_window
from .ledger import Ledger
from .storage import array_sha, canonical, digest


def verify_cache_against_ledger(cache, ledger_dir, ledger_sha):
    ledger = Ledger(ledger_dir, ledger_sha)
    cache = Path(cache)
    items = load_cache_index(cache, ledger.header['cache_sha256'])['windows']
    if len(items) != len(ledger.windows):
        raise ValueError('cache and ledger window counts differ')
    observed = {}
    for row, meta in zip(items, ledger.windows):
        window = load_window(cache, row)
        if window.identity != meta['window_id'] or window.key != meta['key']:
            raise ValueError('cache and ledger anchors differ')
        if tuple(meta['slot_ids']) != window.slot_ids or tuple(meta['candidate_ids']) != window.candidate_ids:
            raise ValueError('cache and ledger native action sources differ')
        map_hash = array_sha(window.maps)
        for i, action in enumerate(window.actions):
            arrays, ids = build_action(window, action)
            if (action_key(window, action) != meta['actions'][i]
                    or input_sha(window, arrays, ids, map_hash) != meta['input_sha256'][i]):
                raise ValueError('cache and ledger action input identity differs')
        observed[window.identity] = len(window.actions)
    return observed


def verify_compaction(window):
    """Check compact shifts, original slot writeback, and replacement tail independently."""
    for action in window.actions:
        arrays, ids = build_action(window, action)
        o = action.slot
        keep = [index for index in range(SLOTS) if index != o]
        if action.kind == 'S0':
            if ids != window.slot_ids or array_sha(arrays) != array_sha(window.s0):
                raise ValueError('S0 differs')
            continue
        expected = tuple(window.slot_ids[i] for i in keep)
        if ids[:-1] != expected or ids[0] != window.slot_ids[0]:
            raise ValueError('compacted identity prefix differs')
        for field in AGENT_FIELDS:
            src, actual = window.s0[field], arrays[field]
            if actual[:-1].tobytes() != src[keep].tobytes():
                raise ValueError('compacted history prefix differs')
            if action.kind == 'D':
                if ids[-1] is not None or actual[-1].tobytes() != np.zeros_like(src[-1]).tobytes():
                    raise ValueError('deletion tail is not zero and unused')
                restored = np.concatenate((actual[:o], src[o:o + 1], actual[o:-1]))
                if restored.tobytes() != src.tobytes():
                    raise ValueError('writeback differs from S0')
            else:
                outside = window.candidates[field][action.candidate]
                if ids[-1] != window.candidate_ids[action.candidate] or actual[-1].tobytes() != outside.tobytes():
                    raise ValueError('replacement tail disagrees with the candidate')
    return len(window.actions)


def compare_permutation(adapter, window, permutation):
    n = window.occupancy
    if sorted(permutation) != list(range(1, n + 1)):
        raise ValueError('permutation must rearrange all and only the occupied non-target slots')
    def batch(order):
        return {**{k: a[order][None] for k, a in window.s0.items()},
                **{k: np.asarray(a)[None] for k, a in window.maps.items()}}
    original = adapter.forward(batch(list(range(SLOTS))))
    after = adapter.forward(batch([0, *permutation, *range(n+1, SLOTS)]))
    delta = original[0][:, :, :30, :2].astype(np.float64) - after[0][:, :, :30, :2].astype(np.float64)
    maximum = float(np.hypot(delta[..., 0], delta[..., 1]).max())
    same = bool(np.array_equal(original[2], after[2]))
    return dict(max_xy_m=maximum, top1_same=same, passed=same and maximum <= 1e-3)


def window_counts(window):
    occupied = window.occupancy
    outside = len(window.candidate_ids)
    history_pool = len(set(x for x in window.slot_ids[1:] if x is not None) | set(window.candidate_ids))
    actions = Counter(a.kind for a in window.actions)
    if (outside != max(0, history_pool - K) or occupied != min(history_pool, K)
            or (actions['S0'], actions['D'], actions['R']) != (1, occupied, K * outside)):
        raise ValueError('independent N, L, occupancy, and action count disagree')
    current_invalid = int((~window.candidates['obj_trajs_mask'][:, ANCHOR]).sum())
    return dict(window_id=window.identity, key=window.key, vehicle_day=window.vehicle_day,
                coverage=window.coverage, N=history_pool, L=outside, n_occ=occupied,
                anchor_invalid_candidates=current_invalid, native=actions['S0'],
                deletions=actions['D'], replacements=actions['R'], full_slot_nominal=1 + K + K * outside)


def l_strata(values):
    positive = np.asarray([value for value in values if value > 0], dtype=np.float64)
    if not len(positive):
        return dict(zero=sum(x == 0 for x in values), positive=0, cuts=None, positive_counts=None)
    lo, hi = np.quantile(positive, [1 / 3, 2 / 3], method='linear')
    return dict(zero=sum(x == 0 for x in values), positive=len(positive), cuts=[float(lo), float(hi)],
                positive_counts=[int((positive <= lo).sum()), int(((lo < positive) & (positive <= hi)).sum()),
                                 int((positive > hi).sum())])


def summarize_counts(windows):
    rows = [window_counts(window) for window in windows]
    if len({row['window_id'] for row in rows}) != len(rows):
        raise ValueError('7a input contains duplicate anchors')
    groups = {'all': rows, **{kind: [r for r in rows if r['coverage'] == kind] for kind in ('original', 'filled')}}
    daily = defaultdict(lambda: {'windows': 0, 'zero_L': 0})
    for row in rows:
        day = daily[row['vehicle_day']]
        day['windows'] += 1
        day['zero_L'] += row['L'] == 0
    result = {}
    for group, entries in groups.items():
        values = [r['L'] for r in entries]
        result[group] = dict(windows=len(entries), zero_L=sum(x == 0 for x in values),
                             zero_L_share=sum(x == 0 for x in values) / len(values) if values else None,
                             L_median=float(np.median(values)) if values else None,
                             L_p90=float(np.quantile(values, .9, method='linear')) if values else None,
                             L_max=max(values) if values else None,
                             underfull=sum(r['n_occ'] < K for r in entries),
                             full_without_outside=sum(r['n_occ'] == K and r['L'] == 0 for r in entries),
                             N_zero=sum(r['N'] == 0 for r in entries),
                             **{name: sum(r[name] for r in entries) for name in (
                                 'native', 'deletions', 'replacements', 'full_slot_nominal', 'anchor_invalid_candidates')})
    return dict(rows=rows, groups=result, daily=dict(daily), strata=l_strata([r['L'] for r in rows]))


def check_autobot_reference(positive_l_values):
    reference = l_strata(positive_l_values)
    if reference['cuts'] != [26.0, 52.0] or reference['positive_counts'] != [837, 818, 800]:
        raise ValueError('registered AutoBot reference reproduction failed')
    return reference


def check_speed_list(path, expected_sha256, eligible_windows):
    raw = Path(path).read_bytes()
    observed = digest(raw)
    if observed != expected_sha256:
        raise ValueError(f'speed list digest differs: expected {expected_sha256}, observed {observed}')
    ids = raw.decode('utf-8').splitlines()
    if not ids or len(set(ids)) != len(ids) or not set(ids).issubset(eligible_windows):
        raise ValueError('speed list must be distinct registered window keys')
    return dict(sha256=observed, count=len(ids), ordered_id_sha256=digest(canonical(ids)))
