"""Full baseline-only portability verification, before any local loss ablation."""
import os
os.environ['CUDA_VISIBLE_DEVICES']=''
os.environ['OMP_WAIT_POLICY']='PASSIVE'
os.environ['KMP_BLOCKTIME']='0'
from pathlib import Path
import argparse
import json
import sys
import time
root=Path(__file__).absolute().parents[1]
sys.path.insert(0,str(root/'work/torch271'))
sys.path.insert(0,str(root/'outputs/cross_backbone_validation'))
sys.path.insert(0,str(root/'outputs/objective_ablation'))
import torch
import numpy as np
from cross_backbone.train import ranker
from cross_backbone.features import select
from losses import objective
parser=argparse.ArgumentParser();parser.add_argument('--model',required=True);args=parser.parse_args();name=args.model
assert torch.__version__=='2.7.1+cpu' and np.__version__=='2.0.2'
torch.set_num_threads(4);torch.use_deterministic_algorithms(True)
data_root=root/'work/objective_snapshot';panel=json.loads((data_root/'panel.json').read_text())
out=root/'work/local_baseline_validation'/name;out.mkdir(parents=True,exist_ok=True);records=[];decisions=[]
for fold in range(5):
    data=[]
    for sid in panel['splits'][str(fold)]['outer_train']:
        with np.load(data_root/'features'/name/str(fold)/'train'/(sid+'.npz')) as z:x=z['X']
        with np.load(data_root/'formal_reference/gains'/name/(sid+'.npz')) as z:d=z['D'].ravel().astype(np.float32)
        if len(d):data.append((torch.from_numpy(x),torch.from_numpy(d)))
    for seed in (20261006,20261007,20261008):
        torch.manual_seed(seed+fold);m=ranker();opt=torch.optim.AdamW(m.parameters(),lr=.001,weight_decay=.0001);rng=np.random.default_rng(seed+fold);start=time.time()
        for step in range(100):
            m.train();opt.zero_grad();loss=0.
            for x,d in data:loss+=objective(m,x,d,rng,'baseline')/80
            loss.backward();torch.nn.utils.clip_grad_norm_(m.parameters(),5);opt.step()
        m.eval();folder=out/str(seed)/str(fold);folder.mkdir(parents=True,exist_ok=True)
        torch.save(dict(state_dict=m.state_dict()),folder/'ranker.pt')
        old=torch.load(data_root/'formal_reference/training'/name/str(seed)/str(fold)/'ranker.pt',map_location='cpu',weights_only=True)['state_dict']
        same=all(torch.equal(v,old[k]) for k,v in m.state_dict().items());param_diff=max(float((v-old[k]).abs().max()) for k,v in m.state_dict().items())
        differences=[];score_diff=0.
        for sid in panel['splits'][str(fold)]['outer_test']:
            with np.load(data_root/'features'/name/str(fold)/'test'/(sid+'.npz')) as z:x=z['X']
            with torch.inference_mode():s=m(torch.from_numpy(x)).numpy()
            with np.load(data_root/'formal_reference/training'/name/str(seed)/str(fold)/'scores'/(sid+'.npz')) as z:previous=z['scores']
            if len(s):score_diff=max(score_diff,float(np.abs(s-previous).max()))
            ix,subset=select(s,panel['native_N'][name][sid],18 if name=='SF' else 19)
            oldix,oldsubset=select(previous,panel['native_N'][name][sid],18 if name=='SF' else 19)
            if ix!=oldix:differences.append(sid)
            with np.load(data_root/'formal_reference/gains'/name/(sid+'.npz')) as z:d=z['D'].ravel()
            u=0. if ix is None else float(d[ix]);oldu=0. if oldix is None else float(d[oldix])
            decisions.append(dict(scene_id=sid,seed=seed,fold=fold,U=u,original_U=oldu,action_equal=ix==oldix))
        records.append(dict(seed=seed,fold=fold,seconds=time.time()-start,parameters_bitwise_equal=same,max_parameter_abs_diff=param_diff,
            max_score_abs_diff=score_diff,action_differences=differences))
        (out/'verification.json').write_text(json.dumps(dict(model=name,records=records,decisions=decisions,complete=False),indent=2))
        print(name,seed,fold,'BASELINE_VERIFIED','action_differences',len(differences),'seconds',round(time.time()-start,2),flush=True)
r=dict(model=name,records=records,decisions=decisions,complete=True,
    all300_OOF_actions_equal=all(r['action_equal'] for r in decisions),
    mean_U=float(np.mean([r['U'] for r in decisions])),original_mean_U=float(np.mean([r['original_U'] for r in decisions])))
(out/'verification.json').write_text(json.dumps(r,indent=2));print(name,'COMPLETE',r['all300_OOF_actions_equal'],r['mean_U'],flush=True)
