import os
os.environ['CUDA_VISIBLE_DEVICES']=''
os.environ['OMP_WAIT_POLICY']='PASSIVE'
os.environ['KMP_BLOCKTIME']='0'
from pathlib import Path
import sys
import json
import time
root=Path(__file__).absolute().parents[1]
sys.path.insert(0,str(root/'work/torch271'))
sys.path.insert(0,str(root/'outputs/cross_backbone_validation'))
sys.path.insert(0,str(root/'outputs/objective_ablation'))
import numpy as np
import torch
from cross_backbone.train import ranker
from losses import objective
assert torch.__version__=='2.7.1+cpu';assert np.__version__=='2.0.2'
torch.set_num_threads(4);torch.use_deterministic_algorithms(True)
dataset=root/'work/objective_snapshot';panel=json.loads((dataset/'panel.json').read_text());report=[]
print('LOCAL_PINNED_RUNTIME',torch.__version__,np.__version__,torch.backends.cpu.get_cpu_capability(),flush=True)
for name in ('SF','WF'):
    data=[]
    for sid in panel['splits']['0']['outer_train']:
        with np.load(dataset/'features'/name/'0/train'/(sid+'.npz')) as z:x=z['X']
        with np.load(dataset/'formal_reference/gains'/name/(sid+'.npz')) as z:d=z['D'].ravel().astype(np.float32)
        if len(d):data.append((torch.from_numpy(x),torch.from_numpy(d)))
    torch.manual_seed(20261006);model=ranker();opt=torch.optim.AdamW(model.parameters(),lr=.001,weight_decay=.0001);rng=np.random.default_rng(20261006)
    start=time.time()
    for step in range(100):
        model.train();opt.zero_grad();loss=0.
        for x,d in data:loss+=objective(model,x,d,rng,'baseline')/80
        loss.backward();torch.nn.utils.clip_grad_norm_(model.parameters(),5);opt.step()
    old=torch.load(dataset/'formal_reference/training'/name/'20261006/0/ranker.pt',map_location='cpu',weights_only=True)['state_dict']
    diff=max(float((v-old[k]).abs().max()) for k,v in model.state_dict().items())
    same=all(torch.equal(v,old[k]) for k,v in model.state_dict().items())
    r=dict(model=name,seconds=time.time()-start,baseline_bitwise_equal=same,max_weight_abs_difference=diff)
    report.append(r);print(r,flush=True)
(root/'work/local_CPU_equivalence.json').write_text(json.dumps(report,indent=2))
