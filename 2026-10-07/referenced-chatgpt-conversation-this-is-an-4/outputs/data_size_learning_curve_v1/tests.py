"""Meaningful split, loss/gradient parity, decision and metric regression."""
import sys,copy
from common import *
def main(stage):
 import numpy as np,torch
 from shared_ranker import ranker,scene_loss
 verify_registration();p=read(ROOT/'plan.json');part=read(BASE/'data_expansion_audit_v1/NEW_DATA_PARTITION.json');sealed=set(part['sealed_confirmation_groups']);tm=read(ROOT/'teacher_manifest.json')
 for f,s in p['outer_splits'].items():
  assert len(s['test'])==16 and len(s['train'])==64 and not set(s['test'])&set(s['train']) and not (set(s['test'])|set(s['train']))&sealed
  for size in p['sizes']:
   d=s['sizes'][str(size)];assert len(d['train'])==size and sorted(g for rr in d['inner_validation'] for g in rr)==sorted(d['train'])
 for q in p['queue']:assert q['group'] not in sealed and Path(q['file']).parent.name=='ordinary_development'
 for donor in tm['donors']:assert not set(donor.get('train_recordings',[]))&set(p['groups'])
 assert utility(np.array([0.,0.]),np.array([10.,-1.]))==(None,0.)
 assert utility(np.array([1.,1.]),np.array([-2.,1.]))==(0,-2.)
 tests=dict(split_and_sealed_isolation=True,frozen_external_donors=True,no_op_and_tie=True)
 if stage=='data':
  additions=read(ROOT/'CODE_ADDITIONS.json');assert sha(ROOT/'seal_features.py')==additions['seal_features.py']['SHA256']
  from seal_features import main as seal
  seal()
  from train import Batch,ids_for
  torch.set_num_threads(2);torch.use_deterministic_algorithms(True);torch.backends.cuda.matmul.allow_tf32=False;torch.backends.cudnn.allow_tf32=False
  name='WF';f=0;groups=p['outer_splits']['0']['sizes']['20']['train'];ids=ids_for(groups,p);ids=[s for s in ids if read(ROOT/'data'/name/s/'complete.json')['actions']][:3];assert len(ids)==3
  b=Batch(name,ids,f,set(ids));torch.manual_seed(17);m=ranker().to('cuda');other=copy.deepcopy(m);rng1=np.random.default_rng(10);rng2=np.random.default_rng(10)
  one=b.loss(m,rng1,p);one.backward();offset=0;two=0.
  for sid,n in zip(b.ids,b.lengths):
   two=two+scene_loss(other,b.x[offset:offset+n],torch.from_numpy(gain(name,sid,set(ids))['D'].astype(np.float32)).to('cuda'),rng2,pairs=p['pairs'],eps=p['epsilon'])/len(ids);offset+=n
  two.backward();loss_error=abs(float(one)-float(two));gradient_error=max(float((a.grad-c.grad).abs().max()) for a,c in zip(m.parameters(),other.parameters()));assert loss_error<2e-6 and gradient_error<2e-5
  for name in p['models']:
   for q in p['queue']:
    meta=read(ROOT/'data'/name/q['scene_id']/'complete.json');assert meta['status'] in ['passed','no_swap'] and meta['GT_only_labels'] and meta['frozen_donors']
    assert meta['actions']==p['K'][name]*max(0,meta['N']-p['K'][name])
  tests.update(loss_parity_error=loss_error,gradient_parity_error=gradient_error,all994_native_baselines_per_model=True)
  write(ROOT/'TESTS.json',dict(passed=True,tests=tests));print('DATA_TESTS_PASSED',loss_error,gradient_error,flush=True)
 else:write(ROOT/'PREFLIGHT_TESTS.json',dict(passed=True,tests=tests));print('PREFLIGHT_TESTS_PASSED',flush=True)
if __name__=='__main__':main(sys.argv[1])
