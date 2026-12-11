import pandas as pd, numpy as np, json
from scipy.stats import trim_mean, binomtest
from sklearn.metrics import roc_auc_score
rng=np.random.default_rng(0)
meta=json.load(open('scene_meta.json'))
ps=pd.read_csv('per_scene_U.csv'); ps['Umm']=ps.U*1e3
ps['veh']=ps.sid.map(lambda s:meta[s][0]); ps['date']=ps.sid.map(lambda s:meta[s][1])
M=['LR','RF','GBDT','MLP-BCE','MLP-RankNet','random_swap','oracle']
B=2000
def boot(x,stat,cl=None):
    out=[]
    if cl is None:
        for _ in range(B): out.append(stat(x[rng.integers(0,len(x),len(x))]))
    else:
        ids=np.unique(cl); groups={g:x[cl==g] for g in ids}
        for _ in range(B):
            pick=rng.choice(ids,len(ids)); out.append(stat(np.concatenate([groups[g] for g in pick])))
    return np.percentile(out,[2.5,97.5])
tm=lambda v: trim_mean(v,0.1)
rows=[]
for m in ['SF','WF']:
  for me in M:
    q=ps[(ps.model==m)&(ps.method==me)].sort_values('sid'); x=q.Umm.values
    r=dict(model=m,method=me,mean=x.mean(),median=np.median(x),trim=tm(x))
    r['med_ci']=boot(x,np.median).round(1).tolist(); r['trim_ci']=boot(x,tm).round(1).tolist()
    r['mean_ci_scene']=boot(x,np.mean).round(1).tolist()
    r['mean_ci_veh']=boot(x,np.mean,q.veh.values).round(1).tolist()
    r['mean_ci_date']=boot(x,np.mean,q.date.values).round(1).tolist()
    rows.append(r)
R=pd.DataFrame(rows); pd.set_option('display.width',250); print(R.round(1).to_string())
# top1 exact CI
ws=pd.read_csv('within_scene_ranking_v2.csv')
for _,r in ws.iterrows():
    k=round(r.top1_hit_rate*r.ranking_scene_count); ci=binomtest(int(k),int(r.ranking_scene_count)).proportion_ci(method='exact')
    print(r.model,r.method,int(k),int(r.ranking_scene_count),np.round([ci.low*100,ci.high*100],1))
# paired fold AUC differences
am=pd.read_csv('e4_action_metrics_v2.csv'); am=am[am.fold.astype(str).str.isdigit()]; am['fold']=am.fold.astype(int)
for m in ['SF','WF']:
    p=am[am.model==m].pivot(index='fold',columns='method',values='AUC')
    for a,b in [('GBDT','LR'),('RF','LR'),('GBDT','RF'),('MLP-RankNet','MLP-BCE'),('GBDT','MLP-RankNet')]:
        d=p[a]-p[b]; print(m,a,'-',b,'mean',round(d.mean(),3),'folds>0',(d>0).sum(),'/5',d.round(3).tolist())
# within-scene AUC per scene with scene bootstrap
sc=pd.read_csv('outer_action_scores_v2.csv'); sc=sc[sc.D.abs()>1e-5]
for (m,me),g in sc.groupby(['model','method']):
    a=[]
    for sid,h in g.groupby('sid'):
        y=h.D>0
        if y.nunique()==2: a.append(roc_auc_score(y,h.score))
    a=np.array(a); print(m,me,len(a),round(a.mean(),3),boot(a,np.mean).round(3), 'frac>0.5',round((a>0.5).mean(),2))
# seed variability
print(pd.read_csv('reproduction_fixed100_v2.csv'))
