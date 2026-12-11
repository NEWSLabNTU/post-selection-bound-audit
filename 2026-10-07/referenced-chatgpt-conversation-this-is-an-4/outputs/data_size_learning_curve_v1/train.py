"""Unchanged A objective; strict group-restricted gains and nested stopping."""
import os,sys,time,functools
os.environ['CUBLAS_WORKSPACE_CONFIG']=':4096:8'
os.environ['OMP_NUM_THREADS']='2';os.environ['MKL_NUM_THREADS']='2'
from common import *
import numpy as np,torch
import torch.nn.functional as F
from shared_ranker import ranker
@functools.lru_cache(maxsize=None)
def meta(name,sid):
 d=read(ROOT/'feature_index'/name/(sid+'.json'))
 assert set(d)=={'scene_id','group','city','model','N','K','actions','files'},'Outcome field entered fit metadata'
 return d
@functools.lru_cache(maxsize=None)
def feature(name,sid,f):
 p=ROOT/'data'/name/sid/f'features{f}.npz';assert sha(p)==meta(name,sid)['files'][p.name];return npz(p)['X']
@functools.lru_cache(maxsize=None)
def cached_gain(name,sid):
 p=ROOT/'data'/name/sid/'gains.npz';assert sha(p)==meta(name,sid)['files'][p.name];return npz(p)['D']
def allowed_gain(name,sid,allowed):
 assert sid in allowed,'Outer gain attempted during fitting';return cached_gain(name,sid)
def ids_for(groups,plan):return sorted(q['scene_id'] for q in plan['queue'] if q['group'] in set(groups))
class Batch:
 def __init__(self,name,ids,f,allowed=None):
  self.name=name;self.ids=[sid for sid in ids if meta(name,sid)['actions']];self.lengths=[meta(name,sid)['actions'] for sid in self.ids]
  assert self.ids,'Training domain has no legal swap windows'
  self.x=torch.from_numpy(np.concatenate([feature(name,sid,f) for sid in self.ids])).to('cuda')
  maximum=max(self.lengths);index=np.zeros((len(self.ids),maximum),np.int64);mask=np.zeros_like(index,dtype=bool);offset=0
  for i,n in enumerate(self.lengths):index[i,:n]=np.arange(offset,offset+n);mask[i,:n]=True;offset+=n
  self.index=torch.from_numpy(index).to('cuda');self.mask=torch.from_numpy(mask).to('cuda');self.g=None
  if allowed is not None:
   gs=np.zeros(index.shape,np.float32)
   for i,(sid,n) in enumerate(zip(self.ids,self.lengths)):gs[i,:n]=allowed_gain(name,sid,allowed).astype(np.float32)
   self.g=torch.from_numpy(gs).to('cuda')
 def scores(self,m):return m(self.x)[self.index]
 def loss(self,m,rng,p):
  score=self.scores(m);g=self.g;valid=(g.abs()>p['epsilon'])&self.mask
  bce=(F.binary_cross_entropy_with_logits(score,(g>0).float(),reduction='none')*valid).sum(1)/valid.sum(1).clamp_min(1)
  ia=np.empty((len(self.ids),p['pairs']),np.int64);ib=np.empty_like(ia)
  for i,n in enumerate(self.lengths):ia[i]=rng.integers(0,n,p['pairs']);ib[i]=rng.integers(0,n,p['pairs'])
  ia=torch.from_numpy(ia).to('cuda');ib=torch.from_numpy(ib).to('cuda');dg=g.gather(1,ia)-g.gather(1,ib);keep=dg.abs()>p['epsilon']
  rank=(F.softplus(-dg.sign()*(score.gather(1,ia)-score.gather(1,ib)))*keep).sum(1)/keep.sum(1).clamp_min(1)
  return (2*bce+rank).mean()
 def arrays(self,m):
  with torch.inference_mode():s=self.scores(m).cpu().numpy()
  return {sid:s[i,:n].copy() for i,(sid,n) in enumerate(zip(self.ids,self.lengths))}
def decision_row(name,sid,score,allowed=None):
 info=meta(name,sid);row=dict(scene_id=sid,group=info['group'],action_index=int(score.argmax()) if len(score) and score.max()>0 else None)
 if allowed is not None:
  d=allowed_gain(name,sid,allowed);idx=row['action_index'];u=0. if idx is None else float(d[idx]);g1=max(0.,float(d.max())) if len(d) else 0.
  oracle=None
  if g1>1e-5:
   from scipy.stats import rankdata
   oracle=float(100*(rankdata(-score)[d>=d.max()-1e-5].mean()-1)/max(1,len(score)-1))
  row.update(U=u,G1=g1,oracle_percentile=oracle,regret=g1-u,catastrophic=u<-.5,executed=idx is not None)
 return row
