import unittest
import numpy as np
from probe import train,predict,expansion,choose,recording,HIDDEN,LAMBDA

class Tests(unittest.TestCase):
    def test_fixed_capacity_and_determinism(self):
        rng=np.random.default_rng(3);x=rng.normal(size=(60,88));x[:,0]=1
        y=x[:,1]*x[:,2];w=np.ones(60)
        first=train(x,y,w);second=train(x,y,w*9)
        self.assertEqual(first['coef'].shape,(88+128,))
        self.assertEqual(first['W'].shape,(88,128))
        self.assertEqual(HIDDEN,128);self.assertEqual(LAMBDA,.01)
        self.assertTrue(np.allclose(predict(first,x),predict(second,x)))
        self.assertTrue(np.isfinite(predict(first,x)).all())
        test=x[:3].copy();original=predict(first,test)
        # Appending extreme held-out rows cannot alter existing predictions/scaling.
        enlarged=np.concatenate([test,np.full((1,88),1e5)])
        self.assertTrue(np.allclose(original,predict(first,enlarged)[:3]))

    def test_context_pair_interaction_exists(self):
        # A fixed tanh unit containing pair and context terms has nonzero mixed difference.
        x=np.array([[0.,0.],[1.,0.],[0.,1.],[1.,1.]])
        phi=expansion(x,np.zeros(2),np.ones(2),np.ones((2,1)),np.zeros(1))
        mixed=phi[3,-1]-phi[2,-1]-phi[1,-1]+phi[0,-1]
        self.assertGreater(abs(mixed),.1)

    def test_selection_rule(self):
        self.assertIsNone(choose(np.array([-.01,0.])))
        self.assertEqual(choose(np.array([.1,.1])),0)
        with self.assertRaises(ValueError):choose(np.array([np.nan]))

    def test_recording_names(self):
        a=recording('2021.05.12.23.36.44_veh-35_00152_00504')
        b=recording('2021.05.12.23.36.44_veh-35_01133_01535.db')
        self.assertEqual(a,b)
        self.assertNotEqual(a,recording('2021.05.12.23.36.45_veh-35_00152_00504'))

if __name__=='__main__':unittest.main()
