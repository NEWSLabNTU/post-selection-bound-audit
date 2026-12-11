#!/usr/bin/env python3
"""CL v1.01 in-memory ego scorer, adapted from cl80; all metrics in mm.

score(eval_list, h5_records, authority_windows, model_outputs): mappings use
(recording_id, actual_anchor_timestamp_us, model_timestamps_sha256) keys.
authority_windows values contain scenario (51 frames) and timestamps_us, for
the real eligibility function. Records contain centre-frame history_xy (21,2),
history_valid (21,), center_gt_trajs and center_gt_trajs_mask (>=30 frames).
Outputs contain trajectories (6,>=30,>=2) and probabilities (6,).
vehicle_id/date must be supplied explicitly from the registered list's source;
no files, H5, model or server are opened by score. Run local tests with python -B.
"""
import hashlib
import importlib.util
import math
from pathlib import Path
import sys

import numpy as np
import reference_predictors as RP

ELIG_SHA = '0de573016638ddb4315b7961d1611565926fba933c0290946f9846e9f2727945'
E = None


def load_eligibility(path):
    """Call before score: verify and load the explicitly supplied module path."""
    global E
    path = Path(path)
    if hashlib.sha256(path.read_bytes()).hexdigest() != ELIG_SHA:
        raise RuntimeError(f'{path}: SHA-256 mismatch')
    spec = importlib.util.spec_from_file_location('cl101_eligibility', path)
    module = importlib.util.module_from_spec(spec)
    sys.modules[spec.name] = module
    spec.loader.exec_module(module)
    E = module
    return E

SCORING_FRAMES = 30
LIST_FIELDS = ('recording_id', 'actual_anchor_timestamp_us', 'model_timestamps_sha256', 'vehicle_id', 'date')
VERSION = 'cl101-ego-scorer-1'


class ScoringStopped(ValueError):
    def __init__(self, ident, field, reason, coverage=None):
        super().__init__(f'{ident}: {field}: {reason}')
        self.report = {'identity': list(ident), 'field': field, 'stop_reason': reason, 'coverage': coverage}


def identity(row):
    try:
        anchor = int(row['actual_anchor_timestamp_us'])
    except (TypeError, ValueError) as exc:
        raise ValueError(f'{row.get("recording_id")}: actual_anchor_timestamp_us must be integer microseconds') from exc
    return (str(row['recording_id']), anchor, str(row['model_timestamps_sha256']))


def _mask(value, label, exact=False):
    m = np.asarray(value)
    if m.ndim != 1 or (len(m) != 30 if exact else len(m) < 30) or not np.all(np.isin(m[:30], [0, 1])):
        raise ValueError(f'{label}: expected binary mask with {"exactly" if exact else "at least"} 30 frames')
    return m[:30].astype(bool)


def authority_mask(window, ident):
    for field in ('timestamps_us', 'scenario'):
        if field not in window:
            raise ScoringStopped(ident, field, 'missing authority window field')
    timestamps = window['timestamps_us']
    if len(timestamps) != 51 or int(timestamps[20]) != ident[1]:
        raise ScoringStopped(ident, 'timestamps_us', '51-frame authority window does not match anchor')
    try:
        result = E.ego_evaluation_eligibility(window['scenario'], timestamps)
    except (KeyError, TypeError, ValueError) as exc:
        raise ScoringStopped(ident, 'authority scenario/timestamps_us', str(exc)) from exc
    mask = _mask(result['future_scoring_mask'], f'{ident}: future_scoring_mask', exact=True)
    if not result['eligible'] or not result['history_valid_mask'][20]:
        raise ScoringStopped(ident, 'ego_evaluation_eligibility', f'data/mapping anomaly: {result["reasons"]}')
    return mask


def mask_check(authority, h5_mask, label='window'):
    a = _mask(authority, f'{label}: future_scoring_mask', exact=True)
    h = _mask(h5_mask, f'{label}: center_gt_trajs_mask')
    return {'equal': bool(np.array_equal(a, h)), 'differing_frames': np.flatnonzero(a != h).tolist()}


def _valid_index(mask):
    idx = np.flatnonzero(_mask(mask, 'scoring mask', exact=True))
    if not len(idx):
        raise ValueError('scoring mask: no valid frame')
    return idx


def ade(traj, gt, mask):
    idx = _valid_index(mask)
    d = np.linalg.norm(np.asarray(traj)[idx, :2] - np.asarray(gt)[idx, :2], axis=1)
    return 1000.0 * math.fsum(d.tolist()) / len(idx)


