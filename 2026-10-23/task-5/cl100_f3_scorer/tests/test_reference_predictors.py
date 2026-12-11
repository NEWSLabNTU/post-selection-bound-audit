"""Exactly the eight reference checks in CL v1.01 section 5; synthetic metres."""
import sys
from pathlib import Path
import unittest

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import reference_predictors as RP


def history(speed=2.0):
    p = np.zeros((21, 2))
    p[:, 0] = (np.arange(21) - 20) * 0.1 * speed
    return p, np.ones(21, dtype=int)


class ReferenceTests(unittest.TestCase):
    def test_01_cv_two_valid_frames(self):
        # (p20-p19)/0.1=((1,2)-(0.8,1.9))/0.1=(2,1); p(+0.1)=(1.2,2.1), p(+3)=(7,5).
        p, valid = history()
        p[19], p[20] = [0.8, 1.9], [1, 2]
        state = RP.cv_state(p, valid)
        np.testing.assert_allclose(state['v0'], [2, 1])
        np.testing.assert_allclose(RP.predict_cv(state)[[0, 29]], [[1.2, 2.1], [7, 5]])

    def test_02_cv_fallback_and_lag(self):
        # Frame19 invalid; latest pair17,18: ((0.2,0.3)-(0,0))/0.1=(2,3); lag=(20-18)*0.1=0.2s.
        p, valid = history()
        valid[19] = 0
        p[17], p[18] = [0, 0], [0.2, 0.3]
        state = RP.cv_state(p, valid)
        np.testing.assert_allclose(state['v0'], [2, 3])
        self.assertEqual(state['pair_frames'], (17, 18))
        self.assertEqual(state['lag_frames'], 2)
        self.assertEqual(state['lag_seconds'], 0.2)

    def test_03_cv_unavailable(self):
        # Only even history indices valid => zero consecutive valid pairs, including the valid anchor20.
        p, _ = history()
        ref = RP.references(p, np.array([int(j % 2 == 0) for j in range(21)]))
        self.assertFalse(ref['available'])
        self.assertEqual(ref['reason'], 'no_consecutive_valid_pair')

    def test_04_arc_plus_point_one(self):
        # s=2, psi=0, w=.1, t=1: x=20*sin(.1)=1.996668332936563; y=20*(1-cos(.1))=.0999166944394836.
        p, valid = history()
        arc = RP.references(p, valid)['k6'][1, 9]
        np.testing.assert_allclose(arc, [1.996668332936563, 0.0999166944394836], atol=1e-12)

    def test_05_arc_minus_point_three_symmetry(self):
        # s=2,w=+/-.3,t=1: x=(2/.3)*sin(.3)=1.970134711075597; y=+/-(2/.3)*(1-cos(.3))=+/-.297756739162627.
        p, valid = history()
        p = p[:, ::-1]  # Heading +y: reflection about heading swaps the sign of x.
        modes = RP.references(p, valid)['k6']
        np.testing.assert_allclose(modes[3, 9], [-0.297756739162627, 1.970134711075597], atol=1e-12)
        np.testing.assert_allclose(modes[4, 9], [0.297756739162627, 1.970134711075597], atol=1e-12)
        np.testing.assert_allclose(modes[4], modes[3] * [-1, 1], atol=1e-12)

    def test_06_deceleration_stops(self):
        # s0=4: stop=4/2=2s; d(1)=4-1=3m, d(2)=8-4=4m, d(2.1..3)=s0^2/4=4m.
        p, valid = history(4)
        decel = RP.references(p, valid)['k6'][5]
        np.testing.assert_allclose(decel[[9, 19, 20, 29]], [[3, 0], [4, 0], [4, 0], [4, 0]])
        np.testing.assert_allclose(decel[19:], np.tile([4, 0], (11, 1)))

    def test_07_zero_speed_modes_and_count(self):
        # All positions=(3,-4) => velocity0, displacement0 for all 6*30 predictions; one zero-speed window.
        ref = RP.references(np.tile([3.0, -4.0], (21, 1)), np.ones(21, dtype=int))
        np.testing.assert_allclose(ref['k6'], np.tile([3, -4], (6, 30, 1)))
        self.assertTrue(ref['zero_speed'])
        counter = RP.Counter()
        counter.add(ref)
        self.assertEqual(counter.counts['zero_speed'], 1)

    def test_08_uniform_probabilities(self):
        # Six equally likely modes: each=1/6, total=6*(1/6)=1.
        p, valid = history()
        probabilities = RP.references(p, valid)['k6_probabilities']
        np.testing.assert_allclose(probabilities, [1/6, 1/6, 1/6, 1/6, 1/6, 1/6])
        self.assertAlmostEqual(float(sum(probabilities)), 1)


if __name__ == '__main__':
    unittest.main()
