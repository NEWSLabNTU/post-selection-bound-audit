"""Two more private records of a seed, made after F_product has been tried and while the truth is still in memory. Mainline's note of 2026-12-25 14:42, section 2
(f00ae4eb), agreed by the owner that afternoon. No registered table, no analysis and no joint step reads them; where one cannot be made or written the seed goes on.
  F_gain   replacements  per window the number of its replacements, 0 where there is nothing to replace
           gain          one number per replacement, window after window in the order of the seed, each in the order of its menu: how much smaller the Top-1 ADE is
                         with that replacement than with C-eval, mm. Every replaceable window, also where S did not act. It is the function by which the fit realised
                         the gain of S, cl259_core.window_realized, on the same residual R = (S0 - y) - c, c = C-eval of the window's own outer fold:
                         J(S0, S0 - R) - J(V_a, S0 - R). S0 - R is y + c, so this is J(S0 - c, y) - J(V_a - c, y), and V_a - c = (S0 - c) + (V_a - S0)
  F_pick   draws         per window how many donors item 12a drew, 20 or 0; the donors themselves are not kept
           pick          per window and draw the replacement with the largest gain for the pseudo-target of that donor, as its place among the replacements of the
                         menu, the first of equal ones; -1 = none is better than S0, or nothing was drawn, or there is nothing to replace
           item 12a keeps only the mean of these largest gains; the header says in how many windows the same mean comes out here, bit for bit
Neither holds a truth, an error vector or an error per frame. Both are guarded like the labels: F_gain says as much about the truth as the F journal does, and each pick says to
which side the error of the donor points, also for a window whose truth the journal does not give away.
The menus and errors are the objects the fit was given; watch() keeps references to them and changes no computation."""
from contextlib import contextmanager

import numpy as np

import fields31
import projection39
from fit29 import cl240_core as C
from fit29 import cl259_core, cl298_core
from fit29.native import need

DRAWS = 20
MEANING = dict(F_gain='mm; gain of each replacement against C-eval, window after window, in menu order; replacements = how many the window has',
               F_pick='draws = how many donors item 12a drew for the window; pick = place among the replacements of the menu of the window, first of equal ones, for each donor pseudo-target of item 12a; -1 = none better than S0, none drawn, or none to replace')


@contextmanager
def watch():
    """While it is open, what the fit is given stays reachable in box: E, S0 minus truth of every window; acts, the menus of the replaceable ones."""
    box, right = {}, cl298_core.score_ext

    def seen(*a, **k):
        fit = right(*a, **k)
        try:
            box.update(E=a[3], acts=a[4])
        except Exception:                                # then the two records name it; the fit goes on
            pass
        return fit
    cl298_core.score_ext = seen
    try:
        yield box
    finally:
        cl298_core.score_ext = right


def head(out, z, arm):
    return dict(source=out.receipts['F'], index=out.index, gate=fields31.gate(out.product.gate)), out.product.gate['pass']


def more(h, z, arm, **what):
    h.update(meaning=MEANING[arm], order_sha256=projection39.C.ids_digest([k for k, *_ in z.fixed_menu]), **what)
    return h


def gains(out, z, box):
    h, passed = head(out, z, 'F_gain')
    if not passed:
        return h, {}
    E, acts, shift = box['E'], box['acts'], z.fit.calibration
    count, parts = np.zeros(len(E)), [np.zeros(0)]
    for i in sorted(acts):
        Y, kind = acts[i]['Y'], acts[i]['kind']
        parts.append(cl259_core.window_realized(Y, int(np.flatnonzero(kind == C.A_S0)[0]), kind == C.A_REP, (E[i] - shift[i])[None])[0])
        count[i] = len(parts[-1])
    gain = np.concatenate(parts)
    need(np.isfinite(gain).all())
    return more(h, z, 'F_gain', counts=dict(replaceable=len(acts), replacements=len(gain)),
                largest_shift_mm=float(1000 * np.linalg.norm(shift, axis=-1).mean(1).max())), dict(replacements=count, gain=gain)


def picks(out, z, box):
    h, passed = head(out, z, 'F_pick')
    if not passed:
        return h, {}
    E, acts, cell, pairs = box['E'], box['acts'], z.placebo[0]['swap', 'donor'], z.placebo[1]
    size = 1000 * np.linalg.norm(E, axis=-1).mean(1)
    pick, draws, same = np.full((len(E), DRAWS), -1.), np.zeros(len(E)), 0
    for i, pair in enumerate(pairs):
        d = np.array(pair, dtype=np.int64)
        need(len(d) in (0, DRAWS))
        if not len(d):
            continue
        draws[i], best = DRAWS, np.zeros(DRAWS)
        if i in acts:
            Y, kind = acts[i]['Y'], acts[i]['kind']
            s0 = int(np.flatnonzero(kind == C.A_S0)[0])
            D = C.gains(Y, s0, Y[s0] - C.scaled_donor_fields(E[d], size[i]))[:, kind == C.A_REP]
            k = D.shape[1] - 1 - D[:, ::-1].argmax(1)
            top = D[np.arange(DRAWS), k]
            pick[i], best = np.where(top > 0, k, -1), np.maximum(0., top)
        same += int(np.mean(best) == cell[i])
    drawn = int((draws > 0).sum())
    return more(h, z, 'F_pick', counts=dict(replaceable=len(acts), empty_pool=len(E) - drawn), item_12a=dict(windows=drawn, same_mean=same)), dict(draws=draws, pick=pick)


BUILD = dict(F_gain=gains, F_pick=picks)
