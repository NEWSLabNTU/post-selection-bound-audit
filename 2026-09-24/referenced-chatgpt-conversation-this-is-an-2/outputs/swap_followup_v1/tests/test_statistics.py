"""Definition-level and degenerate-domain tests for scientific estimands."""
import unittest
import numpy as np

from swap_followup_v1.statistics import (decomposition,conditional_metrics,
    cross_component_metrics,top_actions,paired_rows)
from swap_followup_v1._legacy.statistics import cluster_mean
from swap_followup_v1._legacy.common import align_matrix


class StatisticalContract(unittest.TestCase):
    def test_additive_hand_example(self):
        D=np.array([[1.,3.],[5.,7.]])
        d=decomposition(D)
        self.assertEqual(d['mu'],4.)
        np.testing.assert_array_equal(d['row'],[-2.,2.])
        np.testing.assert_array_equal(d['col'],[-1.,1.])
        np.testing.assert_array_equal(d['residual'],np.zeros((2,2)))
        np.testing.assert_allclose(d['fractions'],[.8,.2,0.])
        v=conditional_metrics(D,D,10.,np.array([3]))
        self.assertEqual(v['U_m'],7.)
        self.assertEqual(v['E_m'],3.)
        self.assertEqual(v['E_fixed_out_m'],1.)
        self.assertEqual(v['E_fixed_in_m'],2.)

    def test_pure_pairing_controls_are_not_additive(self):
        D=np.array([[1.,-1.],[-1.,1.]])
        np.testing.assert_allclose(decomposition(D)['fractions'],[0.,0.,1.])
        v=conditional_metrics(D,D,2.,np.array([0,3]))
        self.assertEqual(v['E_m'],1.)
        self.assertEqual(v['E_fixed_out_m'],1.)
        self.assertEqual(v['E_fixed_in_m'],1.)
        self.assertNotEqual(v['E_m'],v['E_fixed_out_m']+v['E_fixed_in_m'])

    def test_control_preserves_selected_frequency_not_unique_rows(self):
        D=np.array([[1.,2.,3.],[4.,8.,12.]])
        selected=np.array([0,1,5]) # row 0 twice; row 1 once
        v=conditional_metrics(D,D,20.,selected)
        self.assertAlmostEqual(v['R_fixed_out_m'],(2.+2.+8.)/3.)
        self.assertAlmostEqual(v['R_fixed_in_m'],(2.5+5.+7.5)/3.)
        self.assertAlmostEqual(v['U_m'],5.)

    def test_single_outside_structural_not_empirical(self):
        A=np.array([[1.],[2.],[3.]])
        B=np.array([[3.],[2.],[1.]])
        d=decomposition(A)
        np.testing.assert_array_equal(d['residual'],np.zeros_like(A))
        self.assertEqual(d['fractions'],[1.,0.,0.])
        v=conditional_metrics(A,B,5.,np.array([2]))
        self.assertEqual(v['E_fixed_out_m'],0.)
        self.assertEqual(v['E_fixed_in_m'],-1.)
        c=cross_component_metrics(A,B)
        self.assertIsNone(c['incoming_spearman'])
        self.assertIsNone(c['pairing_spearman'])
        self.assertAlmostEqual(c['full_pearson'],-1.)

    def test_constant_no_fabricated_correlations(self):
        D=np.full((18,7),.2)
        self.assertEqual(decomposition(D)['fractions'],[None]*3)
        c=cross_component_metrics(D,D)
        self.assertIsNone(c['full_spearman'])
        self.assertIsNone(c['full_pearson'])
        self.assertIsNone(c['pairing_pearson_contribution'])

    def test_top5_ceiling_and_canonical_ties(self):
        index,details=top_actions(np.zeros((18,3)))
        np.testing.assert_array_equal(index,[0,1,2])
        self.assertEqual(details['top_count'],3)
        self.assertTrue(details['cutoff_splits_exact_tie'])
        # Negative best gains are retained; no oracle positive filter.
        index,_=top_actions(np.array([[-3.,-2.],[-1.,-4.]]))
        np.testing.assert_array_equal(index,[2])

    def test_pearson_covariance_contributions_reconstruct(self):
        rng=np.random.default_rng(21)
        A=rng.normal(size=(18,43))
        B=.5*A+rng.normal(size=A.shape)
        c=cross_component_metrics(A,B)
        value=sum(c[name+'_pearson_contribution'] for name in ('outgoing','incoming','pairing'))
        self.assertAlmostEqual(value,np.corrcoef(A.ravel(),B.ravel())[0,1],places=13)
        self.assertLess(c['pearson_reconstruction_error'],1e-12)

    def test_scene_weight_and_cluster_multiplicity(self):
        rows=[dict(group='a',x=0.),dict(group='a',x=2.),dict(group='b',x=10.)]
        draws=np.array([[0,0],[1,1],[0,1],[1,0]])
        value=cluster_mean(rows,'x',['a','b'],draws)
        self.assertEqual(value['mean'],4.) # Not average of group means = 5.5.
        np.testing.assert_allclose(value['descriptive_recording_bootstrap_ci95'],
                                   np.percentile([1.,10.,4.,4.],[2.5,97.5]))

    def test_token_identity_alignment(self):
        meta=dict(K=2,agent_tokens=['o1','o2','i1','i2'])
        D=np.array([[1.,2.],[3.,4.]])
        restored=align_matrix(D[::-1,::-1],['o2','o1'],['i2','i1'],meta)
        np.testing.assert_array_equal(D,restored)
        with self.assertRaises(ValueError):
            align_matrix(D,['o1','o1'],['i1','i2'],meta)

    def test_normalization_floor_and_pairing_denominators(self):
        D=np.array([[1.,0.],[0.,1.]])
        v=conditional_metrics(D,D,1e-5,np.array([0]))
        self.assertIsNone(v['U_over_J0'])
        self.assertIsNotNone(v['U_m'])
        rows=paired_rows([dict(scene_id='s',group='g',x=None)],
                         [dict(scene_id='s',group='g',x=1.)],['x'])
        self.assertIsNone(rows[0]['x'])

    def test_invalid_matrix_rejected(self):
        for D in (np.array([]),np.array([1.,2.]),np.array([[np.nan]])):
            with self.assertRaises(ValueError):
                decomposition(D)


if __name__=='__main__':unittest.main()
