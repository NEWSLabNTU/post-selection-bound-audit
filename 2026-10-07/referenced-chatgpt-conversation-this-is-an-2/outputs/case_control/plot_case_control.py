"""Render action/gain rankings and36D contrasts from the six-scene offline analysis."""
import argparse,csv,json
from collections import Counter
from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.lines import Line2D


def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('--dir',type=Path,required=True)
    folder=p.parse_args().dir
    data=json.loads((folder/'plot_data.json').read_text(encoding='utf-8'))
    plt.rcParams.update({'font.size':10,'axes.spines.top':False,'axes.spines.right':False,'savefig.dpi':190})
    fig,axes=plt.subplots(2,3,figsize=(14,9.2))
    colors={'BASE':'#bc6427','COVERAGE':'#1670a5'}
    for ax,panel in zip(axes.flat,data['gain_panels']):
        gains=panel['sorted_gain_including_noop'];ax.plot(np.arange(1,len(gains)+1),gains,color='#909aa5',lw=1.7,zorder=1)
        for arm in ['BASE','COVERAGE']:
            marks=Counter((r['true_gain_rank_with_noop'],r['U'],r['swapped']) for r in panel['decisions'] if r['variant']==arm)
            for (rank,value,swapped),count in marks.items():
                marker=('^' if arm=='BASE' else 'o') if swapped else 'X'
                ax.scatter(rank,value,s=72,color=colors[arm],marker=marker,edgecolor='white',lw=.7,zorder=3,alpha=.92)
                if count>1:ax.annotate(f'x{count}',(rank,value),xytext=(6,5 if arm=='COVERAGE' else -12),textcoords='offset points',fontsize=8,color=colors[arm])
        ax.axhline(0,color='#c1c5c9',lw=.8,ls='--')
        ax.set_xscale('log');ax.set_xlim(.9,len(gains)*1.15)
        ax.set_title(f"{panel['label']}  {panel['scene']}\nJ0={panel['J0']:.3f}  G1={panel['G1']:.3f}  mean delta={panel['delta_mean']:+.4f}",fontsize=10,loc='left',pad=9)
        ax.set_xlabel('True gain rank incl. no-op (log axis;1=best)')
        ax.set_ylabel('True gain U (m)');ax.grid(axis='y',alpha=.2)
    fig.suptitle('One extreme-benefit case + five high-headroom nonbenefit controls',fontsize=16,y=.99)
    handles=[Line2D([0],[0],color='#909aa5',label='All actions + no-op, sorted by true gain'),
             Line2D([0],[0],marker='^',linestyle='',color=colors['BASE'],label='BASE choices'),
             Line2D([0],[0],marker='o',linestyle='',color=colors['COVERAGE'],label='COVERAGE choices'),
             Line2D([0],[0],marker='X',linestyle='',color='#555555',label='No-op choice')]
    fig.legend(handles=handles,loc='lower center',ncol=4,frameon=False,bbox_to_anchor=(.5,.015),fontsize=10)
    fig.text(.5,.002,'Five fixed seeds per arm; xN denotes coincident rank/gain points. Ranks use v3 float32 gains and competition ties.',ha='center',fontsize=9,color='#444444')
    fig.tight_layout(rect=[0,.07,1,.94]);fig.savefig(folder/'action_gain_rankings.png');plt.close(fig)
    with (folder/'coverage_36d_comparison.csv').open(encoding='utf-8-sig',newline='') as f:rows=list(csv.DictReader(f))
    labels=['CASE','C1','C2','C3','C4','C5'];dims=data['coverage_contrast_dimensions']
    lookup={(r['label'],int(r['dimension'])):r for r in rows}
    values=np.array([[float(lookup[label,k]['difference_train_z']) for k in dims] for label in labels])
    names=[]
    for k in dims:
        raw=lookup['CASE',k]['name'];name=raw.replace('remove_distance_loss','removal loss').replace('net_distance','net distance')
        names.append(name.replace('_t',' / '))
    fig,ax=plt.subplots(figsize=(13,5.5));limit=max(1,float(abs(values).max()))
    im=ax.imshow(values,cmap='RdBu_r',vmin=-limit,vmax=limit,aspect='auto')
    ax.set_yticks(range(6),labels=labels);ax.set_xticks(range(len(dims)),labels=names,rotation=50,ha='right')
    for i in range(6):
        for j in range(len(dims)):
            if abs(values[i,j])>=1:ax.text(j,i,f'{values[i,j]:.1f}',ha='center',va='center',fontsize=9,color='white' if abs(values[i,j])>limit*.5 else 'black')
    ax.set_title('Selected-swap coverage contrast: mean COVERAGE minus BASE\n12 largest case contrasts; outer-training z units per fold',loc='left',pad=12)
    fig.colorbar(im,ax=ax,label='Descriptor contrast (z units)',pad=.02)
    fig.text(.01,.02,'Descriptive, post-hoc dimension ranking. No-op seeds omitted from swap descriptors; BASE does not consume a coverage branch.',fontsize=9)
    fig.tight_layout(rect=[0,.07,1,1]);fig.savefig(folder/'coverage_36d_contrasts.png');plt.close(fig)


if __name__=='__main__':main()
