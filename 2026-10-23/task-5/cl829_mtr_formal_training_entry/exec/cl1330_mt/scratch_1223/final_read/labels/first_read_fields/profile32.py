"""MTR WOMD (241), CL1334 supplement 02. CANDIDATE, not installed, issues nothing.
Item 12b, evaluation side only: the signed error along the direction of travel (x of the target agent's frame) at
1, 2 and 3 s, scenes equal, for three predictions:
  mean64  the mean trajectory: coordinates averaged with the stored softmax of all 64 paths, then the error
          (plan v2 line 293: no renormalisation, no truncation to the retained six)
  top1    the most probable of all 64
  CV      constant velocity, as the reader's usability gate receives it
Cells: all; the three speed tiers P3; P3 by three tiers of initial acceleration a0 (fit29 cl247_core, unchanged).
Mean with a 95% band over the shared scene draws; median as a point; four or fewer windows: the count only.
The training side needs its own permission and is not done. Errors stay in memory; only the cells are returned.
"""
from pathlib import Path

import numpy as np

from fit29 import cl240_core, cl247_core
from projection32 import C, PS, draws, need, writers

LABELS, TIMES = ('mean64', 'top1', 'CV'), (9, 19, 29)
CELLS = ('all',) + tuple('p%d' % i for i in range(3)) + tuple('p%da%d' % (i, k) for i in range(3) for k in range(3))
NAMES = tuple('%s_%d_%s' % (label, t + 1, cell) for label in LABELS for t in TIMES for cell in CELLS)


def window(a, y, cv, history, speed):
    """a: the decoded window, S0 first. Returns speed tier, a0 tier and three errors at three times, metres."""
    xy, seen = history['s0_obj_trajs'][0, :, :2], history['s0_obj_trajs_mask'][0]
    t = list(TIMES)
    x = np.stack([a.p[0] @ a.q[0][:, t, 0], a.Y[0][t, 0], np.full(3, np.nan) if cv is None else np.asarray(cv)[t, 0]])
    need(np.isfinite(x[:2]).all() and np.isfinite(y).all(), 'non-finite coordinate')
    return (cl240_core.speed_tier(speed), cl247_core.a0_tier(cl247_core.a0_est(xy[:, 0], seen)),
            x - np.asarray(y)[t, 0])


class Held:
    """The errors of the label stream, in memory. A fault ends only the collection."""

    def __init__(self):
        self.rows, self.failure = [], None

    def add(self, *args):
        if self.failure is None:
            try:
                self.rows.append(window(*args))
            except Exception as e:
                self.rows, self.failure = [], PS.category_of(e)


def seed(number, n, held, M):
    doc = dict(analysis='item_12b_evaluation', status='failed', failure=None, seed=number, unit='m',
               sign='prediction minus truth, x forward', training='not done: needs its own permission')
    try:
        doc['adapter_sha256'] = C.sha256_file(Path(__file__))
        if held.failure is not None:
            return dict(doc, failure=dict(stage='stream', category=held.failure))
        need(len(held.rows) == n == M.shape[1], 'one row per window')
        speed, a0 = (np.array([r[j] for r in held.rows]) for j in (0, 1))
        error = np.stack([r[2] for r in held.rows])
        inside = dict([('all', np.ones(n, bool))] + [('p%d' % i, speed == i) for i in range(3)]
                      + [('p%da%d' % (i, k), (speed == i) & (a0 == k)) for i in range(3) for k in range(3)])
        X = np.column_stack([np.where(inside[c], error[:, i, j], np.nan)
                             for i in range(3) for j in range(3) for c in CELLS])
        S, N = draws.Draws(M).sums(X, len(M))
        with np.errstate(divide='ignore', invalid='ignore'):
            D = S / N
        cells = {}
        for name, x, dist in zip(NAMES, X.T, D.T):
            x = x[np.isfinite(x)]
            cells[name] = dict(n=len(x))
            if len(x) > C.SUPPRESS_AT:
                band, undefined = draws.strict_band(dist, 'A95')
                cells[name].update(mean_m=float(x.mean()), median_m=float(np.median(x)), A95=band, undefined=undefined)
        doc.update(status='complete', cells=cells, windows=n, a0_missing=int((a0 < 0).sum()),
                   CV_missing=int(np.isnan(error[:, 2, 0]).sum()))
    except Exception as e:
        doc['failure'] = dict(stage='compute', category=PS.category_of(e))
    return writers._clean(doc)


def together(docs):
    return dict(analysis='item_12b_evaluation', seeds={str(s): docs.get(s) for s in C.SEEDS})
