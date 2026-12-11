import pandas as pd, numpy as np, matplotlib
matplotlib.use('Agg'); import matplotlib.pyplot as plt
plt.rcParams.update({'font.family':'serif','font.size':8,'axes.titlesize':8.5,'axes.labelsize':8,'legend.fontsize':7,'xtick.labelsize':7,'ytick.labelsize':7,'axes.spines.top':False,'axes.spines.right':False,'pdf.fonttype':42})
C={'SF':'#3b6ea5','WF':'#c8553d'}
M=['LR','RF','GBDT','MLP-BCE','MLP-RankNet']
# Fig2: gain distribution + leakage
aps=pd.read_csv('outer_action_scores_v2.csv')
fig,ax=plt.subplots(1,2,figsize=(6.8,2.3),gridspec_kw={'width_ratios':[1.6,1]})
bins=np.concatenate([-np.logspace(0.5,-3,30)[::-1]*-1,[0]]) if False else None
for m in ['SF','WF']:
    d=aps[(aps.model==m)&(aps.method=='LR')].D.values*1e3
    edges=np.concatenate([-np.logspace(4,0,25),np.linspace(-1,1,9)[1:-1],np.logspace(0,4,25)])
    ax[0].hist(d,bins=edges,histtype='step',lw=1.2,color=C[m],label=f'{m} (n={len(d):,})')
ax[0].set_xscale('symlog',linthresh=1); ax[0].set_yscale('log'); ax[0].set_xlabel('Swap gain $D$ (mm, symlog)'); ax[0].set_ylabel('Number of actions')
ax[0].axvline(0,color='0.5',lw=0.6,ls=':'); ax[0].legend(frameon=False); ax[0].set_title('(a) Label distribution')
lk=pd.read_csv('e2_leakage.csv'); cols=[f'fold_{i}_AUC' for i in range(5)]
for j,(nm,lab) in enumerate([('action_KFold','Action-level\nrandom 5-fold'),('scene_GroupKFold','Scene-grouped\n5-fold')]):
    v=lk[lk.scheme==nm][cols].values.ravel()
    ax[1].bar(j,v.mean(),color=['#999999','#3b6ea5'][j],width=0.55,alpha=0.85)
    ax[1].scatter(np.full(5,j)+np.linspace(-0.12,0.12,5),v,s=10,color='k',zorder=3)
    ax[1].text(j,v.mean()+0.03,f'{v.mean():.3f}',ha='center',fontsize=7)
ax[1].axhline(0.5,color='0.5',lw=0.6,ls=':'); ax[1].set_xticks([0,1]); ax[1].set_xticklabels(['Action-level\nrandom 5-fold','Scene-grouped\n5-fold'])
ax[1].set_ylim(0,1.08); ax[1].set_ylabel('AUC (WF, GBDT)'); ax[1].set_title('(b) Effect of the split unit')
fig.tight_layout(); fig.savefig('../figs/fig2_labels_leakage.pdf'); plt.close()
# Fig3: offline metrics
T=pd.read_csv('../main_table.csv')
fig,ax=plt.subplots(1,2,figsize=(6.8,2.3),sharey=True)
for k,(col,sd,tt) in enumerate([('AUC','AUCsd','(a) Pooled action-level AUC'),('wAUC',None,'(b) Mean within-scene AUC')]):
    W=pd.read_csv('../wauc_ci.csv')
    for i,m in enumerate(['SF','WF']):
        t=T[(T.model==m)&T.method.isin(M)].set_index('method').loc[M]
        x=np.arange(5)+(i-0.5)*0.22
        if sd: yerr=t[sd]
        else:
            w=W[W.model==m].set_index('method').loc[M]; yerr=[w.wAUC-w.lo,w.hi-w.wAUC]
        ax[k].errorbar(x,t[col],yerr=yerr,fmt='o',ms=4,color=C[m],capsize=2,lw=0.9,label=m)
    ax[k].axhline(0.5,color='0.5',lw=0.6,ls=':'); ax[k].set_xticks(range(5)); ax[k].set_xticklabels(M,rotation=20); ax[k].set_title(tt)
