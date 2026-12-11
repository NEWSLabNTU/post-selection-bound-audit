import pandas as pd, numpy as np, json
from scipy.stats import spearmanr
from sklearn.metrics import roc_auc_score
out={}
ps=pd.read_csv('per_scene_U.csv'); ps['Umm']=ps.U*1e3
am=pd.read_csv('e4_action_metrics_v2.csv'); amf=am[am.fold.astype(str).str.isdigit()].copy()
sm=pd.read_csv('e4_scene_metrics.csv'); rob=pd.read_csv('scene_robust_v2.csv'); ws=pd.read_csv('within_scene_ranking_v2.csv')
aps=pd.read_csv('e1_actions_per_scene.csv'); s=pd.read_csv('e1_summary.csv')
for m in ['SF','WF']:
    a=aps[aps.model==m].actions; a1=a[a>0]
    x=ps[(ps.model==m)&(ps.method=='oracle')]
    out[m]=dict(scenes=int(len(a)),empty=int((a==0).sum()),actions=int(a.sum()),mean_A=a1.mean(),median_A=a1.median(),min_A=int(a1.min()),max_A=int(a1.max()),
      rand_top1=(1/a1).mean(),pos=float(s[s.model==m].positive_proportion_nonzero.iloc[0]),nearzero=int(s[s.model==m].near_zero_actions.iloc[0]),
      J0_mean=x.J0.mean()*1e3,J0_median=x.J0.median()*1e3,G1_mean=x.Umm.mean(),G1_median=x.Umm.median())
print(json.dumps(out,indent=1))
rows=[]
for m in ['SF','WF']:
  for me in ['LR','RF','GBDT','MLP-BCE','MLP-RankNet','random_swap','oracle']:
    r=dict(model=m,method=me)
    f=amf[(amf.model==m)&(amf.method==me)]
    if len(f): r.update(AUC=f.AUC.mean(),AUCsd=f.AUC.std(ddof=1),AP=f.AP.mean(),APsd=f.AP.std(ddof=1))
    w=ws[(ws.model==m)&(ws.method==me)]
    if len(w): r.update(wAUC=w.per_scene_AUC_mean.iloc[0],top1=w.top1_hit_rate.iloc[0],nrank=w.ranking_scene_count.iloc[0])
    q=sm[(sm.model==m)&(sm.method==me)].iloc[0]; r.update(meanU=q.mean_U_mm,lo=q.ci95_low_mm,hi=q.ci95_high_mm,swap=q.swap_rate_pct)
    b=rob[(rob.source=='E4')&(rob.model==m)&(rob.method==me)].iloc[0]; r.update(medU=b.median_U_mm,trimU=b.trimmed_mean_U_mm,cat=b.count_U_below_minus_0_5m)
    rows.append(r)
T=pd.DataFrame(rows); pd.set_option('display.width',250); print(T.round(3))
T.to_csv('/home/claude/paper/main_table.csv',index=False)
# pooled AUC check from scores
sc=pd.read_csv('outer_action_scores_v2.csv')
c=sc[(sc.model=='WF')&(sc.method=='GBDT')&(sc.fold==0)]; c=c[c.D.abs()>1e-5]
print('check WF GBDT f0 AUC',roc_auc_score(c.D>0,c.score))
# inner cv correlation
ic=pd.read_csv('e3_inner_cv_all.csv')
for m in ['SF','WF']:
    s_=ic[ic.model==m]; rho=spearmanr(s_.AUC,s_.mean_U_mm)
    # per config aggregated over inner folds
    g=s_.groupby(['method','fold','config_index'])[['AUC','mean_U_mm']].mean()
    print(m,'rows',len(s_),'rho',round(rho.statistic,3),'agg configs',len(g),'rho agg',round(spearmanr(g.AUC,g.mean_U_mm).statistic,3))
    # within each (method,fold) does max-AUC config also max U?
    agree=0;tot=0
    for k,gg in g.groupby(level=[0,1]):
        tot+=1; agree+= gg.AUC.idxmax()==gg.mean_U_mm.idxmax()
    print(m,'selection agreement',agree,tot)
# E5 ablation table
e5=pd.read_csv('e5_ablation.csv')
f=e5[e5.fold.astype(str).str.isdigit()]
print(f.groupby(['model','method','feature_set']).AUC.agg(['mean',lambda x:x.std(ddof=1)]).round(3))
print(rob[rob.source=='E5'][['model','method','median_U_mm','trimmed_mean_U_mm']].round(2))
print(pd.read_csv('e2_leakage.csv').round(3).to_string())
print(pd.read_csv('reproduction_fixed100_v2.csv').round(4).to_string())
