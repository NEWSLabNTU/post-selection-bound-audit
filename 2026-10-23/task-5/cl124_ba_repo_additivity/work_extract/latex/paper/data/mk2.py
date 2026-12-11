import pandas as pd, numpy as np, json
from scipy.stats import trim_mean, binomtest
P='/home/claude/paper/data/'
T=pd.read_csv('b5_main.csv')
am=pd.read_csv(P+'e4_action_metrics_v2.csv'); am=am[am.fold.astype(str).str.isdigit()]
W=pd.read_csv('/home/claude/paper/wauc_ci.csv'); ws=pd.read_csv(P+'within_scene_ranking_v2.csv')
sm=pd.read_csv(P+'e4_scene_metrics.csv')
h=pd.read_csv('b2_heuristics.csv')
nm={'LR':'LR','RF':'RF','GBDT':'GBDT','MLP-BCE':'MLP-BCE','MLP-RankNet':'MLP-RankNet','H1_nearest_for_farthest':'Rule H1 (nearest for farthest)','H2_predicted_closing':'Rule H2 (predicted closest)','random_swap':'Random swap (expected)','oracle':'Oracle'}
L=[];L2=[]
def f1(x): s=f'{x:.1f}'; return '0.0' if s=='-0.0' else s
for m in ['SF','WF']:
    L.append(r'\midrule'); L.append(r'\multicolumn{6}{l}{\textit{'+m+r'}}\\')
    L2.append(r'\midrule'); L2.append(r'\multicolumn{8}{l}{\textit{'+m+r'}}\\')
    for me in ['LR','RF','GBDT','MLP-BCE','MLP-RankNet','H1_nearest_for_farthest','H2_predicted_closing']:
        r=T[(T.model==m)&(T.method==me)].iloc[0]
        if me in ['H1_nearest_for_farthest','H2_predicted_closing']:
            q=h[(h.model==m)&(h.method==me)].dropna(subset=['top1']); k=int(q.top1.sum()); n=len(q)
            auc='--'; ap='--'; wa='--'
        else:
            a=am[(am.model==m)&(am.method==me)]; auc=f'{a.AUC.mean():.3f}$\\pm${a.AUC.std(ddof=1):.3f}'; ap=f'{a.AP.mean():.3f}'
            w=W[(W.model==m)&(W.method==me)].iloc[0]; wa=f'{w.wAUC:.3f} [{w.lo:.3f}, {w.hi:.3f}]'
            z=ws[(ws.model==m)&(ws.method==me)].iloc[0]; n=int(z.ranking_scene_count); k=int(round(z.top1_hit_rate*n))
        ci=binomtest(k,n).proportion_ci(method='exact')
        L.append(f"{nm[me]} & {auc} & {ap} & {wa} & {k}/{n} [{100*ci.low:.1f}, {100*ci.high:.1f}] & {r.pctmed:.2f}\\\\")
    for me in ['LR','RF','GBDT','MLP-BCE','MLP-RankNet','H1_nearest_for_farthest','H2_predicted_closing','random_swap','oracle']:
        r=T[(T.model==m)&(T.method==me)].iloc[0]
        if me in sm.method.values: sw=sm[(sm.model==m)&(sm.method==me)].swap_rate_pct.iloc[0]
        else: sw=100.0 if m=='SF' else 96.0
        d='--' if me in ['random_swap'] else f"{f1(r.dmed)} [{f1(r.dmed_lo)}, {f1(r.dmed_hi)}]"
        fr='--' if me in ['random_swap','oracle'] else f"{100*r.fracmed:.1f}"
        cat='--' if me=='random_swap' else str(int(r['cat']))
        L2.append(f"{nm[me]} & {f1(r.med)} [{f1(r.med_lo)}, {f1(r.med_hi)}] & {f1(r.trim)} [{f1(r.trim_lo)}, {f1(r.trim_hi)}] & {f1(r['mean'])} [{f1(r.mean_lo)}, {f1(r.mean_hi)}] & {d} & {fr} & {cat} & {sw:.0f}\\\\")
open('tab_offline.tex','w').write('\n'.join(L)+'\n'); open('tab_down.tex','w').write('\n'.join(L2)+'\n')
# ablation
e5=pd.read_csv(P+'e5_ablation.csv'); f=e5[e5.fold.astype(str).str.isdigit()].copy(); f['fold']=f.fold.astype(int)
es=pd.read_csv(P+'e5_scenes.csv'); es['Umm']=es.U*1e3
def ci(x,stat):
    rng=np.random.default_rng(0); n=len(x); v=[stat(x[rng.integers(0,n,n)]) for _ in range(2000)]; return np.percentile(v,[2.5,97.5])
tm=lambda v: trim_mean(v,0.1)
fsn={'full':'Full (184)','no_future':'No future (120)','history_only':'History only (88)'}
L=[]
for m in ['SF','WF']:
  L.append(r'\midrule')
  for me in ['GBDT','MLP-RankNet']:
    p=f[(f.model==m)&(f.method==me)].pivot(index='fold',columns='feature_set',values='AUC')
    for s in ['full','no_future','history_only']:
        x=es[(es.model==m)&(es.method==f'{me}/{s}')].sort_values('sid').Umm.values
        md,(ml,mh)=np.median(x),ci(x,np.median); t,(tl,th)=tm(x),ci(x,tm)
        if s=='full': dd='--'
        else:
            d=p[s]-p['full']; dd=f"{d.mean():+.3f} ({int((d<0).sum())}/5)"
        L.append(f"{m} & {me} & {fsn[s]} & {p[s].mean():.3f}$\\pm${p[s].std(ddof=1):.3f} & {dd} & {f1(md)} [{f1(ml)}, {f1(mh)}] & {f1(t)} [{f1(tl)}, {f1(th)}] & {f1(x.mean())}\\\\")
open('tab_abl.tex','w').write('\n'.join(L)+'\n')
print(open('tab_offline.tex').read()); print(open('tab_down.tex').read()); print(open('tab_abl.tex').read())
