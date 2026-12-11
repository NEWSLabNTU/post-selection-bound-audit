import pandas as pd, numpy as np, matplotlib
matplotlib.use('Agg'); import matplotlib.pyplot as plt
plt.rcParams.update({'font.family':'serif','font.size':8,'axes.titlesize':8.5,'axes.labelsize':8,'legend.fontsize':7,'xtick.labelsize':7,'ytick.labelsize':7,'axes.spines.top':False,'axes.spines.right':False,'pdf.fonttype':42})
C={'SF':'#3b6ea5','WF':'#c8553d'}; P='/home/claude/paper/data/'; O='/home/claude/paper/figs/'
M=['LR','RF','GBDT','MLP-BCE','MLP-RankNet']
sc=pd.read_csv(P+'outer_action_scores_v2.csv'); lr=sc[sc.method=='LR']
# Fig2: gains + leakage (10 settings)
fig,ax=plt.subplots(1,2,figsize=(6.8,2.3),gridspec_kw={'width_ratios':[1.6,1]})
edges=np.concatenate([-np.logspace(4,0,25),np.linspace(-1,1,9)[1:-1],np.logspace(0,4,25)])
for m in ['SF','WF']:
    d=lr[lr.model==m].D.values*1e3; ax[0].hist(d,bins=edges,histtype='step',lw=1.2,color=C[m],label=f'{m} (n={len(d):,} actions)')
ax[0].set_xscale('symlog',linthresh=1); ax[0].set_yscale('log'); ax[0].set_xlabel('Swap gain $D_a$ (mm; symlog, linear within $\\pm$1 mm)'); ax[0].set_ylabel('Number of actions')
ax[0].axvline(0,color='0.5',lw=0.6,ls=':'); ax[0].legend(frameon=False); ax[0].set_title('(a) Distribution of swap gains')
lk=pd.read_csv('b1_leakage.csv')
for j,s in enumerate(['action_random','scene_grouped']):
    for i,m in enumerate(['SF','WF']):
        v=lk[(lk.model==m)&(lk.scheme==s)].auc.values; x=j+(i-0.5)*0.3
        ax[1].bar(x,v.mean(),width=0.28,color=C[m],alpha=0.6,label=m if j==0 else None)
        ax[1].scatter(np.full(5,x)+np.linspace(-0.08,0.08,5),v,s=7,color='k',zorder=3)
ax[1].axhline(0.5,color='0.5',lw=0.6,ls=':'); ax[1].set_xticks([0,1]); ax[1].set_xticklabels(['Action-level\nrandom 5-fold','Scene-grouped\n5-fold'])
ax[1].set_ylim(0,1.05); ax[1].set_ylabel('AUC (GBDT, default)'); ax[1].set_title('(b) Effect of the split unit'); ax[1].legend(frameon=False,loc='upper right')
fig.tight_layout(); fig.savefig(O+'fig2_labels_leakage.pdf'); plt.close()
# Fig oracle structure
g=lr.groupby(['model','sid']).D.agg(['max','min']).reset_index()
add=pd.read_csv('b4_additive.csv')
fig,ax=plt.subplots(1,2,figsize=(6.8,2.5))
for m in ['SF','WF']:
    q=g[g.model==m]; ax[0].scatter((-q['min']).clip(lower=0.1e-3)*1e3,q['max'].clip(lower=0.1e-3)*1e3,s=9,color=C[m],alpha=0.7,label=m)
