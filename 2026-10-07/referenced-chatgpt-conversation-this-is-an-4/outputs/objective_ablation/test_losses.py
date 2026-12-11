import sys
from pathlib import Path
import unittest
import numpy as np
import torch
from losses import objective,action_weights,pair_weights,tail_recall
formal=Path(__file__).absolute().parents[1]/'cross_backbone_validation'
if not formal.is_dir():formal=Path('/root/autodl-tmp/cross_backbone_validation_v2')
sys.path.insert(0,str(formal))
from cross_backbone.train import ranker,scene_loss

class LossTests(unittest.TestCase):
    def test_baseline_matches_value_grad_and_random_sampling(self):
        torch.set_num_threads(4)
        for n in (9,31,100,512,513):
            torch.manual_seed(3);a=ranker();b=ranker();b.load_state_dict(a.state_dict())
            x=torch.randn(n,184);d=torch.randn(n)*.1
            ra=np.random.default_rng(12);rb=np.random.default_rng(12)
            la=scene_loss(a,x,d,ra);lb=objective(b,x,d,rb,'baseline')
            self.assertTrue(torch.equal(la,lb));la.backward();lb.backward()
            for pa,pb in zip(a.parameters(),b.parameters()):self.assertTrue(torch.equal(pa.grad,pb.grad),n)
            self.assertEqual(ra.bit_generator.state,rb.bit_generator.state)
    def test_continuous_weights_and_tail_severity(self):
        d=torch.tensor([-.01,-.1,-.5,-3.2,.5])
        wb=action_weights(d,'magnitude_BCE');wt=action_weights(d,'tail_combined')
        self.assertTrue(torch.all(wb[:3]<wb[1:4]));self.assertTrue(torch.all(wt[:3]<wt[1:4]))
        self.assertEqual(wt[-1],1)
        t1=action_weights(torch.tensor([-.1-1e-7]),'tail_combined');t2=action_weights(torch.tensor([-.1+1e-7]),'tail_combined')
        self.assertLess(float((t1-t2).abs()),1e-5)
        self.assertGreater(float(pair_weights(d[3:4],d[:1],'magnitude_RankNet')),1)
    def test_all_variants_gradients_and_recall(self):
        torch.manual_seed(4);x=torch.randn(4,184);d=torch.tensor([-.01,-3.2,.1,.5])
        for kind in ('baseline','magnitude_BCE','magnitude_RankNet','tail_combined'):
            m=ranker();loss=objective(m,x,d,np.random.default_rng(5),kind);loss.backward()
            self.assertTrue(torch.isfinite(loss));self.assertTrue(all(torch.isfinite(p.grad).all() for p in m.parameters()))
        self.assertEqual(tail_recall([1,-1,0,3],[-3,-1,-.5,.1],.1)['recall'],2/3)

if __name__=='__main__':unittest.main()
