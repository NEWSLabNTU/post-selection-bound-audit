"""CL143: exactly the three tests of the dispatch (CL131 synthetic fixture, real native rows, CPU AutoBot).
python -B test_cl143_t3.py"""
import os
import sys
import unittest

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(os.path.dirname(HERE), 'cl131_post_seed2_tools', 'tests'))
sys.path.insert(0, HERE)

import fx  # noqa: E402
import test_model_ledger as TML  # noqa: E402
import cl143_t3 as C  # noqa: E402
from cl131 import cache_build as CB  # noqa: E402


def load(sid):
    f = fx.get()
    _, rows = CB.cache_index(f['cache'])
    return CB.load_window(f['cache'], rows[fx.wid(sid)])


class T3(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        meta_a, arr_a = load('bbbb')          # n_occ < 14
        meta_b, arr_b = load('aaaa')          # full S0, L_w > 0
        cls.a = [C.make_a_input(meta_a, arr_a, 0)]
        cls.b = C.make_b_inputs(meta_b, arr_b, 0)

    def test_perturbation_touches_only_fully_invalid_slots(self):
        for x in self.a + self.b:
            inv = C.invalid_slots(x['obj_trajs_mask'])
            for kind in ('P1', 'P2', 'P3'):
                mask_before = x['obj_trajs_mask'].copy()
                v, skipped = C.perturb(x['obj_trajs'], x['obj_trajs_mask'], kind, x['idx'])
                self.assertFalse(skipped)
                self.assertEqual(x['obj_trajs_mask'].tobytes(), mask_before.tobytes())   # mask untouched
                for k in range(v.shape[0]):
                    same = v[k].tobytes() == x['obj_trajs'][k].tobytes()
                    self.assertEqual(same, k not in inv, (kind, k))                       # only invalid slots differ
                self.assertTrue(np.all(np.isfinite(v)))

    def test_p3_is_reproducible(self):
        a = C.p3_values(100007, (1, 21, 39))
        b = C.p3_values(100007, (1, 21, 39))
        self.assertEqual(a.tobytes(), b.tobytes())
        self.assertTrue(np.all(a >= -50) and np.all(a < 50))
        self.assertNotEqual(a.tobytes(), C.p3_values(100008, (1, 21, 39)).tobytes())

    def test_smoke_flow_one_a_input_one_b_window(self):
        for inputs, batches in ((self.a, [[0]]), (self.b, [list(range(len(self.b)))])):
            control, rows, skipped = C.run_group(TML.adapter(), inputs, batches)
            self.assertTrue(control)
            self.assertEqual(len(rows), len(inputs))
            s = C.summarize(rows, inputs[0]['group'])
            self.assertEqual(s['P1']['inputs'], len(inputs))


if __name__ == '__main__':
    unittest.main()
