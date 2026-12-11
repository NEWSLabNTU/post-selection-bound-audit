import copy
import unittest
from types import SimpleNamespace as NS
import numpy as np
from skill_future_selector_v1_1.data import native_tensors
from skill_future_selector_v1_1.core import rotate

class Wrapped:
    def __init__(self,a):self.a=np.asarray(a)
    def __getitem__(self,k):return Wrapped(self.a[k])
    def cpu(self):return self
    def numpy(self):return self.a

def fixture():
    stamp=10000000;n=22;tokens=['a%d'%i for i in range(n)];theta=.7
    origin=NS(x=100.,y=-40.,heading=theta);rot=np.pi/2-theta
    timestamps=[NS(time_us=stamp+int(t*1e6)) for t in np.arange(-20,0)/10]
    pool=np.zeros((n,20,9),np.float32);pool[:,:,6]=1.;pool[:,:,2]=np.pi/2
    pool[:,:,3]=2;pool[:,:,8]=np.arange(20)/10
    for i in range(n):pool[i,:,0]=i+1;pool[i,:,1]=np.arange(-20,0)/5
    ego=np.zeros((20,9),np.float32);baseline=np.concatenate([ego[None],pool[:18]])
    def obj(i,t):
        xy=rotate([i+1,2*t],-rot)+[origin.x,origin.y]
        v=rotate([0,2.],-rot)
        return NS(track_token=tokens[i],center=NS(x=xy[0],y=xy[1],heading=theta),
                  velocity=NS(x=v[0],y=v[1]),tracked_object_type=NS(name='VEHICLE'))
    now=[obj(i,0) for i in range(n)]
    future=[NS(tracked_objects=[obj(i,t) for i in range(n)]) for t in np.arange(1,31)/10]
    ef=[]
    for t in np.arange(1,31)/10:
        xy=rotate([0,t],-rot)+[origin.x,origin.y]
        ef.append(NS(rear_axle=NS(x=xy[0],y=xy[1]),time_point=NS(time_us=stamp+round(t*1e6))))
    # nuPlan ego velocity is body-frame +x forward, independent of global yaw.
    ev=np.array([1.,0.])
    ego_now=NS(rear_axle=origin,dynamic_car_state=NS(rear_axle_velocity_2d=NS(x=ev[0],y=ev[1])))
    scenario=NS(get_time_point=lambda iteration:NS(time_us=stamp),get_ego_state_at_iteration=lambda i:ego_now,
        get_past_timestamps=lambda **kw:timestamps,get_past_tracked_objects=lambda **kw:[NS(tracked_objects=[]) for _ in range(20)],
        get_tracked_objects_at_iteration=lambda i:NS(tracked_objects=now),get_ego_future_trajectory=lambda **kw:ef,
        get_future_tracked_objects=lambda **kw:future)
    module=NS(data_processor=lambda s,i:NS(collect_agents=lambda:baseline,agent_tokens=['ego']+tokens[:18]),
              sampled_tracked_objects_to_agents=lambda *a:(Wrapped(pool),tokens))
    arrays=dict(pool=pool,ego=ego,baseline_agents=baseline,labels=np.column_stack([np.zeros(30),np.arange(1,31)/10]))
    meta=dict(timestamp_us=stamp,baseline_tokens=['ego']+tokens[:18],agent_tokens=tokens)
    return scenario,module,arrays,meta,future,now

class FutureBoundary(unittest.TestCase):
    def extract(self,f):
        s,m,a,meta,_,_=f
        return native_tensors({},a,meta,NS(data_root='unused',map_root='unused'),{},lambda *args:s,m)

    def test_future_mutation_cannot_change_predictor_inputs(self):
        f=fixture();inp,target,audit=self.extract(f)
        for frame in f[4]:
            for o in frame.tracked_objects:o.center.x+=10
        inp2,target2,_=self.extract(f)
        for k in inp:np.testing.assert_array_equal(inp[k],inp2[k])
        self.assertFalse(np.array_equal(target['future_world'],target2['future_world']))
        self.assertLess(audit['ego_future_max_error'],1e-5)

    def test_future_visibility_does_not_choose_fallback_or_drop_actions(self):
        f=fixture();inp,_,_=self.extract(f)
        f[4][0].tracked_objects.clear()
        after,targets,_=self.extract(f)
        np.testing.assert_array_equal(inp['skill_eligible'],after['skill_eligible'])
        self.assertEqual(after['shared'].shape,(72,120))
        self.assertFalse(targets['complete_vehicle'].any())

    def test_current_missing_uses_history_fallback_and_not_future_position(self):
        f=fixture();f[5].pop();inp,targets,_=self.extract(f)
        self.assertFalse(inp['skill_eligible'][-1]);self.assertFalse(targets['complete_vehicle'][-1])
        np.testing.assert_allclose(inp['present'][-1,:2],[22,0],atol=1e-5)

    def test_anchor_mismatch_stops(self):
        f=fixture();f[3]['timestamp_us']+=1
        with self.assertRaisesRegex(ValueError,'anchor'):self.extract(f)

if __name__=='__main__':unittest.main()