lim=[0.1,5000]; ax[0].plot(lim,lim,color='0.4',lw=0.7,ls='--'); ax[0].set_xscale('log'); ax[0].set_yscale('log'); ax[0].set_xlim(lim); ax[0].set_ylim(lim)
ax[0].set_xlabel('Worst available loss, $-\\min_a D_a$ (mm)'); ax[0].set_ylabel('Best available gain, $\\max_a D_a$ (mm)'); ax[0].set_title('(a) Best gain vs worst loss per scene'); ax[0].legend(frameon=False,loc='upper left')
bins=np.linspace(0,1,21)
for m in ['SF','WF']: ax[1].hist(add[add.model==m].R2.clip(lower=0),bins=bins,histtype='step',lw=1.2,color=C[m],label=f'{m} (n={int((add.model==m).sum())})')
ax[1].set_xlabel('$R^2$ of additive fit $D_{oi}\\approx\\alpha_o+\\beta_i$ within scene'); ax[1].set_ylabel('Number of scenes'); ax[1].set_title('(b) Additivity of swap gains'); ax[1].legend(frameon=False,loc='upper left')
fig.tight_layout(); fig.savefig(O+'fig_oracle.pdf'); plt.close()
# Fig3 offline + learning curve
T=pd.read_csv('/home/claude/paper/main_table.csv'); W=pd.read_csv('/home/claude/paper/wauc_ci.csv'); R=pd.read_csv('b3_reps.csv')
fig,ax=plt.subplots(1,3,figsize=(6.8,2.3),gridspec_kw={'width_ratios':[1,1,0.8]})
for k in range(2):
    for i,m in enumerate(['SF','WF']):
        t=T[(T.model==m)&T.method.isin(M)].set_index('method').loc[M]; x=np.arange(5)+(i-0.5)*0.22
        if k==0: y=t.AUC; yerr=t.AUCsd
        else:
            w=W[W.model==m].set_index('method').loc[M]; y=w.wAUC; yerr=[w.wAUC-w.lo,w.hi-w.wAUC]
        ax[k].errorbar(x,y,yerr=yerr,fmt='o',ms=3.5,color=C[m],capsize=2,lw=0.9,label=m)
    ax[k].axhline(0.5,color='0.5',lw=0.6,ls=':'); ax[k].set_xticks(range(5)); ax[k].set_xticklabels(M,rotation=30,ha='right'); ax[k].set_ylim(0.4,0.7)
ax[0].set_title('(a) Pooled AUC\n(mean $\\pm$ s.d., 5 folds)'); ax[1].set_title('(b) Within-scene AUC\n(95% scene bootstrap)'); ax[0].set_ylabel('AUC'); ax[0].legend(frameon=False,loc='upper left')
for m in ['SF','WF']:
    q=R[R.model==m]; s=q.groupby('n').wauc.agg(['mean','std'])
    ax[2].errorbar(s.index,s['mean'],yerr=s['std'].fillna(0),fmt='-o',ms=3.5,color=C[m],capsize=2,lw=0.9,label=m)
ax[2].set_xticks([20,40,60,80]); ax[2].set_xlabel('Training scenes per fold'); ax[2].set_ylim(0.4,0.7); ax[2].axhline(0.5,color='0.5',lw=0.6,ls=':')
ax[2].set_title('(c) GBDT within-scene AUC\nvs training-set size'); 
fig.tight_layout(); fig.savefig(O+'fig3_offline.pdf'); plt.close()
# Fig4 downstream incl rules
ps=pd.read_csv(P+'per_scene_U.csv'); h=pd.read_csv('b2_heuristics.csv')
allp=pd.concat([ps[['model','method','sid','U']],h[['model','method','sid','U']]]); allp['Umm']=allp.U*1e3
order=['random_swap','H1_nearest_for_farthest','H2_predicted_closing']+M+['oracle']; lab=['Random','Rule H1','Rule H2']+M+['Oracle']
fig,ax=plt.subplots(1,2,figsize=(6.8,2.7),sharey=True)
for k,m in enumerate(['SF','WF']):
    data=[allp[(allp.model==m)&(allp.method==me)].Umm.values for me in order]
    bp=ax[k].boxplot(data,whis=(5,95),showfliers=True,widths=0.55,patch_artist=True,flierprops=dict(marker='.',ms=2.5,mec='0.4'),medianprops=dict(color='k'))
    for j,b in enumerate(bp['boxes']): b.set_facecolor('0.85' if j<3 else C[m]); b.set_alpha(0.5)
    ax[k].scatter(range(1,len(order)+1),[d.mean() for d in data],marker='D',s=11,color='k',zorder=4,label='Mean')
    ax[k].set_yscale('symlog',linthresh=10); ax[k].axhline(0,color='0.5',lw=0.6,ls=':')
    ax[k].set_xticks(range(1,len(order)+1)); ax[k].set_xticklabels(lab,rotation=35,ha='right'); ax[k].set_title(f'({"ab"[k]}) {m}')
ax[0].set_ylabel('Realized gain $U$ per scene (mm, symlog)'); ax[0].legend(frameon=False,loc='upper left')
fig.tight_layout(); fig.savefig(O+'fig4_downstream.pdf'); plt.close()
print('ok')
