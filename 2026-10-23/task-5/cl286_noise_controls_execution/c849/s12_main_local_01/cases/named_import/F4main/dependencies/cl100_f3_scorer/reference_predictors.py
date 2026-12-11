#!/usr/bin/env python3
"""CL v1.01 references, adapted from cl80: centre-t0 coordinates in metres.

Use the target's obj_trajs[..., :2] and obj_trajs_mask history, selected with
track_index_to_predict, in the SAME frame as center_gt_trajs/model output.
Anchor index 20; predictions cover +0.1..+3.0 s. See REPORT_CL_v1_01.md.
"""
import math

import numpy as np

DT = 0.1
ANCHOR_INDEX = 20
HISTORY_FRAMES = 21
SCORING_FRAMES = 30
OMEGAS = (0.1, -0.1, 0.3, -0.3)
DECEL = -2.0
NUM_MODES = 6
VERSION = 'cl101-reference-predictors-1'


def cv_state(positions, valid, label='history'):
    """Latest consecutive valid velocity pair, retaining the anchor position."""
    p = np.asarray(positions, dtype=np.float64)
    v = np.asarray(valid)
    if p.shape != (21, 2) or v.shape != (21,):
        raise ValueError(f'{label}: history_xy/history_valid must have shapes (21,2)/(21,)')
    if not np.all(np.isin(v, [0, 1])):
        raise ValueError(f'{label}: history_valid must be binary')
    v = v.astype(bool)
    if not v[20]:
        raise ValueError(f'{label}: history_valid[20] invalid; data/mapping anomaly')
    if not np.all(np.isfinite(p[v])):
        raise ValueError(f'{label}: history_xy non-finite on valid frames')
    for j in range(20, 0, -1):
        if v[j] and v[j - 1]:
            lag = 20 - j
            return {'available': True, 'p0': p[20].copy(), 'v0': (p[j] - p[j - 1]) / DT,
                    'pair_frames': (j - 1, j), 'lag_frames': lag,
                    'lag_seconds': round(lag * DT, 10), 'reason': None}
    return {'available': False, 'reason': 'no_consecutive_valid_pair'}


def scoring_times():
    return DT * np.arange(1, SCORING_FRAMES + 1, dtype=np.float64)


def predict_cv(state):
    return state['p0'][None, :] + state['v0'][None, :] * scoring_times()[:, None]


def _arc(p0, s0, psi0, omega, t):
    x = p0[0] + (s0 / omega) * (np.sin(psi0 + omega * t) - math.sin(psi0))
    y = p0[1] - (s0 / omega) * (np.cos(psi0 + omega * t) - math.cos(psi0))
    return np.stack([x, y], axis=1)


def decel_distance(s0, t):
    t = np.minimum(np.asarray(t, dtype=np.float64), s0 / -DECEL)
    return s0 * t + 0.5 * DECEL * t * t


def predict_k6(state):
    p0, v0 = state['p0'], state['v0']
    s0 = float(math.hypot(*v0))
    probabilities = np.full(NUM_MODES, 1.0 / NUM_MODES)
    if s0 == 0.0:
        return {'trajectories': np.tile(p0, (6, 30, 1)), 'probabilities': probabilities,
                's0': 0.0, 'psi0': None, 'zero_speed': True}
    psi0, t = math.atan2(v0[1], v0[0]), scoring_times()
    modes = [predict_cv(state)] + [_arc(p0, s0, psi0, w, t) for w in OMEGAS]
    d = decel_distance(s0, t)
    modes.append(p0 + d[:, None] * np.array([math.cos(psi0), math.sin(psi0)]))
    return {'trajectories': np.stack(modes), 'probabilities': probabilities,
            's0': s0, 'psi0': psi0, 'zero_speed': False}


def references(positions, valid, label='history'):
    st = cv_state(positions, valid, label)
    if not st['available']:
        return st
    k6 = predict_k6(st)
    return {'available': True, 'cv': predict_cv(st), 'k6': k6['trajectories'],
            'k6_probabilities': k6['probabilities'], 'zero_speed': k6['zero_speed'],
            's0': k6['s0'], 'lag_frames': st['lag_frames'],
            'lag_seconds': st['lag_seconds'], 'pair_frames': st['pair_frames']}


class Counter:
    """Per-run reference availability, zero-speed count and fallback lags."""
    def __init__(self):
        self.counts = {'windows': 0, 'available': 0, 'unavailable_no_consecutive_valid_pair': 0,
                       'zero_speed': 0, 'lag_nonzero': 0}
        self.lags = {}

    def add(self, ref):
        self.counts['windows'] += 1
        if not ref['available']:
            self.counts['unavailable_' + ref['reason']] += 1
            return
        self.counts['available'] += 1
        self.counts['zero_speed'] += int(ref['zero_speed'])
        if ref['lag_frames']:
            self.counts['lag_nonzero'] += 1
            self.lags[ref['lag_frames']] = self.lags.get(ref['lag_frames'], 0) + 1
