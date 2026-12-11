#!/usr/bin/env python3
"""Minimum-usability references of protocol §3.3 item 3: constant velocity (CV) and the simple 6-mode reference
(K=6), as defined in INTERFACE_ALIGNMENT_v0_79_1_DRAFT.md §4 (SHA cdf34063...).  DRAFT_NOT_FROZEN: implementation
draft for review; no model, no GPU, no real H5.

Units: positions in metres, frame spacing DT = 0.1 s (10 Hz; past_len 21 = 2.1 s and future_len 60 = 6 s in the
UniTraj config comments).  History arrays cover the 21 history frames with the anchor t0 at index 20; scoring frames
are k = 1..30 (t = k * DT after the anchor).  Coordinates may be in any frame (e.g. the H5 centre frame) as long as
the ground truth is in the same frame.

CV (v0.79.1 §4):
  p0 = p(t0).  v0 from the nearest pair of consecutive valid frames (t_j - DT, t_j), t_j <= t0, searched from the
  anchor backwards (the anchor pair (t0 - DT, t0) when both are valid); t0 - t_j is registered (lag).  No such pair
  -> reference unavailable for this window: it is removed from the model-reference common comparison set and counted.
  Prediction p(t0 + k DT) = p0 + v0 * k DT.
  Not defined by §4: an invalid anchor frame (p0 undefined).  Here: unavailable with reason 'anchor_invalid', counted
  separately (待裁定).
K=6 (v0.79.1 §4): s0 = |v0|, psi0 = atan2(v0y, v0x).  Mode 1 = CV.  Modes 2-5: omega in (+0.1, -0.1, +0.3, -0.3)
  rad/s, constant speed, closed-form x = x0 + (s0/w)[sin(psi0 + w t) - sin psi0], y = y0 - (s0/w)[cos(psi0 + w t) -
  cos psi0].  Mode 6: straight deceleration a = -2 m/s^2, d(t) = s0 t + a t^2 / 2 for t <= s0/2, then d = s0^2/4,
  p = p0 + d (cos psi0, sin psi0).  s0 = 0: psi0 undefined, all six modes equal p0, counted separately.  Uniform
  mode probabilities."""
import math

import numpy as np

DT = 0.1
ANCHOR_INDEX = 20
HISTORY_FRAMES = 21
SCORING_FRAMES = 30
OMEGAS = (0.1, -0.1, 0.3, -0.3)
DECEL = -2.0
NUM_MODES = 6
VERSION = 'cl80-reference-predictors-draft-1'


def _history(positions, valid):
    p = np.asarray(positions, dtype=np.float64)
    v = np.asarray(valid).astype(bool)
    if p.shape != (HISTORY_FRAMES, 2) or v.shape != (HISTORY_FRAMES,):
        raise ValueError('history must be (21, 2) positions and (21,) validity, anchor at index 20')
    if not np.all(np.isfinite(p[v])):
        raise ValueError('non-finite position on a valid history frame')
    return p, v


def cv_state(positions, valid):
    """p0, v0 and the registered pair; or unavailable with a reason."""
    p, v = _history(positions, valid)
    if not v[ANCHOR_INDEX]:
        return {'available': False, 'reason': 'anchor_invalid'}
    for j in range(ANCHOR_INDEX, 0, -1):
        if v[j] and v[j - 1]:
            v0 = (p[j] - p[j - 1]) / DT
            lag = ANCHOR_INDEX - j
            return {'available': True, 'p0': p[ANCHOR_INDEX].copy(), 'v0': v0, 'pair_frames': (j - 1, j),
                    'lag_frames': lag, 'lag_seconds': round(lag * DT, 10), 'reason': None}
    return {'available': False, 'reason': 'no_consecutive_valid_pair'}


def scoring_times():
    return DT * np.arange(1, SCORING_FRAMES + 1, dtype=np.float64)


def predict_cv(state):
    t = scoring_times()[:, None]
    return state['p0'][None, :] + state['v0'][None, :] * t


def _arc(p0, s0, psi0, omega, t):
    x = p0[0] + (s0 / omega) * (np.sin(psi0 + omega * t) - math.sin(psi0))
    y = p0[1] - (s0 / omega) * (np.cos(psi0 + omega * t) - math.cos(psi0))
    return np.stack([x, y], axis=1)


def decel_distance(s0, t):
    t = np.asarray(t, dtype=np.float64)
    stop = s0 / (-DECEL)
    return np.where(t <= stop, s0 * t + 0.5 * DECEL * t * t, s0 * s0 / (2.0 * -DECEL))


def predict_k6(state):
    """(6, 30, 2) trajectories, uniform probabilities, and the zero-speed flag."""
    p0, v0 = state['p0'], state['v0']
    t = scoring_times()
    s0 = float(math.hypot(v0[0], v0[1]))
    if s0 == 0.0:
        return {'trajectories': np.repeat(p0[None, None, :], NUM_MODES * SCORING_FRAMES, axis=0).reshape(NUM_MODES, SCORING_FRAMES, 2),
                'probabilities': np.full(NUM_MODES, 1.0 / NUM_MODES), 's0': 0.0, 'psi0': None, 'zero_speed': True}
    psi0 = math.atan2(v0[1], v0[0])
    modes = [predict_cv(state)]
    modes += [_arc(p0, s0, psi0, w, t) for w in OMEGAS]
    d = decel_distance(s0, t)
    modes.append(np.stack([p0[0] + d * math.cos(psi0), p0[1] + d * math.sin(psi0)], axis=1))
    return {'trajectories': np.stack(modes), 'probabilities': np.full(NUM_MODES, 1.0 / NUM_MODES), 's0': s0,
            'psi0': psi0, 'zero_speed': False}


def references(positions, valid):
    """Both references for one window, or unavailable (counted by the caller; never silently dropped)."""
    st = cv_state(positions, valid)
    if not st['available']:
        return {'available': False, 'reason': st['reason']}
    k6 = predict_k6(st)
    return {'available': True, 'cv': predict_cv(st), 'k6': k6['trajectories'], 'k6_probabilities': k6['probabilities'],
            'zero_speed': k6['zero_speed'], 's0': k6['s0'], 'lag_frames': st['lag_frames'],
            'lag_seconds': st['lag_seconds'], 'pair_frames': st['pair_frames']}


class Counter:
    """Per-run counts the report must carry: unavailable by reason, zero speed, non-zero lag."""

    def __init__(self):
        self.counts = {'windows': 0, 'available': 0, 'unavailable_no_consecutive_valid_pair': 0,
                       'unavailable_anchor_invalid': 0, 'zero_speed': 0, 'lag_nonzero': 0}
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
