"""MTR WOMD (241), CL1334 supplement 02 and reply 03. CANDIDATE, not installed, issues nothing. Supersedes
profile33.py (kept; only the module it takes its helpers from has another name). Item 12b, evaluation side only: the signed error along the direction of travel (x of the target
agent's frame) at 1, 2 and 3 s, scenes equal, for three predictions:
  mean64  the mean trajectory: coordinates averaged with the stored softmax of all 64 paths, then the error
          (plan v2 line 293: no renormalisation, no truncation to the retained six)
  top1    the most probable of all 64
  CV      constant velocity as item 12b registers it, cl247_core.cv_pred: the last two valid frames. The usability gate
          uses another program (the latest consecutive pair); they differ when frame 19 is missing. profile32 took the
          gate's.
Cells: all; the three speed tiers P3; P3 by three tiers of initial acceleration a0 (fit29 cl247_core, unchanged).
Mean with a 95% band over the shared scene draws; median as a point; four or fewer windows: the count only.
Arm C (reply 03): the same program on C's own trajectories, with the windows, tiers and CV of F, and the difference
C minus F per window through the same cells. Nothing of F depends on it.
The training side needs its own permission and is not done. Errors stay in memory; only the cells are returned.
"""
from pathlib import Path

import numpy as np

from fit29 import cl240_core, cl247_core
from projection39 import C, PS, draws, need, writers

LABELS, TIMES = ('mean64', 'top1', 'CV'), (9, 19, 29)
CELLS = ('all',) + tuple('p%d' % i for i in range(3)) + tuple('p%da%d' % (i, k) for i in range(3) for k in range(3))
NAMES = tuple('%s_%d_%s' % (label, t + 1, cell) for label in LABELS for t in TIMES for cell in CELLS)
ITEM = 'item_12b_evaluation'
ADAPTER = C.sha256_file(Path(__file__))                            # on import, so before any label


def errors(a, y):
    """a: the decoded window, S0 first. Two predictions by three times, metres."""
    t = list(TIMES)
    x = np.stack([a.p[0] @ a.q[0][:, t, 0], a.Y[0][t, 0]]) - np.asarray(y)[t, 0]
    need(np.isfinite(x).all(), 'non-finite coordinate')
    return x


def window(a, y, history, speed):
    """Speed tier, a0 tier and three errors at three times, metres."""
    xy, seen = history['s0_obj_trajs'][0, :, :2], history['s0_obj_trajs_mask'][0]
    cv = cl247_core.cv_pred(xy, seen)
    cv = np.full(3, np.nan) if cv is None else (np.asarray(cv) - y)[list(TIMES), 0]
    return (cl240_core.speed_tier(speed), cl247_core.a0_tier(cl247_core.a0_est(xy[:, 0], seen)),
            np.vstack([errors(a, y), cv]))


def again(a, y, row):
    """Arm C: its own trajectories; tiers and constant velocity as F has them."""
    return row[0], row[1], np.vstack([errors(a, y), row[2][2]])


class Held:
    """The errors of one pass of a stream, in memory. A fault ends only the collection."""

    def __init__(self, make):
        self.make, self.rows, self.failure = make, [], None

    def add(self, *args):
        if self.failure is None:
            try:
                self.rows.append(self.make(*args))
            except Exception as e:
                self.rows, self.failure = [], PS.category_of(e)


def cells(rows, M, names=NAMES):
    speed, a0 = (np.array([r[j] for r in rows]) for j in (0, 1))
    error, n = np.stack([r[2] for r in rows]), len(rows)
    inside = dict([('all', np.ones(n, bool))] + [('p%d' % i, speed == i) for i in range(3)]
                  + [('p%da%d' % (i, k), (speed == i) & (a0 == k)) for i in range(3) for k in range(3)])
    X = np.column_stack([np.where(inside[c], error[:, i, j], np.nan)
                         for i in range(error.shape[1]) for j in range(3) for c in CELLS])
    S, N = draws.Draws(M).sums(X, len(M))
    with np.errstate(divide='ignore', invalid='ignore'):
        D = S / N
    out = {}
    for name, x, dist in zip(names, X.T, D.T):
        x = x[np.isfinite(x)]
        out[name] = dict(n=len(x))
        if len(x) > C.SUPPRESS_AT:
            band, undefined = draws.strict_band(dist, 'A95')
            out[name].update(mean_m=float(x.mean()), median_m=float(np.median(x)), A95=band, undefined=undefined)
    return out


def seed(number, n, held, M, arm='F', formal=None):
    """formal: for arm C the F rows, whose tiers it uses; adds the cells of C minus F."""
    doc = dict(analysis=ITEM, arm=arm, status='failed', failure=None, seed=number, unit='m',
               sign='prediction minus truth, x forward', training='not done: needs its own permission',
               adapter_sha256=ADAPTER)
    try:
        if held.failure is not None:
            return dict(doc, failure=dict(stage='stream', category=held.failure))
        rows = held.rows
        need(len(rows) == n == M.shape[1], 'one row per window')
        doc.update(cells=cells(rows, M), windows=n, a0_missing=sum(r[1] < 0 for r in rows),
                   CV_missing=sum(bool(np.isnan(r[2][2, 0])) for r in rows))
        if formal is not None:
            need(len(formal) == n and all(r[:2] == f[:2] for r, f in zip(rows, formal)), 'tiers of F')
            k = 2 * len(TIMES) * len(CELLS)
            doc['C_minus_F'] = cells([(r[0], r[1], r[2][:2] - f[2][:2]) for r, f in zip(rows, formal)], M, NAMES[:k])
        doc['status'] = 'complete'
    except Exception as e:
        doc = {k: v for k, v in doc.items() if k not in ('cells', 'C_minus_F')}
        doc['failure'] = dict(stage='compute', category=PS.category_of(e))
    return writers._clean(doc)


def not_run(number, category, arm='C'):
    return dict(analysis=ITEM, arm=arm, status='failed', seed=number, failure=dict(stage='not run', category=category))


def together(docs, certificate, passers):
    """A seed whose usability gate failed keeps its cells, marked: archived, not interpreted (plan v2 line 299)."""
    def mark(s, d):
        return d if d is None else dict(d, gate='passed' if s in passers else 'failed: archived, not interpreted')
    return dict(analysis=ITEM, seeds={str(s): mark(s, docs.get(s)) for s in C.SEEDS},
                certificate={str(s): mark(s, certificate.get(s)) for s in C.SEEDS})
