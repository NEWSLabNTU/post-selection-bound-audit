#!/usr/bin/env python3
"""Ego scorer for +0.1..+3.0 s (protocol §2.3.3, §3.3 item 3), interface of INTERFACE_ALIGNMENT_v0_79_1_DRAFT.md §5
(SHA cdf34063...).  DRAFT_NOT_FROZEN: implementation draft; no model, no GPU, no real H5 (tests use small fixtures).

Input
  * the registered evaluation target list, one row per anchor identity (recording_id, actual_anchor_timestamp_us,
    model_timestamps_sha256) plus vehicle_day for the protocol aggregation; the list is never shortened;
  * H5 records keyed by that identity (one per identity; fields: center_gt_trajs (>=30, >=2), center_gt_trajs_mask
    (>=30), history_xy (21, 2), history_valid (21,) in the same coordinate frame).  The mapping from real H5 fields
    to these inputs is NOT implemented here (no real H5 is read);
  * the authoritative 30-frame mask per identity, taken from A's ego_evaluation_eligibility (eligibility_v1_0_1.py
    L217-L253, 'future_scoring_mask');
  * model outputs per identity: trajectories (6, >=30, 2) and probabilities (6,).
Rules
  * coverage: every listed identity is reported as having an H5 record or not; a missing record is a coverage gap,
    never silently dropped, and it does not change the list;
  * mask: authoritative mask vs the first 30 frames of center_gt_trajs_mask; any difference -> report and STOP (no
    intersection, no fallback to H5);
  * metrics on the authoritative valid frames: Top-1 ADE (highest probability mode; ties -> smallest mode index),
    minADE@6 (minimum over the six modes of the ADE on the same frames), FDE at the last valid frame (Top-1 mode);
  * model and references compared on the same target and the same valid frames; paired comparison only on the subset
    where the reference is available, with the excluded count and the recordings / days involved;
  * aggregation (protocol L227-L229): window differences averaged within the recording -> recording means of the same
    vehicle-day averaged -> vehicle-days weighted equally.
The paired vehicle-day bootstrap of the minimum-usability gate is to reuse stat_inference.py's day-level procedure;
day_rows() prepares its input; the bootstrap itself is not run here."""
import math

import numpy as np

import reference_predictors as RP

SCORING_FRAMES = 30
LIST_FIELDS = ('recording_id', 'actual_anchor_timestamp_us', 'model_timestamps_sha256', 'vehicle_day')
VERSION = 'cl80-ego-scorer-draft-1'


class ScoringStopped(Exception):
    def __init__(self, report):
        super().__init__(report.get('stop_reason'))
        self.report = report


def identity(row):
    return (str(row['recording_id']), int(row['actual_anchor_timestamp_us']), str(row['model_timestamps_sha256']))


def authority_mask(eligibility_result):
    """30-frame scoring authority from eligibility_v1_0_1.ego_evaluation_eligibility(...)."""
    mask = [int(x) for x in eligibility_result['future_scoring_mask']]
    if len(mask) != SCORING_FRAMES:
        raise ValueError('authoritative mask must have 30 frames')
    return mask


def mask_check(authority, h5_mask):
    h5_30 = [int(bool(x)) for x in np.asarray(h5_mask).reshape(-1)[:SCORING_FRAMES]]
    diff = [i for i in range(SCORING_FRAMES) if int(authority[i]) != h5_30[i]]
    return {'equal': not diff, 'differing_frames': diff, 'authority': list(authority), 'h5_first_30': h5_30}


def _valid_index(mask):
    idx = np.flatnonzero(np.asarray(mask, dtype=bool)[:SCORING_FRAMES])
    if idx.size == 0:
        raise ValueError('no valid scoring frame (an eligible ego has at least one)')
    return idx


def ade(traj, gt, mask):
    idx = _valid_index(mask)
    d = np.linalg.norm(np.asarray(traj, dtype=np.float64)[idx, :2] - np.asarray(gt, dtype=np.float64)[idx, :2], axis=1)
    return math.fsum(d.tolist()) / len(idx)


def fde_last_valid(traj, gt, mask):
    i = int(_valid_index(mask)[-1])
    return float(np.linalg.norm(np.asarray(traj, dtype=np.float64)[i, :2] - np.asarray(gt, dtype=np.float64)[i, :2]))


def top1_index(probabilities):
    p = np.asarray(probabilities, dtype=np.float64)
    if not np.all(np.isfinite(p)):
        raise ValueError('non-finite mode probability')
    return int(np.flatnonzero(p == p.max())[0])  # ties -> smallest mode index


def multimodal_metrics(trajectories, probabilities, gt, mask):
    t = np.asarray(trajectories, dtype=np.float64)[:, :SCORING_FRAMES, :2]
    g = np.asarray(gt, dtype=np.float64)[:SCORING_FRAMES, :2]
    k = top1_index(probabilities)
    per_mode = [ade(t[m], g, mask) for m in range(t.shape[0])]
    return {'top1_mode': k, 'top1_ade': per_mode[k], 'min_ade': min(per_mode), 'fde_top1_last_valid': fde_last_valid(t[k], g, mask),
            'per_mode_ade': per_mode, 'modes': t.shape[0]}


