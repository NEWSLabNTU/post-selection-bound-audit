"""Scientific plots from the completed100-scene diagnostic; no selector fitting."""
import argparse,csv,json
from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from analyze_removal_fragility import ranks,standardized,CASE


def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('--dir',type=Path,required=True)
    root=p.parse_args().dir
    def read(name):
        with (root/name).open(encoding='utf-8-sig',newline='') as f:return list(csv.DictReader(f))
    rows=read('scene_fragility.csv');stats=read('association_statistics.csv');groups=read('high_low_fragility.csv')
    F=np.array([float(r['F_max_mean_gap']) for r in rows]);y=np.array([float(r['delta_mean']) for r in rows])
    control=np.array([[float(r[k]) for k in ['J0','G1','actions']] for r in rows])
    folds=np.array([int(r['fold']) for r in rows]);case=np.array([r['scene']==CASE for r in rows])
    C=np.column_stack([np.ones(len(rows))]+[standardized(ranks(control[:,j])) for j in range(3)])
    rf,ry=standardized(ranks(F)),standardized(ranks(y))
    xf=rf-C@np.linalg.lstsq(C,rf,rcond=None)[0];xy=ry-C@np.linalg.lstsq(C,ry,rcond=None)[0]
    plt.rcParams.update({'font.size':10,'axes.spines.top':False,'axes.spines.right':False,'savefig.dpi':180})
    fig,axes=plt.subplots(1,3,figsize=(16,5.5))
    ax=axes[0]
    dots=ax.scatter(F,y,c=folds,cmap='viridis',s=35,alpha=.8,vmin=0,vmax=4)
    ax.scatter(F[case],y[case],marker='*',s=180,c='#a21c36',edgecolor='white',zorder=4)
    ax.annotate('Extreme case',(F[case][0],y[case][0]),xytext=(-78,-20),textcoords='offset points',color='#a21c36')
    ax.axhline(0,color='#999999',lw=.8);ax.set_yscale('symlog',linthresh=.01)
    ax.set_ylim(min(y.min()*1.3,-.01),max(y.max()*1.35,.01))
    ax.set_xlabel('F = max outgoing mean removal gap (m)');ax.set_ylabel('Mean paired delta U (m; symlog axis)')
    ax.set_title('A. Raw association',loc='left');fig.colorbar(dots,ax=ax,label='Fold',ticks=range(5),pad=.03)
    ax=axes[1];ax.scatter(xf,xy,c=folds,cmap='viridis',s=35,alpha=.8,vmin=0,vmax=4)
    ax.scatter(xf[case],xy[case],marker='*',s=180,c='#a21c36',edgecolor='white',zorder=4)
    slope=float(xf@xy/(xf@xf));line=np.linspace(xf.min(),xf.max(),100);ax.plot(line,slope*line,color='#444444',lw=1.3)
    ax.axhline(0,color='#aaaaaa',lw=.7);ax.axvline(0,color='#aaaaaa',lw=.7)
    s=next(r for r in stats if r['metric']=='F_max_mean_gap' and r['population']=='all100' and r['statistic']=='partial_spearman')
    ax.set_title(f"B. Controlled rank residuals\npartial rho={float(s['estimate']):+.3f}, CI[{float(s['ci_low']):+.3f},{float(s['ci_high']):+.3f}]",loc='left')
    ax.set_xlabel('Residual standardized rank(F)');ax.set_ylabel('Residual standardized rank(delta U)')
    ax=axes[2];labels=['all100','without_case','all100_plus_fold']
    for i,label in enumerate(labels):
        s=next(r for r in stats if r['metric']=='F_max_mean_gap' and r['population']==label and r['statistic']=='partial_spearman')
        v,lo,hi=[float(s[k]) for k in ['estimate','ci_low','ci_high']]
        ax.plot([lo,hi],[i,i],color='#2375a0',lw=2);ax.scatter([v],[i],color='#2375a0',s=55,zorder=3)
    ax.axvline(0,color='#aaaaaa',lw=1,ls='--');ax.set_yticks(range(3),labels=['All100','Without case','Plus fold effects'])
    ax.invert_yaxis();ax.set_xlabel('Partial Spearman + scene-bootstrap95% CI');ax.set_title('C. Robustness of controlled association',loc='left')
    fig.suptitle('Removal-gap hypothesis: control J0, G1 and action-space size',fontsize=15)
    fig.tight_layout(rect=[0,.07,1,.91]);fig.text(.02,.02,'Ranks recomputed for each scene-bootstrap sample. Geometric removal gap is a proxy, not true removal harm. No gate/selector trained.',fontsize=10)
    fig.savefig(root/'fragility_association.png');plt.close(fig)
    fig,ax=plt.subplots(figsize=(9,5));pops=['all100','without_case']
    colors={'all100':'#2375a0','without_case':'#bc6427'}
    for j,pop in enumerate(pops):
        for i,g in enumerate(['low_F','high_F','high_minus_low']):
            row=next(r for r in groups if r['metric']=='F_max_mean_gap' and r['population']==pop and r['group']==g)
            v,lo,hi=[float(row[k]) for k in ['mean_delta','ci_low','ci_high']];pos=i+(j-.5)*.2
            ax.plot([pos,pos],[lo,hi],color=colors[pop],lw=2);ax.scatter([pos],[v],color=colors[pop],s=60,label=pop if i==0 else None)
    ax.axhline(0,color='#aaaaaa',ls='--');ax.set_xticks(range(3),labels=['Low fragility <= Q25','High fragility >= Q75','High minus low'])
    ax.set_ylabel('Mean paired delta U (m) + bootstrap95% CI');ax.set_title('Raw high/low fragility groups: keep versus remove the case',loc='left')
    ax.legend(frameon=False);fig.text(.02,.025,'Quartiles fixed from100scenes. Group means are descriptive, unadjusted for covariate imbalance.',fontsize=9)
    fig.tight_layout(rect=[0,.08,1,1]);fig.savefig(root/'fragility_high_low.png');plt.close(fig)


if __name__=='__main__':main()