def fde_last_valid(traj, gt, mask):
    i = int(_valid_index(mask)[-1])
    return 1000.0 * float(np.linalg.norm(np.asarray(traj)[i, :2] - np.asarray(gt)[i, :2]))


def multimodal_metrics(trajectories, probabilities, gt, mask, label='window'):
    t, p, g = (np.asarray(x, dtype=np.float64) for x in (trajectories, probabilities, gt))
    if t.ndim != 3 or t.shape[0] != 6 or t.shape[1] < 30 or t.shape[2] < 2:
        raise ValueError(f'{label}: trajectories must be (6,>=30,>=2)')
    if g.ndim != 2 or g.shape[0] < 30 or g.shape[1] < 2:
        raise ValueError(f'{label}: center_gt_trajs must be (>=30,>=2)')
    if p.shape != (6,) or not np.all(np.isfinite(p)):
        raise ValueError(f'{label}: probabilities must be six finite values')
    for field, values in (('trajectories', t[:, :30, :2]), ('center_gt_trajs', g[:30, :2])):
        if not np.all(np.isfinite(values)):
            raise ValueError(f'{label}: {field} non-finite scoring coordinates')
    k = int(np.argmax(p))  # cl80 tie convention: lowest mode index.
    per_mode = [ade(t[m], g, mask) for m in range(6)]
    return {'top1_mode': k, 'top1_ade': per_mode[k], 'min_ade': min(per_mode),
            'fde_top1_last_valid': fde_last_valid(t[k], g, mask), 'per_mode_ade': per_mode}


def coverage(eval_list, h5_records):
    listed = [identity(r) for r in eval_list]
    if len(set(listed)) != len(listed):
        raise ValueError('evaluation list: duplicate anchor identity')
    rows = [{'identity': list(i), 'h5_record': i in h5_records} for i in listed]
    return {'listed': len(listed), 'with_record': sum(r['h5_record'] for r in rows),
            'coverage_gaps': [r['identity'] for r in rows if not r['h5_record']], 'rows': rows,
            'records_not_on_list': sorted([list(i) for i in set(h5_records) - set(listed)])}


def _mean(values):
    values = list(values)
    return math.fsum(values) / len(values)


def aggregate(rows, field):
    """Window -> recording -> (vehicle_id,date) -> equal vehicle-day weight."""
    by_rec = {}
    for r in rows:
        v = float(r[field])
        if not math.isfinite(v):
            raise ValueError(f'{r.get("identity", r["recording_id"])}: {field} non-finite')
        key = (r['vehicle_id'], r['date'], r['recording_id'])
        by_rec.setdefault(key, []).append(v)
    rec_mean = {k: _mean(v) for k, v in by_rec.items()}
    by_day = {}
    for (vehicle, date, _), value in rec_mean.items():
        by_day.setdefault((vehicle, date), []).append(value)
    days = {d: _mean(v) for d, v in sorted(by_day.items())}
    return {'total': _mean(days.values()), 'days': days, 'recordings': rec_mean,
            'n_windows': len(rows), 'n_recordings': len(rec_mean), 'n_days': len(days),
            'contrast_pooled_window_mean': _mean(float(r[field]) for r in rows)}


def paired_bootstrap(differences):
    """Fixed F3 paired vehicle-day percentile bootstrap; values and result in mm."""
    d = np.asarray(differences, dtype=np.float64)
    if d.ndim != 1:
        raise ValueError('paired_bootstrap: expected one difference per vehicle-day')
    n, r = len(d), 10_000
    result = {'n_days': n, 'replicates': r, 'seed': 20261021,
              'upper_index': math.ceil(0.975 * r) - 1}
    if n < 2 or not np.all(np.isfinite(d)):
        return {**result, 'computable': False, 'mean_mm': None, 'upper_mm': None,
                'reason': 'N < 2 or non-finite vehicle-day difference'}
    rng = np.random.Generator(np.random.PCG64(20261021))
    draws = rng.integers(0, n, size=(r, n))
    means = np.sort(np.mean(d[draws], axis=1))
    mean = float(np.mean(d))
    if not math.isfinite(mean) or not np.all(np.isfinite(means)):
        return {**result, 'computable': False, 'mean_mm': None, 'upper_mm': None, 'reason': 'non-finite mean'}
    return {**result, 'computable': True, 'mean_mm': mean,
            'upper_mm': float(means[result['upper_index']]), 'reason': None}


def minimum_usability_gate(top1_differences, minade6_differences):
    groups = {'top1_vs_cv': paired_bootstrap(top1_differences),
              'minade6_vs_k6': paired_bootstrap(minade6_differences)}
    for g in groups.values():
        g['passed'] = bool(g['computable'] and g['mean_mm'] < 0 and g['upper_mm'] < 0)
    return {'passed': all(g['passed'] for g in groups.values()), 'comparisons': groups}


