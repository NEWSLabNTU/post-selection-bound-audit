"""Aggregate-only receiver for paper23 7494b89d. No lookup, persistence or publication."""
from math import fsum
import paper23 as paper

LINE = 'WF-plan'
KEY = 'WF_plan_gain21'
ORDER = tuple((s,) for s in paper.SEEDS) + (paper.SEEDS,)


def rows(registered_d, side=None):
    """Pass the original S-N6 cells and the optional private supplementary item."""
    core = {}
    for k in ORDER:
        cell = registered_d['average' if len(k) > 1 else str(k[0])]
        d = cell['point']
        if d is None:
            paper.require(cell['status'] in ('integrity_error', 'unavailable'))
        else:
            paper.require(cell['status'] == 'defined' and cell['integrity_error'] is None)
            paper.close(d, d)
        core[k] = d
    if side is not None and side.get('skipped') is True:
        side = None
    if side is not None:
        main, app = side['W2_side_mm'], side['gain_appendix_mm']
        paper.require(len(main) == len(app) == 4 and not side['absent'])
        for k, m, a in zip(ORDER, main, app):
            paper.require(len(m) == 6 and len(a) == 10)
            for r in (m, a):
                paper.require((r[0], tuple(r[1]), r[2]) == (LINE, k, 'mm'))
            if core[k] is None:
                paper.require(m[3] is None and all(x is None for x in (*m[4:], *a[3:])))
            else:
                paper.close(m[3], core[k])
        paper.require(side['pool_available'] is (main[-1][4] is not None))
    if core[paper.SEEDS] is not None:
        paper.require(None not in core.values())
        paper.close(core[paper.SEEDS], fsum(core[k] for k in ORDER[:-1]) / 3)
        if side is None or side['pool_available']:
            return paper.project(LINE, side, core)
    # A missing member point cannot pass paper23.close. Keep every row, preserve
    # registered NA and never pool two. A missing decomposition leaves nine blanks.
    if side is not None:
        paper.require(all(x is None for x in (*main[-1][4:], *app[-1][3:])))
    result = []
    for i, (k, d) in enumerate(core.items()):
        if d is None or len(k) > 1:
            who = 'mean' if len(k) > 1 else str(k[0])
            result.append(paper.LINES[LINE] + (who, d) + (None,) * 9)
        else:
            one = None if side is None else dict(W2_side_mm=(main[i],), gain_appendix_mm=(app[i],))
            result.extend(paper.project(LINE, one, {k: d}))
    return tuple(result)


def table(registered_d, private_supplements):
    return paper.tsv(rows(registered_d, private_supplements.get(KEY)))
