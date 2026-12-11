import pandas as pd, numpy as np
from scipy.stats import trim_mean, binomtest
ps=pd.read_csv('/home/claude/paper/data/per_scene_U.csv')[['model','method','fold','sid','U','J0','G1']]
h=pd.read_csv('b2_heuristics.csv')
G=ps[ps.method=='oracle'][['model','sid','G1','J0']]
h=h.merge(G,on=['model','sid'])
allp=pd.concat([ps,h[['model','method','fold','sid','U','J0','G1']]])
allp['Umm']=allp.U*1e3; allp['Gmm']=allp.G1*1e3
rnd=allp[allp.method=='random_swap'][['model','sid','Umm']].rename(columns={'Umm':'Rmm'})
allp=allp.merge(rnd,on=['model','sid'])
# percentile of chosen action (learners) from scores
sc=pd.read_csv('/home/claude/paper/data/outer_action_scores_v2.csv')
pct=[]
for (m,me,s),g in sc.groupby(['model','method','sid']):
    j=g.score.values.argmax(); d=g.D.values; pct.append(dict(model=m,method=me,sid=s,pct=(d<=d[j]).mean()))
pct=pd.concat([pd.DataFrame(pct),h[['model','method','sid','pct']]])
B=2000; tm=lambda v: trim_mean(v,0.1)
def ci(x,stat):
    rng=np.random.default_rng(0); n=len(x)
    v=[stat(x[rng.integers(0,n,n)]) for _ in range(B)]; return np.percentile(v,[2.5,97.5])
order=['LR','RF','GBDT','MLP-BCE','MLP-RankNet','H1_nearest_for_farthest','H2_predicted_closing','random_swap','oracle']
rows=[]
for m in ['SF','WF']:
  for me in order:
    q=allp[(allp.model==m)&(allp.method==me)].sort_values('sid'); x=q.Umm.values; d=(q.Umm-q.Rmm).values
    pos=q.Gmm.values>1e-2; frac=x[pos]/q.Gmm.values[pos]
    r=dict(model=m,method=me,n=len(x),mean=x.mean(),mean_lo=ci(x,np.mean)[0],mean_hi=ci(x,np.mean)[1],
           med=np.median(x),med_lo=ci(x,np.median)[0],med_hi=ci(x,np.median)[1],
           trim=tm(x),trim_lo=ci(x,tm)[0],trim_hi=ci(x,tm)[1],
           cat=int((x<-500).sum()),
           dmed=np.median(d),dmed_lo=ci(d,np.median)[0],dmed_hi=ci(d,np.median)[1],
           fracmed=np.median(frac),frac_lo=ci(frac,np.median)[0],frac_hi=ci(frac,np.median)[1])
    p=pct[(pct.model==m)&(pct.method==me)].pct.dropna().values
    if len(p): r.update(pctmed=np.median(p))
    rows.append(r)
T=pd.DataFrame(rows); T.to_csv('b5_main.csv',index=False)
pd.set_option('display.width',300); print(T.round(1).to_string())
