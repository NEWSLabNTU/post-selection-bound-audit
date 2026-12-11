import unittest
from math import sqrt

import cl485_core as K

np = K.np


def fixture():
    # Baseline (1,0). Four deletions: radial loss, switched radial gain,
    # perpendicular loss, and a gain exactly at g=B (two different half-horizons).
    traj = np.zeros((5,6,30,2))
    traj[:,:,:,0] = 20.
    traj[:,0,:,0] = 1.
    traj[1,0,:,0] = 2.
    traj[2,0,:,0] = 2.
    traj[2,1,:,0] = 0.
    traj[3,0,:,1] = 1.
    traj[4,0,:15,0] = 0.
    traj[4,0,15:,1] = 1.
    probs = np.zeros((5,6))
    probs[:,0] = 1.
    donors = np.zeros((20,30,2))
    donors[:10,:,0], donors[15:,:,0] = 1., -1.
    return traj,probs,np.zeros((30,2)),np.array([0,1,1,1,1]),1,dict(min6=donors,top1=donors)


class Analytic(unittest.TestCase):
    def near(self,a,b):
        np.testing.assert_allclose(a,b,rtol=0,atol=1e-10)

    def test_modes_and_exact_ties(self):
        scores = np.array([[2,1,1],[0,0,2],[3,2,1]],dtype=float)
        np.testing.assert_array_equal(K.ref.best_mode(scores,np.array([2,2,0])),[2,0,2])
        traj,probs,y,*_ = fixture()
        traj[0,1] = traj[0,0]
        probs[0] = [0,1,0,0,0,0]
        _, f = K.ref.window_fields(traj,probs,y,0)
        self.assertEqual(f["min6"][2].tolist(),[False,True,False,True,True])

    def test_geometry_and_analytic_band(self):
        traj,probs,y,*_ = fixture()
        _, fields = K.ref.window_fields(traj,probs,y,0)
        d,dl,sw,direction = fields["min6"]
        g = K.ref.project(dl,direction)
        b = K.remainder(traj[0,0]-y,dl)
        self.near(d,[0,-1000,1000,1000*(1-sqrt(2)),1000*(1-sqrt(2)/2)])
        np.testing.assert_array_equal(g,[0,-1000,1000,0,500])
        np.testing.assert_array_equal(b,[0,500,500,500,500])
        self.assertTrue(np.all((g-b<=d) & (d<=g)))
        self.assertEqual(sw.tolist(),[False,False,True,False,False])
        big = np.full((1,30,2), [9.,0.])
        self.near(K.remainder(traj[0,0]-y,big),[18000.])

    def test_all_primary_variants_and_distributions(self):
        seed = K.Seed()
        seed.add("w",*fixture())
        out, _ = seed.finish()
        self.assertEqual(out["primary"],dict(L=.5,K=.5,p=.75,loss_hits=1,losses=2,certified=2,actions=4,agreement_hits=3))
        self.assertEqual(out["gain_side"],dict(hits=2,gains=2))
        self.assertEqual(out["variants"]["switch"],K.cell([0,0,1,1,1]))
        self.assertEqual(out["variants"]["stay"],K.cell([1,2,1,3,2]))
        self.assertEqual(out["variants"]["top1"],K.cell([2,3,2,4,3]))
        lo,hi = 1000*(1-sqrt(2)),1000*(1-sqrt(2)/2)
        band = out["band_D_mm"]
        self.assertEqual(band["n"],2)
        for key,f in [("min",0),("q05",.05),("q25",.25),("median",.5),("mean",.5),("q75",.75),("q95",.95),("max",1)]:
            self.near(band[key],lo+(hi-lo)*f)
            self.near(out["B_mm"][key],500)
        self.assertEqual((out["g_zero"],out["zero_error_window_frames"],out["contributing_windows"]),(1,0,1))
        self.assertEqual(out["max_bound_violation_mm"],0)

    def test_matched_donor_support(self):
        seed = K.Seed()
        seed.add("supported",*fixture())
        supported,table1 = seed.finish()
        for name, gh, lh, delta, tv in [("own",[0,0,2],[1,1,0],[-.5,-.5,1],1.),
                                        ("donor",[10,10,20],[10,25,5],[0,-.375,.375],.375)]:
            self.assertEqual(supported["donor"][name],dict(gain_sign_counts=gh,loss_sign_counts=lh,delta=delta,TV=tv))
        args = list(fixture())
        args[-1] = {m:np.empty((0,30,2)) for m in ("top1","min6")}
        seed.add("empty",*args)
        both,table2 = seed.finish()
        self.assertEqual(both["empty_pool_windows"],1)
        self.assertEqual(both["primary"],K.cell([2,4,4,8,6]))
        self.assertEqual(both["donor"],supported["donor"])
        for weight in ("action","window"):
            s1=table1["min6"]["delete"]["sign"]["1"]["all"][weight]
            s2=table2["min6"]["delete"]["sign"]["1"]["all"][weight]
            self.assertEqual(s1,s2)
        only = K.Seed()
        only.add("empty",*args)
        no,table = only.finish()
        self.assertIsNone(no["donor"]["own"]["TV"])
        self.assertIsNone(table["min6"]["delete"]["sign"]["1"]["all"]["action"]["donor"])
        self.assertEqual(no["primary"],supported["primary"])

    def test_zero_error_counterexample(self):
        traj,probs,y,kind,lw,donors=fixture()
        traj=traj[:3].copy()
        traj[:,0,:,0]=1.
        traj[:,0,-1,0]=[0,.3,.6]
        traj[2,1,:,0]=20.
        seed=K.Seed()
        seed.add("two",traj,probs[:3],y,kind[:3],lw,donors)
        seed.add("baseline_only",traj[:1],probs[:1],y,kind[:1],0,donors)
        result,_=seed.finish()
        self.assertEqual(result["primary"],K.cell([0,2,0,2,0]))
        self.assertEqual((result["zero_error_window_frames"],result["g_zero"],result["contributing_windows"]),(1,2,1))
        self.near([result["B_mm"]["min"],result["B_mm"]["max"]],[20,40])
        self.near([result["band_D_mm"]["min"],result["band_D_mm"]["max"]],[-20,-10])

    def test_strict_cuts_and_tiers(self):
        d=np.array([-1.,1.,np.nextafter(-1.,-np.inf),np.nextafter(1.,np.inf)])
        np.testing.assert_array_equal(K.cell_counts(d, np.array([-2.,2.,-3.,4.]), np.ones(4)),[1,1,2,2,2])
        for pairs,line in [([(3,5),(1,1)],"L>=0.80"), ([(0,1),(1,1)],"0.50<=L<0.80"),
                           ([(2**60-1,2**61)],"L<0.50"), ([(0,0)],None)]:
            self.assertEqual(K.equal_seed_tier(pairs),line)
        self.assertEqual(K.tier(4*10**25-1,5*10**25),"0.50<=L<0.80")

    def test_cluster_intervals_and_site_mean(self):
        seed=K.Seed()
        for wid in ("b","a"):
            seed.add(wid,*fixture())
        point,_=seed.finish()
        boot=K.bootstrap(seed.rows,0)
        self.assertEqual(boot[0],["a","b"])
        expect=[.5,.5,.75,1.,.375]
        np.testing.assert_array_equal(boot[1],np.tile(expect,(K.BOOT_REPS,1)))
        merged=K.site_summary([point]*3,[boot]*3)
        self.assertEqual(merged["tier"],"0.50<=L<0.80")
        self.assertFalse(merged["seed_qualifier"])
        for key,x in zip(K.METRICS,expect):
            self.assertEqual(merged["intervals"][key],dict(valid=K.BOOT_REPS,na=0,interval=[x,x]))
        blank=np.zeros(17,dtype=np.int64)
        mixed=K.bootstrap({"a":blank,"b":seed.rows["b"]},0)
        for key,v in K.intervals(mixed[1]).items():
            self.assertTrue(0<v["na"]<K.BOOT_REPS)
            self.assertIsNone(v["interval"])
        self.assertIsNone(K.site_summary([point],[boot])["mean"])
        other=dict(point,primary=K.cell([0,0,0,0,0]))
        invalid=K.site_summary([point,other],[boot,(["c","d"],mixed[1])])
        self.assertIsNone(invalid["tier"])
        self.assertIsNone(invalid["mean"]["primary"]["L"])
        self.assertIsNone(invalid["intervals"])

    def test_mean_of_seed_ratios_and_qualifier(self):
        low = dict(primary=K.cell([3,5,3,7,5]))
        high = dict(primary=K.cell([9,9,10,11,11]))
        bootstrap = (["w"],np.zeros((K.BOOT_REPS,5)))
        site = K.site_summary([low,high],[bootstrap,bootstrap])
        self.assertEqual(site["tier"],"L>=0.80")
        self.assertTrue(site["seed_qualifier"])
        self.near(site["mean"]["primary"]["L"],.8)
        self.near(site["mean"]["primary"]["K"],(3/7+10/11)/2)


if __name__ == "__main__":
    unittest.main(verbosity=2)