def main(stage):
 verify_registration();p=read(ROOT/'plan.json');assert all(read(ROOT/(n+'_data_complete.json'))['passed'] for n in p['models']);assert read(ROOT/'TESTS.json')['passed']
 assert read(ROOT/'feature_index_complete.json')['passed']
 assert torch.cuda.is_available();torch.set_num_threads(p['threads']);torch.use_deterministic_algorithms(True);torch.backends.cuda.matmul.allow_tf32=False;torch.backends.cudnn.allow_tf32=False
 choices=read(ROOT/'selected_steps.json') if stage=='refit' else None;done=[];contract=sha(ROOT/'REGISTRATION.json')
 for name in p['models']:
  for f in range(5):
   split=p['outer_splits'][str(f)]
   for size in p['sizes']:
    design=split['sizes'][str(size)];alltrain=set(design['train']);outertest=set(split['test']);assert not alltrain&outertest
    for inner in range(4) if stage=='inner' else [None]:
     val=set(design['inner_validation'][inner]) if inner is not None else outertest;tr=alltrain-val if inner is not None else alltrain
     train=ids_for(tr,p);validation=ids_for(val,p);allowed=set(train)|set(validation) if inner is not None else set(train)
     assert not set(train)&set(validation)
     if inner is not None:assert not ({q['group'] for q in p['queue'] if q['scene_id'] in allowed}&outertest)
     tb=vb=None
     for seed in p['seeds']:
      out=ROOT/'results'/stage/name/str(f)/str(size)/(str(inner) if inner is not None else 'all')/str(seed)
      if (out/'complete.json').exists():assert read(out/'complete.json')['contract']==contract;done.append([name,f,size,inner,seed]);continue
      if tb is None:tb=Batch(name,train,f,set(train));vb=Batch(name,validation,f) if any(meta(name,s)['actions'] for s in validation) else None
      torch.manual_seed(seed+f);m=ranker().to('cuda');assert sum(v.numel() for v in m.parameters())==14321
      opt=torch.optim.AdamW(m.parameters(),lr=p['lr'],weight_decay=p['WD']);rng=np.random.default_rng(seed+f);rows=[];train_rows=[];losses=[];files=[];started=time.time()
      step=1000 if inner is not None else next(c['step'] for c in choices['choices'] if (c['model'],c['fold'],c['size'])==(name,f,size))
      checkpoints=p['checkpoints'] if inner is not None else [step]
      for update in range(1,step+1):
       m.train();opt.zero_grad(set_to_none=True);loss=tb.loss(m,rng,p);assert bool(torch.isfinite(loss));loss.backward();torch.nn.utils.clip_grad_norm_(m.parameters(),p['clip']);opt.step()
       if update%50==0:losses.append([update,float(loss.detach().cpu())])
       if update not in checkpoints:continue
       m.eval();folder=out/str(update);folder.mkdir(parents=True,exist_ok=True);checkpoint=folder/'ranker.pt';torch.save(dict(state_dict={k:v.detach().cpu() for k,v in m.state_dict().items()},updates=update),checkpoint);files.append(checkpoint)
       arrays=vb.arrays(m) if vb is not None else {}
       for sid in validation:
        score=arrays.get(sid,np.empty(0,np.float32));r=decision_row(name,sid,score,allowed if inner is not None else None);r.update(step=update,seed=seed,model=name,fold=f,size=size,inner=inner);rows.append(r)
       if inner is not None:
        for sid,score in tb.arrays(m).items():
         r=decision_row(name,sid,score,set(train));r.update(step=update);train_rows.append(r)
       print('CHECKPOINT',stage,name,f,size,inner,seed,update,'seconds',round(time.time()-started,1),flush=True)
      write(out/'decisions.json',rows);write(out/'train_diagnostics.json',train_rows);write(out/'loss_curve.json',losses)
      for n in ['decisions.json','train_diagnostics.json','loss_curve.json']:files.append(out/n)
      write(out/'complete.json',dict(contract=contract,model=name,fold=f,size=size,inner=inner,seed=seed,step=step,epochs=step,train_groups=sorted(tr),validation_groups=sorted(val),train_ids=train,validation_ids=validation,legal_train_windows=len(tb.ids),all_train_windows=len(train),legal_actions=sum(tb.lengths),action_exposures=sum(tb.lengths)*step,normalization='LayerNorm only',fixed_external_donor=f,outer_test_labels_accessed=False,full_batch=True,updates=step,seconds=time.time()-started,files={str(q.relative_to(ROOT)):sha(q) for q in files}))
      del m,opt;torch.cuda.empty_cache();done.append([name,f,size,inner,seed]);write(ROOT/(stage+'_progress.json'),dict(completed=len(done),total=360 if stage=='inner' else 90,last=done[-1],status='running'))
     del tb,vb;torch.cuda.empty_cache()
 write(ROOT/(stage+'_complete.json'),dict(passed=True,trajectories=len(done),outer_test_labels_accessed=False,CUDA=True))
if __name__=='__main__':main(sys.argv[1])
