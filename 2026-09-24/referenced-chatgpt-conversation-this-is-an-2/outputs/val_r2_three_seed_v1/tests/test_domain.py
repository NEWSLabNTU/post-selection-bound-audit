import math
import tempfile
import unittest
from pathlib import Path
import numpy as np
from val_r2_three_seed_v1.domain import pairs,subset,open_journal,commit_row
from val_r2_three_seed_v1.workflow import self_values,replay_errors


class DomainTests(unittest.TestCase):
    def test_structural_empty_and_full_counts(self):
        out,ins=pairs(19)
        self.assertEqual(out.shape,(153,2));self.assertEqual(ins.shape,(0,2))
        self.assertEqual(153*len(pairs(20)[1]),153)
        self.assertEqual(153*len(pairs(88)[1]),369495)

    def test_every_action_has_two_replacements_and_unique_canonical_subset(self):
        out,ins=pairs(22);seen=set()
        for o in out:
            for i in ins:
                s=subset(o,i,22)
                self.assertEqual(len(s),18);self.assertEqual(s,tuple(sorted(s)))
                self.assertEqual(len(set(range(18))-set(s)),2)
                self.assertEqual(len(set(s)-set(range(18))),2)
                self.assertNotIn(s,seen);seen.add(s)
        self.assertEqual(len(seen),math.comb(18,2)*math.comb(4,2))

    def test_invalid_pairs_cannot_change_budget_or_action_domain(self):
        for o,i in (((1,1),(18,19)),((0,18),(18,19)),((0,1),(17,19)),((0,1),(19,18))):
            with self.assertRaises(ValueError):subset(o,i,20)

    def test_cumulative_oracle_includes_baseline_and_r1(self):
        a=self_values(np.array([[-.2,-.1]]),np.array([[-.3]]),1.)
        self.assertEqual((a['G_le1_m'],a['G_le2_m'],a['additional_r2_m']),(0,0,0))
        b=self_values(np.array([[.2]]),np.array([[.1,.4]]),1.)
        self.assertAlmostEqual(b['additional_r2_m'],.2)

    def test_no_exact_r2_means_structural_zero_increment_not_zero_shell(self):
        x=self_values(np.array([[.25]]),None,1.)
        self.assertEqual(x['G_le2_m'],.25);self.assertEqual(x['additional_r2_m'],0)
        self.assertIsNone(x['exact_r2_shell_max_gain_m']);self.assertFalse(x['r2_eligible'])

    def test_near_zero_baseline_normalization_excluded(self):
        x=self_values(np.array([[1e-8]]),np.array([[2e-8]]),1e-7)
        self.assertIsNone(x['additional_r2_over_J0'])


class JournalTests(unittest.TestCase):
    def test_interrupted_uncommitted_row_recomputed_and_valid_rows_preserved(self):
        with tempfile.TemporaryDirectory() as t:
            D,state=open_journal(t,(3,4),{'version':1})
            state=commit_row(t,D,state,0,np.array([1.,2.,3.,4.]),.2)
            D[1,:2]=99.;D.flush();del D
            D,state=open_journal(t,(3,4),{'version':1})
            self.assertEqual(state['rows_completed'],1)
            np.testing.assert_array_equal(D[0],[1,2,3,4])
            commit_row(t,D,state,1,np.array([5.,6.,7.,8.]),.3);del D
            D,state=open_journal(t,(3,4),{'version':1},readonly=True)
            self.assertEqual(state['rows_completed'],2)
            self.assertAlmostEqual(state['inference_seconds'],.5)
            np.testing.assert_array_equal(D[1],[5,6,7,8]);del D

    def test_corrupted_committed_row_stops(self):
        with tempfile.TemporaryDirectory() as t:
            D,state=open_journal(t,(2,2),{'version':1})
            commit_row(t,D,state,0,np.array([1.,2.]),.1)
            D[0,1]=3.;D.flush();del D
            with self.assertRaisesRegex(ValueError,'corrupt'):open_journal(t,(2,2),{'version':1})

    def test_wrong_contract_or_shape_stops(self):
        with tempfile.TemporaryDirectory() as t:
            D,_=open_journal(t,(2,2),{'version':1});del D
            with self.assertRaises(ValueError):open_journal(t,(2,2),{'version':2})
            with self.assertRaises(ValueError):open_journal(t,(3,2),{'version':1})

    def test_out_of_order_commit_stops(self):
        with tempfile.TemporaryDirectory() as t:
            D,state=open_journal(t,(2,2),{})
            with self.assertRaises(ValueError):commit_row(t,D,state,1,np.array([1.,2.]),.1)
            del D

    def test_readonly_status_does_not_create_data(self):
        with tempfile.TemporaryDirectory() as t:
            folder=Path(t)/'absent'
            with self.assertRaises(ValueError):open_journal(folder,(2,2),{},readonly=True)
            self.assertFalse(folder.exists())

    def test_r1_replay_rejects_nonfinite_even_with_signed_record(self):
        replay={'baseline_repeat_J':[1.,1.,float('nan')],'fixed_r1_actions':[]}
        with self.assertRaises(ValueError):replay_errors(replay,1.)


if __name__=='__main__':unittest.main()