ax[0].set_ylabel('AUC'); ax[0].set_ylim(0.4,0.7); ax[0].legend(frameon=False,loc='upper left')
fig.tight_layout(); fig.savefig('../figs/fig3_offline.pdf'); plt.close()
# Fig4: downstream per-scene U distributions
ps=pd.read_csv('per_scene_U.csv'); ps['Umm']=ps.U*1e3
order=['random_swap']+M+['oracle']; lab=['Random']+M+['Oracle']
fig,ax=plt.subplots(1,2,figsize=(6.8,2.6),sharey=True)
for k,m in enumerate(['SF','WF']):
    data=[ps[(ps.model==m)&(ps.method==me)].Umm.values for me in order]
    bp=ax[k].boxplot(data,whis=(5,95),showfliers=True,widths=0.55,patch_artist=True,flierprops=dict(marker='.',ms=2.5,mec='0.4'),medianprops=dict(color='k'))
    for b in bp['boxes']: b.set_facecolor(C[m]); b.set_alpha(0.35)
    mu=[d.mean() for d in data]; ax[k].scatter(range(1,8),mu,marker='D',s=12,color='k',zorder=4,label='Mean')
    ax[k].set_yscale('symlog',linthresh=10); ax[k].axhline(0,color='0.5',lw=0.6,ls=':')
    ax[k].set_xticks(range(1,8)); ax[k].set_xticklabels(lab,rotation=30,ha='right'); ax[k].set_title(f'({"ab"[k]}) {m}')
ax[0].set_ylabel('Realized gain $U$ per scene (mm, symlog)'); ax[0].legend(frameon=False,loc='upper left')
fig.tight_layout(); fig.savefig('../figs/fig4_downstream.pdf'); plt.close()
# Fig5: inner CV AUC vs U
ic=pd.read_csv('e3_inner_cv_all.csv'); g=ic.groupby(['model','method','fold','config_index'])[['AUC','mean_U_mm']].mean().reset_index()
mk={'LR':'o','RF':'s','GBDT':'^','MLP-BCE':'v','MLP-RankNet':'D'}
fig,ax=plt.subplots(1,2,figsize=(6.8,2.4))
from scipy.stats import spearmanr
for k,m in enumerate(['SF','WF']):
    s=g[g.model==m]
    for me in M:
        q=s[s.method==me]; ax[k].scatter(q.AUC,q.mean_U_mm,marker=mk[me],s=12,facecolor='none',edgecolor=C[m],lw=0.8,label=me)
    r=spearmanr(s.AUC,s.mean_U_mm).statistic
    ax[k].axhline(0,color='0.5',lw=0.6,ls=':'); ax[k].set_xlabel('Inner-CV AUC (mean of 4 folds)'); ax[k].set_title(f'({"ab"[k]}) {m}: Spearman $\\rho$ = {r:.2f} (100 configs)')
ax[0].set_ylabel('Inner-CV mean $U$ (mm)'); ax[0].legend(frameon=False,fontsize=6.5,loc='upper left'); ax[1].legend(frameon=False,fontsize=6.5,loc='best')
fig.tight_layout(); fig.savefig('../figs/fig5_auc_vs_u.pdf'); plt.close()
# Fig6 ablation AUC
e5=pd.read_csv('e5_ablation.csv'); f=e5[e5.fold.astype(str).str.isdigit()]
fs=['full','no_future','history_only']; fl=['Full (184)','No future (120)','History only (88)']
fig,ax=plt.subplots(1,2,figsize=(6.8,2.1),sharey=True)
for k,m in enumerate(['SF','WF']):
    for j,me in enumerate(['GBDT','MLP-RankNet']):
        mu=[f[(f.model==m)&(f.method==me)&(f.feature_set==s)].AUC.mean() for s in fs]
        sd=[f[(f.model==m)&(f.method==me)&(f.feature_set==s)].AUC.std(ddof=1) for s in fs]
        ax[k].errorbar(np.arange(3)+(j-0.5)*0.2,mu,yerr=sd,fmt='os'[j],ms=4,capsize=2,lw=0.9,color=['#555555',C[m]][j],label=me)
    ax[k].axhline(0.5,color='0.5',lw=0.6,ls=':'); ax[k].set_xticks(range(3)); ax[k].set_xticklabels(fl); ax[k].set_title(f'({"ab"[k]}) {m}')
ax[0].set_ylabel('Pooled AUC'); ax[0].set_ylim(0.4,0.7); ax[0].legend(frameon=False)
fig.tight_layout(); fig.savefig('../figs/fig6_ablation.pdf'); plt.close()
print('done')
