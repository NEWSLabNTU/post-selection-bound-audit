"""Export a static, descriptive scientific plot from the already computed CSV."""
import argparse
import csv
from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

def main():
    p=argparse.ArgumentParser();p.add_argument('--root',required=True);args=p.parse_args();root=Path(args.root)
    rows=list(csv.DictReader((root/'joint_OOF_score_decile_margin.csv').open(encoding='utf-8-sig')))
    fig,axs=plt.subplots(1,2,figsize=(12,6),constrained_layout=True)
    for ax,k,title,cmap,scale,vmin,vmax in [
        (axs[0],'mean_D','Mean true gain (mm)','RdBu',1000,-100,100),
        (axs[1],'large_negative_rate','Fraction D < -0.1m (%)','YlOrRd',100,0,30)]:
        values=np.full((10,5),np.nan);counts=np.zeros((10,5),int)
        for r in rows:
            i,j=int(r['score_bin']),int(r['margin_bin']);counts[i,j]=int(r['unique_scenes'])
            if r[k]!='':values[i,j]=float(r[k])*scale
        im=ax.imshow(values,origin='lower',aspect='auto',cmap=cmap,vmin=vmin,vmax=vmax)
        for i in range(10):
            for j in range(5):
                if np.isfinite(values[i,j]):
                    color='white' if (k=='mean_D' and abs(values[i,j])>65) or (k!='mean_D' and values[i,j]>20) else 'black'
                    ax.text(j,i,'%.1f\nN=%d'%(values[i,j],counts[i,j]),ha='center',va='center',fontsize=8,color=color)
        ax.set(title=title,xlabel='Baseline top1-top2 logit margin',ylabel='Score decile (train-defined cuts)')
        ax.set_xticks(range(5));ax.set_xticklabels(['[0,.05]','(.05,.1]','(.1,.25]','(.25,.5]','>.5'])
        ax.set_yticks(range(10));fig.colorbar(im,ax=ax,shrink=.85)
    fig.suptitle('WF OOF swaps: unchanged scores x native mode margin\nAction-weighted cells; N counts scenes per cell; 3 seeds are repeated observations',fontsize=11)
    fig.savefig(root/'score_margin_diagnostic.png',dpi=180);fig.savefig(root/'score_margin_diagnostic.pdf');plt.close(fig)
    print('STATIC_FIGURE_COMPLETE')

if __name__=='__main__':main()
