"""Execute actual wrapper AST call sites with synthetic native-shaped inputs only."""
import ast,sys,unittest
from pathlib import Path
import numpy as np
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE.parent/'cl131_post_seed2_tools/tools'))
from cl131 import scoring as SC
ES=SC.load_ego_scorer(str(HERE.parent/'cl100_f3_scorer'))
tree=ast.parse((HERE/'score_and_analyze.py').read_text(encoding='utf-8'))
fn=next(x for x in tree.body if isinstance(x,ast.FunctionDef) and x.name=='score')
nodes={}
for x in ast.walk(fn):
    if isinstance(x,ast.Assign) and len(x.targets)==1 and isinstance(x.targets[0],ast.Name):
        if x.targets[0].id in ['m30','ref','cv','order_ade']:nodes[x.targets[0].id]=x
assert set(nodes)=={'m30','ref','cv','order_ade'}
code=compile(ast.Module(body=[nodes[k] for k in ['m30','ref','cv','order_ade']],type_ignores=[]),'actual_wrapper_call_sites','exec')

class Interfaces(unittest.TestCase):
    def test_every_ES_call_with_native_60_frame_future(self):
        calls=[ast.unparse(x.func) for x in ast.walk(tree) if isinstance(x,ast.Call) and ast.unparse(x.func).startswith('ES.')]
        self.assertEqual(sorted(calls),['ES.RP.references','ES.ade','ES.multimodal_metrics'])
        ca=dict(s0_obj_trajs=np.zeros((15,21,39)),s0_obj_trajs_mask=np.ones((15,21),bool))
        results=[]
        for tail in ['large','nonfinite']:
            gt=np.zeros((60,2));gt[:30,0]=1;gt[30:]=1e8 if tail=='large' else np.nan
            mask=np.ones(60,bool);mask[30:]=tail=='large'
            env=dict(np=np,ES=ES,ca=ca,gt=gt,mask=mask,order_traj=np.zeros((2,6,60,5)),
                     order_probs=np.tile([1.,0,0,0,0,0],(2,1)))
            exec(code,env)
            self.assertEqual(mask.shape,(60,));self.assertEqual(env['m30'].shape,(30,))
            self.assertTrue(env['ref']['available']);self.assertEqual(env['ref']['cv'].shape,(30,2))
            self.assertEqual(env['cv'],1000.);self.assertEqual(env['order_ade'],[1000.,1000.])
            results.append((env['cv'],env['order_ade']))
        self.assertEqual(results[0],results[1])

if __name__=='__main__':unittest.main(verbosity=2)
