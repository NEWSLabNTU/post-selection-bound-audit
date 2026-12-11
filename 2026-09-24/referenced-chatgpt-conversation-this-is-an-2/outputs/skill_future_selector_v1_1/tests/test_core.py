import unittest
import numpy as np
from skill_future_selector_v1_1.core import (action, rotate, folds, motion_inputs, shared_features,
    cv_predictions, future_features, selection_features, skill_to_world, interval, valid_rows)

def sample(n=22):
    t=np.arange(-20,0)/10
    p=np.zeros((n,20,9),np.float32)
    p[:,:,6]=1.;p[:,:,2]=np.pi/2;p[:,:,3]=2.;p[:,:,8]=t-t[0]
    for j in range(n):p[j,:,0]=j+1;p[j,:,1]=2*t
    ego=np.zeros((20,9),np.float32)
    present=np.array([[j+1,0,np.pi/2,0,2,1,1] for j in range(n)],np.float32)
    return dict(pool=p,ego=ego,present=present,history_times=t,ego_present=np.array([0,0,np.pi/2,0,1]),
                motion=motion_inputs(p,present,t),shared=shared_features(p,ego,present),skill_eligible=np.ones(n,bool))

class Contracts(unittest.TestCase):
    def test_full_domain_budget_and_canonical_order(self):
        for n in (19,22,100):
            for chosen in (0,18*(n-18)-1):
                x=np.full(18*(n-18),-1.);x[chosen]=1.
                i,s=action(x,n);o,col=divmod(chosen,n-18)
                self.assertEqual(i,chosen);self.assertEqual(len(s),18)
                self.assertNotIn(o,s);self.assertIn(18+col,s);self.assertEqual(tuple(sorted(s)),s)
            self.assertEqual(action(np.zeros(18*(n-18)),n),(None,tuple(range(18))))

    def test_ties_and_nonfinite(self):
        self.assertEqual(action(np.ones(18),19)[0],0)
        with self.assertRaises(ValueError):action(np.full(18,np.nan),19)

    def test_rigid_frame_roundtrip(self):
        rng=np.random.default_rng(2);x=rng.normal(size=(30,2))
        for heading in (0,np.pi/2,-2.):
            p=np.array([[3.,-7.,heading,1,1,1,1]])
            y=skill_to_world(x[None],p)[0]
            np.testing.assert_allclose(rotate(y-p[0,:2],np.pi/2-heading),x,atol=1e-12)

    def test_equal_architecture_and_exact_feature_shapes(self):
        x=sample();cv=cv_predictions(x)
        self.assertEqual(x['motion'].shape,(22,146))
        self.assertEqual(x['shared'].shape,(72,120))
        for static in (True,False):self.assertEqual(selection_features(x,cv,static).shape,(72,184))
        # Candidate speed 2m/s, ego speed 1m/s: at 3 sec relative xy=(x,3).
        f=future_features(x,cv)
        np.testing.assert_allclose(f[:,5],np.sqrt(x['present'][:,0]**2+9),rtol=1e-6)

    def test_feature_identity_and_padding_do_not_leak_ids(self):
        x=sample();old=shared_features(x['pool'],x['ego'],x['present'])
        x['pool'][:,:,4]=99999
        np.testing.assert_array_equal(old,shared_features(x['pool'],x['ego'],x['present']))
        x['pool'][0,8]=1
        self.assertFalse(valid_rows(x['pool'][0])[8])
        self.assertTrue(np.isfinite(motion_inputs(x['pool'],x['present'],x['history_times'])).all())

    def test_grouped_nested_folds_never_share_parent(self):
        entries=[dict(scene_id=str(j),group='g'+str(j//2)) for j in range(100)]
        outer=folds(entries,5,'outer')
        for k in range(5):
            train=[e for e in entries if outer[e['scene_id']]!=k]
            test=[e for e in entries if outer[e['scene_id']]==k]
            self.assertFalse({e['group'] for e in train}&{e['group'] for e in test})
            inner=folds(train,4,str(k))
            for j in range(4):
                a={e['group'] for e in train if inner[e['scene_id']]==j}
                b={e['group'] for e in train if inner[e['scene_id']]!=j}
                self.assertFalse(a&b)

    def test_paired_bootstrap_preserves_difference(self):
        a=np.arange(100)/100;b=a-.02
        draws=np.random.default_rng(9).integers(0,100,(2000,100))
        out=interval(a-b,draws)
        np.testing.assert_allclose(out['descriptive_ci95'],[.02,.02],atol=1e-12)

if __name__=='__main__':unittest.main()
