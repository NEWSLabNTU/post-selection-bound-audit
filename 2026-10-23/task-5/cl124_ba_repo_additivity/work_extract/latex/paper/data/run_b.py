import numpy as np, pandas as pd, json, time
from load import *
from sklearn.ensemble import HistGradientBoostingClassifier as HGB
from sklearn.model_selection import KFold, GroupKFold
from sklearn.metrics import roc_auc_score
EPS=1e-5
def load_fold(m,f,part,sids):
    out={}
    for s in sids:
        r=scene(m,f,part,s)
        if r is not None: out[s]=r
    return out
def stack(d):
    xs=[];ys=[];gs=[]
    for k,(x,D) in d.items():
        msk=np.abs(D)>EPS; xs.append(x[msk]); ys.append(D[msk]>0); gs+= [k]*msk.sum()
    return np.vstack(xs),np.concatenate(ys),np.array(gs)
res={}
t0=time.time()
# ---------- B1 leakage all folds ----------
rows=[]
for m in ['SF','WF']:
  for f in range(5):
    tr,te=split(f); d=load_fold(m,f,'train',tr); x,y,g=stack(d)
    for scheme,cv in [('action_random',KFold(5,shuffle=True,random_state=0)),('scene_grouped',GroupKFold(5))]:
        aucs=[]
        for a,b in cv.split(x,y,g):
            clf=HGB(random_state=0).fit(x[a],y[a]); aucs.append(roc_auc_score(y[b],clf.predict_proba(x[b])[:,1]))
        rows.append(dict(model=m,fold=f,scheme=scheme,auc=np.mean(aucs)))
    print('leak',m,f,round(time.time()-t0),flush=True)
pd.DataFrame(rows).to_csv('b1_leakage.csv',index=False)
# ---------- B2 heuristics + B4 additive ----------
rows=[];add=[]
for m in ['SF','WF']:
  Kk=K[m]
  for f in range(5):
    tr,te=split(f)
    for s in te:
        D=gains(m,s)
        if D.size==0:
            for h in ['H1_nearest_for_farthest','H2_predicted_closing']: rows.append(dict(model=m,method=h,fold=f,sid=s,U=0.0,top1=np.nan,pct=np.nan))
            continue
        x=X(m,f,'test',s); Dv=D.ravel(); Nm=D.shape[1]
        cand={'H1_nearest_for_farthest':(Kk-1)*Nm+0,'H2_predicted_closing':int(np.argmax(x[:,132]-x[:,148]))}
        for h,j in cand.items():
            rows.append(dict(model=m,method=h,fold=f,sid=s,U=Dv[j],top1=float(Dv[j]>=Dv.max()-1e-12),pct=(Dv<=Dv[j]).mean()))
        # additive decomposition
        if D.shape[0]>1 and D.shape[1]>1:
            fit=D.mean(1,keepdims=True)+D.mean(0,keepdims=True)-D.mean()
            sst=((D-D.mean())**2).sum(); r2=1-((D-fit)**2).sum()/sst if sst>0 else np.nan
            ro=((D.mean(1)-D.mean())**2).sum()*D.shape[1]/sst; ci=((D.mean(0)-D.mean())**2).sum()*D.shape[0]/sst
            add.append(dict(model=m,sid=s,R2=r2,share_o=ro,share_i=ci,shape=str(D.shape)))
pd.DataFrame(rows).to_csv('b2_heuristics.csv',index=False); pd.DataFrame(add).to_csv('b4_additive.csv',index=False)
print('heur done',round(time.time()-t0),flush=True)
# ---------- B3 learning curve GBDT ----------
sp=pd.read_csv('/home/claude/paper/data/e3_selected_params.csv')
rows=[]
for m in ['SF','WF']:
  for f in range(5):
    tr,te=split(f); dtr=load_fold(m,f,'train',tr); dte=load_fold(m,f,'test',te)
    p=json.loads(sp[(sp.model==m)&(sp.method=='GBDT')&(sp.fold==f)].params.iloc[0])
    xt,yt,gt=stack(dte); keys=[k for k in dtr]
    for n in [20,40,60,80]:
        reps=1 if n==80 else 5
        for r in range(reps):
            rng=np.random.default_rng(1000*n+r); sub=keys if n==80 else list(rng.choice(keys,size=min(n,len(keys)),replace=False))
            x,y,_=stack({k:dtr[k] for k in sub})
            clf=HGB(max_iter=300,early_stopping=False,random_state=0,**p).fit(x,y)
            auc=roc_auc_score(yt,clf.predict_proba(xt)[:,1])
            for s in te:
                if s in dte:
                    xs,D=dte[s]; pr=clf.predict_proba(xs)[:,1]; j=int(np.argmax(pr)); U=D[j] if pr[j]>0.5 else 0.0
                    msk=np.abs(D)>EPS; yy=D[msk]>0
                    wa=roc_auc_score(yy,pr[msk]) if yy.min()!=yy.max() else np.nan
                else: U=0.0; wa=np.nan
                rows.append(dict(model=m,fold=f,n=n,rep=r,sid=s,U=U,wauc=wa,fold_auc=auc))
    print('lc',m,f,round(time.time()-t0),flush=True)
pd.DataFrame(rows).to_csv('b3_learning_curve.csv',index=False)
print('all done',round(time.time()-t0))
