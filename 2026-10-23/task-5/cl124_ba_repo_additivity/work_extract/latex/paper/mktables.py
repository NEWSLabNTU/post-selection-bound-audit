import pandas as pd, numpy as np
T=pd.read_csv('main_table.csv')
name={'LR':'LR','RF':'RF','GBDT':'GBDT','MLP-BCE':'MLP-BCE','MLP-RankNet':'MLP-RankNet','random_swap':'Random swap','oracle':'Oracle'}
L=[]
for m in ['SF','WF']:
    L.append(r'\midrule'); L.append(r'\multicolumn{10}{l}{\textit{'+m+r'}}\\')
    for _,r in T[T.model==m].iterrows():
        def f(x,d=3): return '--' if pd.isna(x) else f'{x:.{d}f}'
        auc='--' if pd.isna(r.AUC) else f'{r.AUC:.3f}$\\pm${r.AUCsd:.3f}'
        ap='--' if pd.isna(r.AP) else f'{r.AP:.3f}'
        top='--' if pd.isna(r.get('top1')) else f'{100*r.top1:.1f}'
        L.append(f"{name[r.method]} & {auc} & {ap} & {f(r.wAUC)} & {top} & {r.meanU:.1f} [{r.lo:.1f}, {r.hi:.1f}] & {r.medU:.1f} & {r.trimU:.1f} & {int(r['cat'])} & {r.swap:.0f}\\\\")
open('tab_main.tex','w').write('\n'.join(L)+'\n')
e5=pd.read_csv('data/e5_ablation.csv'); f=e5[e5.fold.astype(str).str.isdigit()]
rob=pd.read_csv('data/scene_robust_v2.csv'); rob=rob[rob.source=='E5']
sm=e5[e5.fold=='mean']
L=[]
fsn={'full':'Full (184)','no_future':'No future (120)','history_only':'History only (88)'}
for m in ['SF','WF']:
  L.append(r'\midrule')
  for me in ['GBDT','MLP-RankNet']:
    for s in ['full','no_future','history_only']:
        q=f[(f.model==m)&(f.method==me)&(f.feature_set==s)]
        b=rob[(rob.model==m)&(rob.method==f'{me}/{s}')].iloc[0]
        z=sm[(sm.model==m)&(sm.method==me)&(sm.feature_set==s)].iloc[0]
        L.append(f"{m} & {me} & {fsn[s]} & {q.AUC.mean():.3f}$\\pm${q.AUC.std(ddof=1):.3f} & {z.mean_U_mm:.1f} [{z.ci95_low_mm:.1f}, {z.ci95_high_mm:.1f}] & {b.median_U_mm:.1f} & {b.trimmed_mean_U_mm:.1f}\\\\")
open('tab_ablation.tex','w').write('\n'.join(L)+'\n')
# selected params
sp=pd.read_csv('data/e3_selected_params.csv')
L=[]
for m in ['SF','WF']:
  for me in ['LR','RF','GBDT','MLP-BCE','MLP-RankNet']:
    q=sp[(sp.model==m)&(sp.method==me)].sort_values('fold')
    ps=['; '.join(f'{k}={v}' for k,v in eval(p.replace('null','None')).items()) for p in q.params]
    L.append(f"{m} & {me} & "+' & '.join(p.replace('_',r'\_').replace('None','none') for p in ps)+r'\\')
open('tab_params.tex','w').write('\n'.join(L)+'\n')
print(open('tab_main.tex').read()); print(open('tab_ablation.tex').read()); print(open('tab_params.tex').read())
