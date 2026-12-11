"""CL137: the four tests the dispatch asks for (CL131 synthetic fixture with real native rows).  python -B test_cl137_inplace.py"""
import os
import sys
import unittest

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(os.path.dirname(HERE), 'cl131_post_seed2_tools', 'tests'))
sys.path.insert(0, HERE)

import fx  # noqa: E402
import cl137_inplace as C  # noqa: E402
from cl131 import cache_build as CB  # noqa: E402
from cl131 import ledger as L  # noqa: E402
from cl131 import semantics as S  # noqa: E402
from cl131.common import A, AGENT_FIELDS, A_REP  # noqa: E402


class InPlace(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        f = fx.get()
        _, rows = CB.cache_index(f['cache'])
        cls.meta, arr = CB.load_window(f['cache'], rows[fx.wid('aaaa')])      # L_w > 0, S0 full
        cls.s0, cls.cand = L.window_batches(cls.meta, arr)
        cls.acts = [a for a in L.actions_for(cls.meta) if a[0] == A_REP]
        cls.inp = C.build_inplace(cls.s0, cls.cand, cls.acts)
        cls.cmp = S.build_actions(cls.s0, cls.cand, cls.acts)

    def test_only_slot_o_differs_from_S0(self):
        for j, (_, o, i) in enumerate(self.acts):
            for f in AGENT_FIELDS:
                for k in range(A):
                    if k != o:
                        self.assertTrue(S.arrays_equal(self.inp[f][j][k], self.s0[f][k]), (f, o, i, k))

    def test_identity_sets_equal_between_writings(self):
        sl, ci = self.meta['slot_ids'], self.meta['cand_ids']
        for _, o, i in self.acts:
            a = set(x for x in C.inplace_ids(sl, o, ci, i) if x is not None)
            b = set(x for x in S.post_ids(sl, A_REP, o, ci, i) if x is not None)
            self.assertEqual(a, b)

    def test_slot_o_equals_the_compacted_candidate_slot(self):
        for j, (_, o, i) in enumerate(self.acts):
            for f in AGENT_FIELDS:
                self.assertTrue(S.arrays_equal(self.inp[f][j][o], self.cmp[f][j][A - 1]), (f, o, i))

    def test_target_slot_unchanged(self):
        for j in range(len(self.acts)):
            for f in AGENT_FIELDS:
                self.assertTrue(S.arrays_equal(self.inp[f][j][0], self.s0[f][0]))


if __name__ == '__main__':
    unittest.main()
