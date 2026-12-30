"""One local 28C synthetic run. No path/data options. Print no held student descriptions."""
import os,sys,hashlib,json,time
from datetime import datetime,timezone
from pathlib import Path
for k in ('OPENBLAS_NUM_THREADS','MKL_NUM_THREADS','BLIS_NUM_THREADS','OMP_NUM_THREADS','NUMEXPR_NUM_THREADS'):
    os.environ[k]='1'
D=Path(__file__).resolve().parent
sys.path.insert(0,str(D))
import numpy as np
import student28c as m
import check28c as c
from sample28c import N,COUNT,WORLDS,SEEDS,R,build,sha
def now():
    return datetime.now(timezone.utc).isoformat()
def digest(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()
def bind():
    pins=json.loads((R/'pins28c.json').read_text(encoding='utf-8'))
    for p,h in pins.items():c.ck('pin '+p,digest(D/p),h)
    return pins
def archive(p,**fields):
    with p.open('xb') as fp:np.savez(fp,**fields)
    print('archive',p.name,digest(p),flush=True)
def one(data,w,k):
    x,s,u=build(data,w,k)
    tier,fold=data['speed'],data['fold']
    om=m.bank(x.shape[1])
    memo={}; logs=[]
    out=np.empty_like(u)
    weighted=np.empty_like(u); base=np.empty_like(u); reinsert=np.empty_like(u)
    weights=np.empty((5,2,2))
    for a in range(5):
        ix=fold==a; train=~ix
        p=np.empty_like(u)
        for f in range(5):
            pred,trace=m.student(x,s,fold,a,f,om,memo)
            p[fold==f]=pred
            logs.append(trace)
        def coeff(truth):
            return np.stack([m.weights(truth[train],z[train],tier[train]) for z in (s,p)])
        weights[a]=coeff(u)
        v,j=weights[a]
        out[ix]=p[ix]
        base[ix]=m.put(v,s[ix],tier[ix])
        weighted[ix]=m.put(j,p[ix],tier[ix])
        reinsert[ix]=m.put(v,p[ix],tier[ix])
        if a==0:
            perturbed=u.copy();perturbed[ix]=53.
            c.ck('P6 outer truth masked in weight fit',sha(coeff(perturbed)),sha(weights[a]))
            altered=s.copy();altered[ix]=0.
            cp,_=m.student(x,altered,fold,a,a,om,memo)
            c.ck('P11 erased eval S, unchanged J',sha(m.put(j,cp,tier[ix])),sha(weighted[ix]))
        print('fold finished',w,k,a,now(),flush=True)
    c.traces(logs,fold,x,s)
    c.ck('symmetric fits',len(memo),15)
    c.ck('P8 teacher exact two groups',c.near(weights[:,0,:],1.),True)
    c.ck('P8 finite nonnegative',bool(np.isfinite(weights).all() and (weights>=0).all()),True)
    b=m.error(u,0.);v=m.error(u,base);j=m.error(u,weighted);f=m.error(u,reinsert)
    c.ck('P11 F triangle',bool(np.all((f-v)<=m.error(reinsert,base)+1.e-8)),True)
    err=np.stack([b,v,j,f],axis=1)
    mse=np.column_stack([np.mean(s**2,axis=(1,2)),np.mean((s-out)**2,axis=(1,2))])
    target=R/('%s_%d.npz'%(w,k))
    archive(target,prediction=out,weights=weights,errors=err,mse=mse)
    with np.load(target,allow_pickle=False) as rec:
        p=rec['prediction'];vw,jw=rec['weights'].transpose(1,0,2)
        c.ck('P11 stored student',sha(p),sha(out))
        for row in logs:
            if row['a']==row['f']:c.ck('P11 bytes via outer row',sha(p[fold==row['a']]),row['pred'])
        av=vw[fold,(tier>2).astype(int)][:,None,None]
        aj=jw[fold,(tier>2).astype(int)][:,None,None]
        compare=np.column_stack([np.sqrt(np.sum((u-z)**2,axis=2)).mean(1)
            for z in (0.,s*av,p*aj,p*av)])
        c.ck('P11 direct errors B V J F',c.near(rec['errors'],compare),True)
        c.ck('P11 independent MSE',c.near(rec['mse'],np.column_stack(
            [np.sum(z*z,axis=(1,2))/60. for z in (s,s-p)])),True)
    tr=R/('selection_%s_%d.json'%(w,k))
    with tr.open('x',encoding='utf-8') as fp:json.dump(logs,fp,sort_keys=True,allow_nan=False)
    print('trace',tr.name,digest(tr))
    return np.column_stack([err,mse])
def summarize(rows,idx,w):
    c.ck('P12 three replicas and all windows',rows.shape,(3,4000,6))
    b,v,j,f,zero,imit=rows.mean(0).T
    effects=np.column_stack([b-v,b-j,j-v,f-v,j-f,zero,imit])
    mean=effects.mean(0)
    a,e,d,g,ref,z,loss=map(float,mean)
    c.ck('P12 full scene contrasts',c.near([a-e,ref+g],[d,d]),True)
    c.ck('P12 A positive control construction' if w=='binary' else 'P12 finite fields',
         c.near(a,2.5) if w=='binary' else bool(np.isfinite(mean).all()),True)
    boot=np.empty((COUNT,7))
    for t in range(0,COUNT,50):
        boot[t:t+50]=effects[idx[t:t+50]].mean(axis=1)
    # Independently reduce from replica errors by scene multiplicities.
    raw=rows.sum(0)/3.
    direct=[]
    for t in range(COUNT):
        b0,v0,j0,f0,z0,i0=np.bincount(idx[t],minlength=N)@raw/N
        direct.append([b0-v0,b0-j0,j0-v0,f0-v0,j0-f0,z0,i0])
    c.ck('P12 independent all draws',c.near(boot,direct),True)
    c.ck('P12 all D and reinsertion identities',
        c.near(boot[:,2],boot[:,0]-boot[:,1]) and c.near(boot[:,2],boot[:,3]+boot[:,4]),True)
    c.ck('P12 MSE reference >0',z>0.,True)
    archive(R/('scene_'+w+'.npz'),point=mean,contrasts=effects,paired=boot)
    lo,hi=np.quantile(boot[:,2:4],[.025,.975],axis=0,method='linear')
    return dict(A=a,E=e,D=d,F_minus_V=g,J_minus_F=ref,recovery=e/a if a>0. else None,
                mse_zero=z,mse_student=loss,mse_drop=1.-loss/z,
                D_paired=[float(lo[0]),float(hi[0])],FV_paired=[float(lo[1]),float(hi[1])])
def main():
    print('START',now(),sys.version.split()[0],np.__version__,flush=True)
    pins=bind()
    with np.load(R/'sample28c.npz',allow_pickle=False) as sample:
        data={k:sample[k] for k in sample.files}
    c.fixture(data);c.internal()
    print('ENGINEERING_CASES_DONE',now(),flush=True)
    metrics={}
    for w in WORLDS:
        rows=np.stack([one(data,w,k) for k in range(len(SEEDS))])
        metrics[w]=summarize(rows,data['draws'],w)
        if w=='binary':
            pc=metrics[w]
            status=m.decision(pc['A'],pc['E'])
            print('CONTROL',status,now(),flush=True)
        print('WORLD_DONE',w,now(),flush=True)
    c.ck('pins unchanged',bind()==pins,True)
    release=dict(control=status,synthetic_only=True,
                 positive={k:pc[k] for k in ('A','E','recovery','mse_zero','mse_student','mse_drop')},
                 descriptions=metrics if status=='PASS' else 'HELD')
    text=json.dumps(release,sort_keys=True,allow_nan=False)
    with (R/'result28c.json').open('x',encoding='utf-8') as f:f.write(text+'\n')
    print('result',text,flush=True)
    print('result digest',digest(R/'result28c.json'))
    print('ENGINEERING END',now(),flush=True)
if __name__=='__main__':main()
