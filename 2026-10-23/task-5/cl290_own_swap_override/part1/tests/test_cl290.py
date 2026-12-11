"""CL290 part 1, closed test list item 2 (SPEC_CL290_PART1_v0_1.md section 10.2): the three-window hand table for each
mode of R, run through the driver's functions (cl290_core: menu_scores / pool_prefix_winners, stage_on, realized_ab /
realized_c, stage_total; cl244_core.corr_gain for the N6 fallback).  No truth: the hidden stand-in truth makes r = p and only
the evaluation functions receive r.  Items 1 and 3 run in tests/synth_cl290.py (whole driver on synthetic data)."""
import os
import sys
import unittest

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(os.path.dirname(HERE), 'code'))
import cl240_core as C  # noqa: E402
import cl243_core as P  # noqa: E402
import cl244_core as Q  # noqa: E402
import cl290_core as K0  # noqa: E402

TAU = 250.0
# window: p, c6, (delta 1, delta 2) - x component in every frame, y = 0 (metres)
WIN = {1: (2.0, 1.5, (-2.0, -0.5)), 2: (0.25, 0.25, (-0.25, -0.5)), 3: (-1.0, -0.25, (0.5, 1.5))}
# expected per window and mode: (two scores mm, chosen candidate (1-based), on, final x (m), total (mm))
HAND = {
    (1, 'a'): ((2000.0, 500.0), 1, True, -3.5, 500.0),
    (1, 'b'): ((-1000.0, 500.0), 2, True, -2.0, 2000.0),
    (1, 'c'): ((2000.0, 500.0), 1, True, -2.0, 2000.0),
    (2, 'a'): ((250.0, 0.0), 1, False, -0.25, 250.0),
    (2, 'b'): ((-250.0, -500.0), 1, False, -0.25, 250.0),
    (2, 'c'): ((250.0, 0.0), 1, False, -0.25, 250.0),
    (3, 'a'): ((500.0, 500.0), 1, True, 0.75, 750.0),
    (3, 'b'): ((500.0, 0.0), 1, True, 0.75, 750.0),
    (3, 'c'): ((500.0, 500.0), 1, True, 0.5, 500.0),
}


def field(x):
    f = np.zeros((30, 2))
    f[:, 0] = x
    return f


def menu(deltas, deletion=None):
    """S0 row (y_c = 0), one deletion row (masked out of the swap menu) and the swap rows in candidate order."""
    rows = [field(0.0), field(0.0 if deletion is None else deletion)] + [field(d) for d in deltas]
    kind = np.array([C.A_S0, C.A_DEL] + [C.A_REP] * len(deltas))
    return np.stack(rows), 0, kind == C.A_REP


class T(unittest.TestCase):
    def test_hand_table(self):
        for w, (p, c6, ds) in WIN.items():
            pf, c6f = field(p), field(c6)
            r = pf.copy()                                   # hidden stand-in truth: r = p (evaluation side only)
            G = np.zeros(1)
            n6_total = G + Q.corr_gain(r, c6f)              # N6 acts in every window: total G_c + corr_gain(r, c_6)
            n6_x = -c6
            # a deletion row whose delta = -prior would score highest if it were not masked out of the swap menu
            Y, s0, sw = menu(ds, deletion=-p)
            Y2 = [menu((d,), deletion=-p) for d in ds]      # the same two candidates as two one-swap donors (pool order)
            for mode in ('a', 'b', 'c'):
                prior = pf - c6f if mode == 'b' else pf
                exp_sc, exp_j, exp_on, exp_x, exp_tot = HAND[(w, mode)]
                both = P.dhat(Y, s0, prior)[sw]
                self.assertEqual(tuple(float(v) for v in both), exp_sc, (w, mode))
                sc, j = K0.menu_scores(Y, s0, sw, prior[None])
                win = K0.pool_prefix_winners(Y2, prior[None], prefixes=(1, 2))[2]
                self.assertEqual((int(j[0]) + 1, float(sc[0])), (exp_j, max(exp_sc)), (w, mode))
                self.assertEqual((int(win[1][0]) + 1, int(win[2][0]), float(win[0][0])), (exp_j, 0, max(exp_sc)), (w, mode))
                on = K0.stage_on(sc, TAU)
                self.assertEqual(bool(on[0]), exp_on, (w, mode))
                delta = Y[np.flatnonzero(sw)[j[0]]] - Y[s0]
                if mode == 'c':
                    u = K0.realized_c(Y, s0, sw, r[None])[0, j]
                    x_on = delta
                else:
                    u = K0.realized_ab(r[None], c6f[None], delta[None])
                    x_on = -c6f + delta
                tot = K0.stage_total(n6_total, on, G, u)
                x = x_on if on[0] else field(n6_x)
                self.assertTrue(np.all(x[:, 0] == exp_x) and np.all(x[:, 1] == 0.0), (w, mode, x[0]))
                self.assertEqual(float(tot[0]), exp_tot, (w, mode))


if __name__ == '__main__':
    unittest.main()
