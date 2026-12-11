"""Shared action-wise MLP and scene-equal objectives. No downstream forward."""
import os
os.environ.setdefault('CUBLAS_WORKSPACE_CONFIG',':4096:8')
from pathlib import Path
import json,hashlib
import numpy as np
import torch
import torch.nn.functional as F
from shared_ranker import ranker
ROOT=Path(__file__).absolute().parent
INPUT=ROOT/'inputs';RESULT=ROOT/'results'
def read(q):return json.loads(Path(q).read_text(encoding='utf-8'))
def write(q,value):
    q=Path(q);q.parent.mkdir(parents=True,exist_ok=True);tmp=q.with_suffix(q.suffix+'.partial')
    tmp.write_text(json.dumps(value,indent=2),encoding='utf-8');tmp.replace(q)
def sha(q):return hashlib.sha256(Path(q).read_bytes()).hexdigest()
def npz(q):
    with np.load(q,allow_pickle=False) as z:return {k:z[k] for k in z.files}
def save_npz(q,**values):
    q=Path(q);q.parent.mkdir(parents=True,exist_ok=True)
    with q.open('wb') as f:np.savez_compressed(f,**values)
def commit(q,files,**extra):write(q,dict(files={str(p.relative_to(ROOT)):sha(p) for p in files},**extra))
def verify(q):
    r=read(q)
    for name,h in r['files'].items():assert sha(ROOT/name)==h
    return r
def contract():return hashlib.sha256(''.join(sha(ROOT/q) for q in ['plan.json','execution.json','engine.py','worker.py','shared_ranker.py']) .encode()).hexdigest()
def gain(model,sid):
    q=INPUT/'gains'/model/(sid+'.npz');assert sha(q) in read(q.with_suffix('.json'))['files'].values()
    return npz(q)
def subset(score,n,k):
    assert len(score)==k*(n-k) and np.isfinite(score).all()
    if not len(score) or score.max()<=0:return None,list(range(k))
    ix=int(score.argmax());o,col=divmod(ix,n-k);s=sorted(set(range(k))-{o}|{k+col})
    assert len(s)==len(set(s))==k
    return ix,s
def setup(device):
    torch.set_num_threads(4);torch.backends.cuda.matmul.allow_tf32=False
    torch.backends.cudnn.allow_tf32=False;torch.backends.cudnn.benchmark=False
    torch.use_deterministic_algorithms(True)
    if device=='cuda':assert torch.cuda.is_available()
def initialize(seed,fold,device,plan):
    torch.manual_seed(seed+fold)
    # Initialization is created on CPU exactly as the shared original ranker.
    m=ranker().to(device);assert sum(p.numel() for p in m.parameters())==14321
    opt=torch.optim.AdamW(m.parameters(),lr=plan['lr'],weight_decay=plan['WD'])
    return m,opt,np.random.default_rng(seed+fold)
class SceneBatch:
    def __init__(self,paths,model,device,allowed_gain_ids=None,plan=None):
        self.ids=[sid for sid,_ in paths];self.count=len(paths);self.device=device
        xs=[npz(q)['X'] for _,q in paths];self.lengths=[len(x) for x in xs]
        assert all(x.dtype==np.float32 and x.shape[1]==184 and np.isfinite(x).all() for x in xs)
        self.maxn=max(self.lengths,default=0);offset=np.r_[0,np.cumsum(self.lengths)]
        self.x=torch.from_numpy(np.concatenate(xs)).to(device)
        index=np.zeros((self.count,self.maxn),np.int64);mask=np.zeros_like(index,dtype=bool)
        for i,n in enumerate(self.lengths):index[i,:n]=np.arange(offset[i],offset[i+1]);mask[i,:n]=True
        self.index=torch.from_numpy(index).to(device);self.mask=torch.from_numpy(mask).to(device)
        self.g=None
        if allowed_gain_ids is not None:
            assert set(self.ids)<=set(allowed_gain_ids)
            gg=np.zeros(index.shape,np.float32)
            for i,(sid,n) in enumerate(zip(self.ids,self.lengths)):
                d=gain(model,sid)['D'].ravel().astype(np.float32);assert len(d)==n;gg[i,:n]=d
            self.g=torch.from_numpy(gg).to(device)
            logits=torch.cat([torch.zeros((self.count,1),device=device),self.g/plan['target_temperature_m']],1)
            self.listmask=torch.cat([torch.ones((self.count,1),dtype=torch.bool,device=device),self.mask],1)
            self.q=logits.masked_fill(~self.listmask,-torch.inf).softmax(1)
            x=(-self.g).clamp_min(0);self.risk=x.square()/(plan['risk_scale_m']+x)
    def scores(self,m):return m(self.x)[self.index]
    def loss(self,m,objective,rng,plan):
        score=self.scores(m);assert self.g is not None
        if objective=='A':
            valid=(self.g.abs()>plan['epsilon_m'])&self.mask
            bce=(F.binary_cross_entropy_with_logits(score,(self.g>0).float(),reduction='none')*valid).sum(1)/valid.sum(1).clamp_min(1)
            ia=np.zeros((self.count,plan['pairs']),np.int64);ib=np.zeros_like(ia)
            for i,n in enumerate(self.lengths):
                if n:ia[i]=rng.integers(0,n,size=plan['pairs']);ib[i]=rng.integers(0,n,size=plan['pairs'])
            ia=torch.from_numpy(ia).to(self.device);ib=torch.from_numpy(ib).to(self.device)
            dg=self.g.gather(1,ia)-self.g.gather(1,ib);keep=dg.abs()>plan['epsilon_m']
            rank=(F.softplus(-dg.sign()*(score.gather(1,ia)-score.gather(1,ib)))*keep).sum(1)/keep.sum(1).clamp_min(1)
            return (2*bce+rank).mean()
        logits=torch.cat([torch.zeros((self.count,1),device=self.device),score/plan['score_temperature']],1)
        logits=logits.masked_fill(~self.listmask,-torch.inf);logp=logits.log_softmax(1)
        ce=-(self.q*logp.masked_fill(~self.listmask,0)).sum(1)
        if objective=='C':ce=ce+plan['risk_lambda_per_m']*(logp.exp()[:,1:]*self.risk).sum(1)
        else:assert objective=='B'
        return ce.mean()
    def arrays(self,m):
        with torch.inference_mode():a=self.scores(m).cpu().numpy()
        return {sid:a[i,:n].copy() for i,(sid,n) in enumerate(zip(self.ids,self.lengths))}
def train_step(m,opt,rng,batch,objective,plan):
    m.train();opt.zero_grad();loss=batch.loss(m,objective,rng,plan)
    loss.backward();torch.nn.utils.clip_grad_norm_(m.parameters(),plan['clip']);opt.step()
    return loss
