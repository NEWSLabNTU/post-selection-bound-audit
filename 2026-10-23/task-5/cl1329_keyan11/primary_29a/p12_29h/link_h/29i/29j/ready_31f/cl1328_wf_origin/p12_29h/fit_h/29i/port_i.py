"""Original process only. Pure fit port for common_link.align and four.
The common generator owns the bank. No data lookup, target construction, or output.
"""
from dataclasses import dataclass
import numpy as np
from .. import choose_h as choose, kernels as k, prepare_h as prep
from ...wire29h import need


def immutable(x):
    need(type(x) is np.ndarray and x.shape == (30, 2) and x.dtype == np.float64
         and np.isfinite(x).all(), 'WF_PLANE')
    return np.frombuffer(x.tobytes(), dtype=np.float64).reshape(30, 2)


def grid(choice):
    lam = choice['lam']
    need(lam in k.LAM_GATED_B, 'WF_SCALE')
    return k.ALPHAS_B.index(choice['alpha']), int(round(10 * lam))


def _arm(r, f, i, params):
    cg, s, n6 = (f.arms[name] for name in ('CG', 'S', 'N6'))
    if not r.positions:
        need(s.j[i] == s.source[i] == s.position[i] == -1 and not s.act[i], 'WF_EMPTY')
        return None
    rg, cg10, rs, s10 = params
    ps = immutable(s.prior_mm[i])
    j = int(s.j[i])
    need(s.source[i] == i and 0 <= j < len(r.positions) and
         r.positions[j] == s.position[i] and s.actions[i] == r.actions[j] and
         np.array_equal(s.raw_mm[i], r.delta[j]), 'WF_POSITION')
    # Two arithmetic presentations. Never re-tune a gate or replace an argmax.
    # Keep original metre-derived mm score in f. common_link and entry_h require
    # the exact score of the *same action* under their mm expression.
    sc = np.hypot(*ps.T).mean() - np.hypot(*(ps-r.delta).transpose(2, 0, 1)).mean(1)
    need(np.isfinite(sc).all() and int(sc.argmax()) == j, 'WF_COMMON_WINNER')
    need(np.isfinite(s.score[i]) and s.act[i] == (s.score[i] > f.choices['S']['tau']),
         'WF_ORIGINAL_GATE')
    need(np.array_equal(s.move_mm[i], r.delta[j] if s.act[i] else np.zeros_like(ps)),
         'WF_EXECUTED')
    return dict(rg=rg, rs=rs, cg10=cg10, s10=s10, pg=immutable(cg.raw_mm[i]), ps=ps,
                cg=bool(cg.act[i]), nh=bool(n6.act[i]), n6=immutable(n6.move_mm[i]),
                score=float(sc[j]), pick=j, s_on=bool(s.act[i]), s=immutable(s.move_mm[i]))


def packet(p, f):
    """Map one existing fit block only, preserving the full row and target axes."""
    seed = p.seeds[f.tag]
    a = f.outer
    excluded = frozenset({a})
    params = grid(f.choices['CG']) + grid(f.choices['S'])
    rows = []
    for i, (key, pin, y) in enumerate(p.bank):
        r = seed.rows[i]
        need(r.key == key and r.fold == p.dev.fold[i] and not y.flags.writeable
             and (r.fold != a) == bool(f.keep[i]) and
             bool(p.train[excluded][i]) == (bool(r.positions) and r.fold != a), 'WF_SUPPORT')
        # Held rows have an exact native calibration available. For inner rows
        # use only the current double-exclusion residual, never the single-fold cal.
        cal = seed.cal_mm[i] if r.fold == a else y - f.u_mm[i]
        rows.append(dict(key=key, fold=r.fold, anchor=pin, target=y, cal=immutable(cal),
                         speed=int(p.strata[excluded][i]),
                         train={'F0': bool(p.train[excluded][i])},
                         utility={'F0': bool(f.keep[i])}, arms=_arm(r, f, i, params)))
    need(len(rows) == len(seed.rows) == p.dev.n, 'WF_FULL_AXIS')
    return f.tag, a, tuple(rows)


def packets(cell, bank):
    """Internal iterator. Original choices, scores, cuts and T/R remain with the live fold."""
    p = prep.prepare(cell, bank)
    for f in choose.iter_folds(p):
        yield packet(p, f), p, f


def fit(cell, bank):
    for block, _, _fold in packets(cell, bank):
        yield block


@dataclass(repr=False)
class AttachedFit:
    """Optional same-process bridge. During combiner(cell,outer), .current(outer)
    returns the original (prepared, fold) with T, R, Sdonor and raw gate evidence.
    No accumulation or external retention across calls.
    """
    _live = None
    _busy = False

    def __call__(self, cell, bank):
        need(not self._busy, 'WF_IN_FLIGHT')
        self._busy = True
        try:
            for block, p, f in packets(cell, bank):
                self._live = (p, f)
                yield block
                self._live = None
        finally:
            self._live = None
            self._busy = False

    def current(self, outer):
        need(self._live is not None, 'WF_NO_FOLD')
        p, f = self._live
        need((prep.TAGS.index(f.tag), f.outer) == (outer.seed, outer.a)
             and len(outer.windows) == len(p.bank)
             and all(w.key == key and w.target is target and w.anchor == pin
                     for w, (key, pin, target) in zip(outer.windows, p.bank)), 'WF_STALE_FOLD')
        return p, f
