import unittest,tempfile
from pathlib import Path
import numpy as np
import analyze_removal_fragility as a


class FragilityTests(unittest.TestCase):
    def test_average_ranks_with_ties(self):
        np.testing.assert_array_equal(a.ranks([3,1,1,2]),[4,1.5,1.5,3])

    def test_controlled_regression_fwl_identity(self):
        rng=np.random.default_rng(78);z=rng.normal(size=(120,3))
        f=z[:,0]+rng.normal(size=120);y=.4*f+z[:,1]+rng.normal(size=120)
        stats=a.statistics(f,y,z,hc3=True)
        fr,yr=a.standardized(a.ranks(f)),a.standardized(a.ranks(y))
        q=np.column_stack([np.ones(120)]+[a.standardized(a.ranks(z[:,j])) for j in range(3)])
        projector=np.eye(120)-q@np.linalg.inv(q.T@q)@q.T
        rf,ry=projector@fr,projector@yr
        self.assertAlmostEqual(stats['rank_beta'],(rf@ry)/(rf@rf),places=10)
        self.assertAlmostEqual(stats['partial_spearman'],(rf@ry)/np.sqrt((rf@rf)*(ry@ry)),places=10)
        self.assertGreater(stats['rank_beta_hc3_se'],0)

    def test_detects_negative_conditional_association(self):
        rng=np.random.default_rng(14);z=rng.normal(size=(200,3))
        f=z[:,0]+rng.normal(size=200);y=-.8*f+.4*z[:,1]+.1*rng.normal(size=200)
        stats=a.statistics(f,y,z)
        self.assertLess(stats['partial_spearman'],-.8)
        self.assertLess(stats['rank_beta'],0)

    def test_singular_design_fails(self):
        rng=np.random.default_rng(17);z=rng.normal(size=(100,3))
        with self.assertRaises(ValueError):a.statistics(z[:,0],rng.normal(size=100),z)

    def test_matching_prioritizes_J0_and_reports_shortage(self):
        records=[dict(scene=a.CASE,fold=0,J0=10.,G1=1.,actions=100,delta_mean=.1),
                 dict(scene='nearJ0',fold=1,J0=8.,G1=.1,actions=2000,delta_mean=0.),
                 dict(scene='nearOther',fold=2,J0=7.,G1=1.,actions=100,delta_mean=0.)]
        with tempfile.TemporaryDirectory() as tmp:
            result=a.j0_match(records,Path(tmp))
        self.assertEqual(result['nearest_unmatched_controls'][0],'nearJ0')
        self.assertEqual(result['status'],'insufficient_common_support')
        self.assertEqual(result['n_strict_controls'],2)

    def test_bootstrap_reproducible(self):
        rng=np.random.default_rng(22);z=rng.normal(size=(100,3));f=rng.normal(size=100);y=f+rng.normal(size=100)
        v1=a.bootstrap_stats(f,y,z,np.repeat(range(5),20),100,12)
        v2=a.bootstrap_stats(f,y,z,np.repeat(range(5),20),100,12)
        self.assertEqual(v1,v2)


if __name__=='__main__':unittest.main()
