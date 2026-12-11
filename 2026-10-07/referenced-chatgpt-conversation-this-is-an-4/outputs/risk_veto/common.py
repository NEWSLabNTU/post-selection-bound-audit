from pathlib import Path
import sys,os,json,hashlib
os.environ['CUDA_VISIBLE_DEVICES']=''
os.environ['OMP_WAIT_POLICY']='PASSIVE';os.environ['KMP_BLOCKTIME']='0'
ROOT=Path(__file__).absolute().parent
BASE=ROOT.parent/'selector_listwise_v1' if (ROOT.parent/'selector_listwise_v1').exists() else ROOT.parent/'listwise_objective'
sys.path.insert(0,str(BASE))
import engine as e
from engine import npz,save_npz,write,read,sha,initialize,setup,SceneBatch,subset,train_step,ranker
import numpy as np
import torch
import torch.nn.functional as F
INPUT=BASE/'inputs';RESULT=ROOT/'results'
PLAN=read(ROOT/'plan.json');OLD=read(BASE/'plan.json');PANEL=read(INPUT/'panel.json')
def contract():
    return hashlib.sha256(''.join(sha(ROOT/n) for n in PLAN['contract_files']).encode()).hexdigest()
def commit(path,files,**extra):
    write(path,dict(files={str(q.relative_to(ROOT)):sha(q) for q in files},contract=contract(),**extra))
def verify(path):
    r=read(path);assert r['contract']==contract()
    for n,h in r['files'].items():assert sha(ROOT/n)==h
    return r
def groups(f):return [x['predict_ids'] for x in PANEL['splits'][str(f)]['inner']]
def gain(name,sid):return e.gain(name,sid)['D'].ravel()
def weight(ids,name):
    values=[]
    for sid in ids:
        d=gain(name,sid);values.append(float(np.mean(d<-.5)) if len(d) else 0.)
    p=float(np.mean(values));assert np.isfinite(p)
    return min(20.,max(1.,(1-p)/p)) if p>0 else 1.,p
def loss(m,b,kind,w):
    if kind=='B':return b.loss(m,'B',None,OLD)
    logits=b.scores(m);y=(b.g<-.5).float()
    value=F.binary_cross_entropy_with_logits(logits,y,reduction='none',pos_weight=torch.tensor(w))
    return ((value*b.mask).sum(1)/b.mask.sum(1).clamp_min(1)).mean()
def scalar_loss(score,d,w):
    x=torch.as_tensor(score);y=torch.as_tensor(d<-.5,dtype=torch.float32)
    return float(F.binary_cross_entropy_with_logits(x,y,pos_weight=torch.tensor(w))) if len(d) else 0.
def train(kind,model,f,seed,trainpaths,valpaths,checkpoints,out,metadata):
    if (out/'complete.json').exists():return verify(out/'complete.json')
    tb=SceneBatch(trainpaths,model,'cpu',[sid for sid,_ in trainpaths],OLD)
    vb=SceneBatch(valpaths,model,'cpu');w,p=weight(tb.ids,model)
    m,opt,rng=initialize(seed,f,'cpu',OLD);files=[];rows=[]
    constant=kind=='risk' and p==0
    logit=float(np.log(1/(2+sum(tb.lengths)-1))) if constant else None
    for update in range(1,max(checkpoints)+1):
        if not constant:
            m.train();opt.zero_grad();v=loss(m,tb,kind,w);v.backward()
            torch.nn.utils.clip_grad_norm_(m.parameters(),OLD['clip']);opt.step()
        if update not in checkpoints:continue
        m.eval();folder=out/str(update);folder.mkdir(parents=True,exist_ok=True)
        q=folder/'model.pt';torch.save(dict(state_dict=m.state_dict(),constant_logit=logit,updates=update),q);files.append(q)
        for part,batch in [('val',vb),('train',tb)]:
            scores={sid:np.full(n,logit,np.float32) for sid,n in zip(batch.ids,batch.lengths)} if constant else batch.arrays(m)
            for sid,score in scores.items():
                q=folder/part/(sid+'.npz');save_npz(q,scores=score);files.append(q)
                if metadata.get('allow_validation_labels',True) or part=='train':
                    d=gain(model,sid);ix,_=subset(score,PANEL['native_N'][model][sid],OLD['K'][model]) if kind=='B' else (None,None)
                    rows.append(dict(step=update,part=part,scene_id=sid,U=0. if ix is None else float(d[ix]),risk_loss=scalar_loss(score,d,w) if kind=='risk' else None))
    q=out/'metrics.json';write(q,rows);files.append(q)
    commit(out/'complete.json',files,kind=kind,model=model,fold=f,seed=seed,train_ids=tb.ids,validation_ids=vb.ids,positive_weight=w,scene_equal_prevalence=p,constant_fallback=constant,**metadata)
    print('TRAIN_COMPLETE',kind,model,f,seed,str(out.relative_to(RESULT)),flush=True)
