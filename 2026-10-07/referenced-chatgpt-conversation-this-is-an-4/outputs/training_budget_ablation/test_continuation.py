"""A saved checkpoint resumes the optimizer and sampled pairs bitwise exactly."""
from bootstrap import *
import unittest,tempfile,copy,json
import torch,numpy as np

class ContinuationTest(unittest.TestCase):
    def test_optimizer_and_pair_rng_continuation(self):
        torch.set_num_threads(4);torch.use_deterministic_algorithms(True);torch.manual_seed(29)
        m=ranker();opt=torch.optim.AdamW(m.parameters(),lr=.001,weight_decay=.0001);rng=np.random.default_rng(29)
        xx=torch.from_numpy(np.random.default_rng(3).normal(size=(23,184)).astype(np.float32))
        dd=torch.from_numpy(np.linspace(-.7,.2,23).astype(np.float32))
        def step(model,optimizer,random):
            optimizer.zero_grad();loss=scene_loss(model,xx,dd,random);loss.backward()
            torch.nn.utils.clip_grad_norm_(model.parameters(),5);optimizer.step()
        for _ in range(4):step(m,opt,rng)
        with tempfile.TemporaryDirectory(dir=str(WORKSPACE/'work')) as temp:
            path=Path(temp)/'state.pt';torch.save(dict(state_dict=m.state_dict(),optimizer=opt.state_dict(),torch_rng=torch.get_rng_state()),path)
            numpy_state=json.loads(json.dumps(rng.bit_generator.state))
            for _ in range(5):step(m,opt,rng)
            expected={k:v.clone() for k,v in m.state_dict().items()}
            rebuilt=ranker();other=torch.optim.AdamW(rebuilt.parameters(),lr=.001,weight_decay=.0001)
            state=torch.load(path,map_location='cpu',weights_only=True);rebuilt.load_state_dict(state['state_dict']);other.load_state_dict(state['optimizer'])
            torch.set_rng_state(state['torch_rng']);other_rng=np.random.default_rng();other_rng.bit_generator.state=numpy_state
            for _ in range(5):step(rebuilt,other,other_rng)
            self.assertTrue(all(torch.equal(v,expected[k]) for k,v in rebuilt.state_dict().items()))
            self.assertEqual(rng.bit_generator.state,other_rng.bit_generator.state)

if __name__=='__main__':unittest.main()
