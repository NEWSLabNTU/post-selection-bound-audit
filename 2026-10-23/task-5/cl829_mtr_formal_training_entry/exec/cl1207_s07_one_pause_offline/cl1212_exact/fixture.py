"""Sole CPU fixture. No model forward, training, sampler iteration or CUDA API."""
import hashlib
import json
import random
from pathlib import Path
from types import SimpleNamespace
import numpy as np
import torch
from exact import Exact, Mismatch, fingerprint, rng_snapshot, ORDER07

directory=Path(__file__).resolve().parent
path=directory/'synthetic.pt'
layout=(('weight',),('bias',))
frozen=[('fixture',str(i)) for i in range(320)]
manifest=fingerprint(frozen)

def objects():
    model=torch.nn.Linear(2,2)
    model.register_buffer('marker',torch.tensor([9]))
    opt=torch.optim.AdamW([{'params':[model.weight],'lr':0.001},{'params':[model.bias],'lr':0.002}])
    scheduler=torch.optim.lr_scheduler.LambdaLR(opt,lambda epoch:1.0)
    return model,opt,scheduler

def make():
    model,opt,scheduler=objects()
    for i,p in enumerate(model.parameters()):
        opt.state[p]=dict(step=torch.tensor(2758.),exp_avg=torch.full_like(p,i+1.0),
                          exp_avg_sq=torch.full_like(p,i+2.0))
    scheduler.last_epoch=1
    scheduler._step_count=2
    loader=torch.Generator().manual_seed(82)
    rng=rng_snapshot([torch.tensor([1,2],dtype=torch.uint8),torch.tensor([3,4],dtype=torch.uint8)])
    rng['loader_generator']=loader.get_state()
    meta=dict(seed=20261007,manifest_sha256=manifest,epoch_completed=1,at_epoch_boundary=True,
              global_step=2758,scheduler_last_epoch=[1],lr_hex=[g['lr'].hex() for g in opt.param_groups])
    with path.open('xb') as stream:
        torch.save(dict(state_dict=model.state_dict(),optimizer_states=[opt.state_dict()],
                        lr_schedulers=[scheduler.state_dict()],global_step=2758,epoch=0,
                        cl89_meta=meta,cl89_rng=rng),stream)

def snapshot():
    return fingerprint([model.state_dict(),opt.state_dict(),schedule.state_dict(),rng_snapshot(simulated),
                        generator.get_state(),keys,first,epoch,step,id(loader.sampler.data_source),loader.batch_sampler.batch_size,loader.drop_last,
                        [id(p) for g in opt.param_groups for p in g['params']],dataset.identity_rows])

def perform():
    guard=Exact(path,sha,layout,manifest,1,2758,2)
    guard.loader(generator)
    guard.global_rng(simulated)
    states=guard.live(model,opt,schedule,step,1,'32-true',scaler)
    prefix=guard.prefix(loader,epoch,0,first,current_manifest,ORDER07,frozen)
    return states,prefix

make()
sha=hashlib.sha256(path.read_bytes()).hexdigest()
print('CPU synthetic checkpoint',sha,'CUDA simulated only',flush=True)
cases={'match':None,'weight':'model/weight','buffer':'model/marker','groups':'group order',
       'mapped slot':'slot/weight/exp_avg','counter':'slot/weight/step','rate':'lr/0',
       'scheduler':'scheduler','progress':'progress','amp':'AMP','python':'python',
       'numpy':'numpy','torch':'torch','loader':'loader_generator','device0':'cuda/0',
       'device1':'cuda/1','missing':'missing slot/weight','epoch':'epoch','manifest':'manifest',
       'key':'key/319','missing key':'prefix length','first':'first IDs','short':'first IDs'}
for name,expected in cases.items():
    source=torch.load(path,map_location='cpu',weights_only=False)
    model,opt,schedule=objects()
    model.load_state_dict(source['state_dict'])
    opt.load_state_dict(source['optimizer_states'][0])
    schedule.load_state_dict(source['lr_schedulers'][0])
    rng=source['cl89_rng']
    simulated=rng['cuda']
    generator=torch.Generator()
    generator.set_state(rng['loader_generator'])
    keys=[('fixture',str(i)) for i in range(320)]
    dataset=SimpleNamespace(data_loaded_keys=keys,identity_rows=[dict(root_id=r,record_key=k) for r,k in keys])
    loader=torch.utils.data.DataLoader(SimpleNamespace(dataset=dataset),batch_size=64,shuffle=False,generator=generator)
    random.setstate(rng['python'])
    np.random.set_state(rng['numpy'])
    torch.set_rng_state(rng['torch'])
    first=list(range(64))
    epoch,step,scaler,current_manifest=2,2758,None,manifest
    slot=opt.state[model.weight]
    if name=='weight':
        with torch.no_grad():
            model.weight[0,0]+=1
    elif name=='buffer': model.marker[0]+=1
    elif name=='groups': opt.param_groups.reverse()
    elif name=='mapped slot': slot['exp_avg']=opt.state[model.bias]['exp_avg']
    elif name=='counter': slot['step']+=1
    elif name=='rate': opt.param_groups[0]['lr']=0.003
    elif name=='scheduler': schedule.last_epoch+=1
    elif name=='progress': step+=1
    elif name=='amp': scaler=SimpleNamespace(state_dict=lambda:{'scale':128})
    elif name=='python': random.seed(123)
    elif name=='numpy': np.random.seed(123)
    elif name=='torch': torch.set_rng_state(torch.Generator().manual_seed(123).get_state())
    elif name=='loader': generator.manual_seed(123)
    elif name=='device0': simulated[0][0]+=1
    elif name=='device1': simulated[1][0]+=1
    elif name=='missing': del slot['step']
    elif name=='epoch': epoch+=1
    elif name=='manifest': current_manifest='0'*64
    elif name=='key': keys[319]=keys[318]
    elif name=='missing key': keys.pop()
    elif name=='first': first[0]=1
    elif name=='short': first.pop()
    before=snapshot()
    reason=None
    try:
        states,prefix=perform()
    except Mismatch as exc:
        reason=str(exc)
    if snapshot()!=before or reason!=expected:
        raise RuntimeError((name,reason,expected,'check unchanged state'))
    if name=='match':
        with (directory/'match.json').open('x') as f:
            json.dump(dict(states=states,prefix=prefix),f,indent=2)
    print(name,reason or 'MATCH', 'unchanged',before,flush=True)
print('PASS',len(cases),'cases',flush=True)
