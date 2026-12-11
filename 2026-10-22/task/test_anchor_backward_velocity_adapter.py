import copy, importlib.util, pathlib, sys, types, unittest
import numpy as np

# Import the pure adapter function without calling the real converter in these unit tests.
import anchor_backward_velocity_adapter as a

class TestBackwardVelocity(unittest.TestCase):
    def result(self):
        return {"metadata":{"sdc_id":"ego"},"tracks":{"ego":{"state":{"position":np.array([[0.,0.,0.],[1.,0.,0.],[3.,0.,0.],[6.,0.,0.]]),"valid":np.ones(4),"velocity":np.zeros((4,2))}}}}
    def test_actual_dt_and_first_copy(self):
        r=a.apply_backward_ego_velocity(self.result(),[0,100000,200000,300000])
        np.testing.assert_allclose(r['tracks']['ego']['state']['velocity'],[[10,0],[10,0],[20,0],[30,0]])
    def test_future_perturbation_does_not_change_history(self):
        ts=[0,100000,200000,300000]; r1=self.result(); r1['tracks']['ego']['state']['position'][:,0]=[0,1,2,3]
        r2=copy.deepcopy(r1); r2['tracks']['ego']['state']['position'][3,0]=999
        v1=a.apply_backward_ego_velocity(r1,ts)['tracks']['ego']['state']['velocity']
        v2=a.apply_backward_ego_velocity(r2,ts)['tracks']['ego']['state']['velocity']
        np.testing.assert_array_equal(v1[:3],v2[:3])
    def test_gap_and_invalid_fail_closed(self):
        with self.assertRaises(ValueError): a.apply_backward_ego_velocity(self.result(),[0,100000,400000,500000])
        r=self.result();r['tracks']['ego']['state']['valid'][1]=0
        with self.assertRaises(ValueError): a.apply_backward_ego_velocity(r,[0,100000,200000,300000])
if __name__=='__main__': unittest.main()