def score(eval_list, h5_records, authority_windows, model_outputs):
    for i, row in enumerate(eval_list):
        for field in LIST_FIELDS:
            if field not in row or row[field] is None or str(row[field]) == '':
                raise ValueError(f'evaluation list row {i}, {row.get("recording_id")}: missing {field}')
    cov, counter = coverage(eval_list, h5_records), RP.Counter()
    windows, excluded = [], []
    for row in eval_list:
        ident = identity(row)
        base = {'identity': list(ident), 'recording_id': ident[0],
                'vehicle_id': str(row['vehicle_id']), 'date': str(row['date'])}
        if ident not in h5_records:
            continue  # Coverage gap retained in cov; the registered list is unchanged.
        rec = h5_records[ident]
        for field in ('history_xy', 'history_valid', 'center_gt_trajs', 'center_gt_trajs_mask'):
            if field not in rec:
                raise ScoringStopped(ident, field, 'missing record field', cov)
        for field, mapping in (('authority_windows', authority_windows), ('model_outputs', model_outputs)):
            if ident not in mapping:
                raise ScoringStopped(ident, field, 'missing anchor identity', cov)
        mask = authority_mask(authority_windows[ident], ident)
        check = mask_check(mask, rec['center_gt_trajs_mask'], str(ident))
        if not check['equal']:
            raise ScoringStopped(ident, 'center_gt_trajs_mask[:30]', f'mask mismatch: {check}', cov)
        if not np.all(mask):
            raise ScoringStopped(ident, 'future_scoring_mask', '30 frames not all valid; data/mapping anomaly', cov)
        gt, out = rec['center_gt_trajs'], model_outputs[ident]
        for field in ('trajectories', 'probabilities'):
            if field not in out:
                raise ScoringStopped(ident, field, 'missing model output field', cov)
        model = multimodal_metrics(out['trajectories'], out['probabilities'], gt, mask, str(ident))
        ref = RP.references(rec['history_xy'], rec['history_valid'], str(ident))
        counter.add(ref)
        w = {**base, 'model_top1_ade': model['top1_ade'], 'model_min_ade6': model['min_ade'],
             'model_fde': model['fde_top1_last_valid'], 'reference_available': ref['available']}
        if not ref['available']:
            excluded.append({**base, 'reason': ref['reason']})
        else:
            k6 = multimodal_metrics(ref['k6'], ref['k6_probabilities'], gt, mask, str(ident))
            cv_ade = ade(ref['cv'], gt, mask)
            w.update({'cv_ade': cv_ade, 'cv_fde': fde_last_valid(ref['cv'], gt, mask),
                      'k6_min_ade6': k6['min_ade'], 'd_top1_vs_cv': model['top1_ade'] - cv_ade,
                      'd_minade6_vs_k6': model['min_ade'] - k6['min_ade'],
                      'reference_lag_frames': ref['lag_frames'], 'reference_zero_speed': ref['zero_speed']})
        windows.append(w)
    paired = [w for w in windows if w['reference_available']]
    aggregates = {}
    for field in ('d_top1_vs_cv', 'd_minade6_vs_k6', 'model_top1_ade', 'cv_ade', 'model_min_ade6', 'k6_min_ade6'):
        aggregates[field] = aggregate(paired, field) if paired else None
    for field in ('model_top1_ade', 'model_min_ade6', 'model_fde'):
        aggregates[field + '_all_scored'] = aggregate(windows, field) if windows else None
    differences = []
    for model_field, ref_field in (('model_top1_ade', 'cv_ade'), ('model_min_ade6', 'k6_min_ade6')):
        md = aggregates[model_field]['days'] if paired else {}
        rd = aggregates[ref_field]['days'] if paired else {}
        differences.append([md[day] - rd[day] for day in md])
    return {'version': VERSION, 'units': 'mm', 'coverage': cov, 'windows': windows, 'aggregate': aggregates,
            'mask_checks': {'checked': len(windows), 'all_equal': True},
            'reference_counts': counter.counts, 'reference_lags': counter.lags,
            'paired_subset': {'windows': len(paired), 'excluded': len(excluded), 'excluded_rows': excluded,
                              'excluded_recordings': sorted({e['recording_id'] for e in excluded}),
                              'excluded_vehicle_days': sorted({(e['vehicle_id'], e['date']) for e in excluded})},
            'minimum_usability_gate': minimum_usability_gate(*differences)}
