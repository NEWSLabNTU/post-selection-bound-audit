"""Three quantities per window that the registered fit used when it scored, for one more private record of a seed, F_decision. Owner's ruling of
2026-12-23 20:50, dispatch CL1341 section 2.
  projection      N6: the inner product of the predicted residual with the axis of the window's speed layer, with its sign, before the threshold.
                  Sum over the thirty frames of x and y, in m; the axis has a mean length of 1 per frame. N6 acts where its size is above the
                  threshold of the fold, which stands in the header with the rest of what each fold chose
  residual_N6_mm  the predicted residual of the ridge fit N6 chose in that fold (its alpha): mean over the frames of its length, mm
  residual_S_mm   the same of the ridge fit S chose. Its lambda, which scales the residual in the scores of S, stands in the header and is not applied
  replaceable, axis, fold   1 = there is an input to replace; 1 = the layer had training windows; the outer fold, 0 to 4. Where there is nothing
                  to replace the three quantities do not exist and stand as 0
The values come through cl298_core.score_ext's own port _debug, which hands out references and changes no computation, at the moment the fit
returns; they are never worked out from a gain. A fault here is kept as a word: the fit, the other records and the process go on without it.
The record is private, is no part of the joint step and is never exported: with the axes it says something about the truth of the training folds."""
from contextlib import contextmanager

import numpy as np

import fields31
import projection39
from fit29 import cl298_core
from fit29.cl248_core import gate_score
from fit29.native import need

ARRAYS = ('projection', 'residual_N6_mm', 'residual_S_mm', 'replaceable', 'axis', 'fold')
UNIT = 'projection: m, summed over the thirty frames, before the threshold; residuals: mean length per frame, mm; 0 where replaceable is 0'


def taken(port, fit, dev):
    """The arrays, from the objects the fit scored with. What N6 decided on must be the size of the projection given here."""
    out = {k: np.zeros(dev.n) for k in ARRAYS}
    out['fold'][:], out['replaceable'][:] = dev.fold, dev.repl
    for a in range(5):
        x, six, s = port['n6'][a], *(fit.per_fold[k][a]['chosen'] for k in ('N6|F0', 'S|F0'))
        where, at = x['te'], x['pte']
        f = port['fields']('N6', a, six['alpha'])
        inner, axis = f['ip'][at], f['has'][at]
        need(x['ch']['tau'] == six['tau'] and np.array_equal(where, np.flatnonzero(dev.repl & (dev.fold == a))))
        need(np.array_equal(x['sc'], np.where(axis & (inner != 0), np.abs(inner), np.nan), equal_nan=True))
        out['projection'][where], out['axis'][where] = inner, axis
        out['residual_N6_mm'][where] = gate_score(port['BASEB'][six['alpha']][a][where])
        out['residual_S_mm'][where] = gate_score(port['BASEB'][s['alpha']][a][where])
    return out


@contextmanager
def watch():
    """While it is open, the fit is called with its reference port. box: the arrays, or the word for what went wrong."""
    box, right = {}, cl298_core.score_ext

    def with_port(dev, *a, **k):
        port = {}
        fit = right(dev, *a, _debug=port, **k)
        try:
            box.update(taken(port, fit, dev))
        except Exception as e:
            box['fault'] = type(e).__name__
        return fit
    cl298_core.score_ext = with_port
    try:
        yield box
    finally:
        cl298_core.score_ext = right


def record(out, z, box):
    """(header, arrays). An exception here is one record that is not there, nothing else."""
    head = dict(source=out.receipts['F'], index=out.index, gate=fields31.gate(out.product.gate))
    if not out.product.gate['pass']:
        return head, {}
    need(set(box) == set(ARRAYS))                        # 'fault' stands in it where they could not be taken
    can, axis, p = box['replaceable'] == 1, box['axis'] == 1, box['projection']
    pick = {'N6': ('outer_fold', 'alpha', 'p', 'tau'), 'S': ('outer_fold', 'alpha', 'lam', 'tau')}
    head.update(unit=UNIT, order_sha256=projection39.C.ids_digest([k for k, *_ in z.fixed_menu]),
                chosen={arm: [{k: fields31.plain(dict(x['chosen'], outer_fold=x['outer_fold'])[k]) for k in keys} for x in z.fit.per_fold[arm + '|F0']] for arm, keys in pick.items()},
                counts=dict(replaceable=int(can.sum()), without_axis=int((can & ~axis).sum()), projection_zero=int((axis & (p == 0)).sum()),
                            not_scored_by_N6=int(z.fit.checks['N_forced_not_acting_outer_windows']['N6|F0'])))
    return head, box