def coverage(eval_list, h5_records):
    listed = [identity(r) for r in eval_list]
    if len(set(listed)) != len(listed):
        raise ValueError('duplicate identity in the evaluation list')
    rows = [{'identity': list(i), 'h5_record': i in h5_records} for i in listed]
    return {'listed': len(listed), 'with_record': sum(r['h5_record'] for r in rows),
            'coverage_gaps': [r['identity'] for r in rows if not r['h5_record']],
            'records_not_on_list': sorted([list(i) for i in set(h5_records) - set(listed)]), 'rows': rows}


def score(eval_list, h5_records, authority_masks, model_outputs):
    """Returns the full report; raises ScoringStopped on the first mask mismatch (report attached)."""
    for row in eval_list:
        missing = [f for f in LIST_FIELDS if f not in row]
        if missing:
            raise ValueError('evaluation list row lacks %s' % missing)
    cov = coverage(eval_list, h5_records)
    counter = RP.Counter()
    windows, excluded, mask_checks = [], [], []
    for row in eval_list:
        ident = identity(row)
        base = {'identity': list(ident), 'recording_id': ident[0], 'vehicle_day': str(row['vehicle_day'])}
        rec = h5_records.get(ident)
        if rec is None:
            continue  # reported in coverage; not scored, not removed from the list
        chk = mask_check(authority_masks[ident], rec['center_gt_trajs_mask'])
        mask_checks.append({**base, 'equal': chk['equal']})
        if not chk['equal']:
            raise ScoringStopped({'stop_reason': 'authoritative mask differs from H5 center_gt_trajs_mask[:30]',
                                  'identity': list(ident), 'check': chk, 'coverage': cov})
        mask = authority_masks[ident]
        gt = rec['center_gt_trajs']
        out = model_outputs[ident]
        model = multimodal_metrics(out['trajectories'], out['probabilities'], gt, mask)
        ref = RP.references(rec['history_xy'], rec['history_valid'])
        counter.add(ref)
        w = {**base, 'model_top1_ade': model['top1_ade'], 'model_min_ade6': model['min_ade'],
             'model_fde': model['fde_top1_last_valid'], 'reference_available': ref['available']}
        if not ref['available']:
            excluded.append({**base, 'reason': ref['reason']})
        else:
            cv_ade = ade(ref['cv'], gt, mask)
            k6 = multimodal_metrics(ref['k6'], ref['k6_probabilities'], gt, mask)
            w.update({'cv_ade': cv_ade, 'cv_fde': fde_last_valid(ref['cv'], gt, mask), 'k6_min_ade6': k6['min_ade'],
                      'k6_top1_mode': k6['top1_mode'], 'd_top1_vs_cv': model['top1_ade'] - cv_ade,
                      'd_minade6_vs_k6': model['min_ade'] - k6['min_ade'], 'reference_lag_frames': ref['lag_frames'],
                      'reference_zero_speed': ref['zero_speed']})
        windows.append(w)
    paired = [w for w in windows if w['reference_available']]
    report = {'version': VERSION, 'coverage': cov, 'mask_checks': {'checked': len(mask_checks), 'all_equal': True},
              'reference_counts': counter.counts, 'reference_lags': counter.lags,
              'paired_subset': {'windows': len(paired), 'excluded': len(excluded), 'excluded_rows': excluded,
                                'excluded_recordings': sorted({e['recording_id'] for e in excluded}),
                                'excluded_vehicle_days': sorted({e['vehicle_day'] for e in excluded}),
                                'statement': 'paired comparison applies only to the reference-available subset'},
              'aggregate': {}, 'windows': windows}
    for field in ('d_top1_vs_cv', 'd_minade6_vs_k6', 'model_top1_ade', 'cv_ade', 'model_min_ade6', 'k6_min_ade6'):
        report['aggregate'][field] = aggregate(paired, field) if paired else None
    report['aggregate']['model_top1_ade_all_scored'] = aggregate(windows, 'model_top1_ade') if windows else None
    return report


def _mean(values):
    values = list(values)
    if not values:
        raise ValueError('empty group')
    return math.fsum(values) / len(values)


def aggregate(rows, field):
    """Protocol L227-L229: window values -> mean within recording -> mean of the recording means of the same
    vehicle-day -> vehicle-days equally weighted.  Also reports the pooled window mean and the recording-equal mean
    for contrast only (not used for any decision)."""
    by_rec = {}
    for r in rows:
        v = float(r[field])
        if not math.isfinite(v):
            raise ValueError('non-finite %s' % field)
        by_rec.setdefault((r['vehicle_day'], r['recording_id']), []).append(v)
    rec_mean = {k: _mean(v) for k, v in by_rec.items()}
    by_day = {}
    for (day, _), m in rec_mean.items():
        by_day.setdefault(day, []).append(m)
    day_mean = {d: _mean(v) for d, v in by_day.items()}
    return {'total': _mean(day_mean.values()), 'days': dict(sorted(day_mean.items())),
            'recordings': {'%s|%s' % k: v for k, v in sorted(rec_mean.items())},
            'n_windows': len(rows), 'n_recordings': len(rec_mean), 'n_days': len(day_mean),
            'contrast_pooled_window_mean': _mean(float(r[field]) for r in rows),
            'contrast_recording_equal_mean': _mean(rec_mean.values())}


def day_rows(rows, field):
    """Day-level paired values for the stat_inference.py day-level bootstrap (not run here)."""
    agg = aggregate(rows, field)
    return [{'vehicle_day': d, 'D': v} for d, v in agg['days'].items()]
