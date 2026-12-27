"""Synthetic-free figure built from approved, registered conditional means.
From T5: python -IB -X utf8 cl_mainline_conditioning_20261221/profiles.py
"""
from pathlib import Path
import hashlib, json, runpy, io, contextlib
import matplotlib as mpl
mpl.use('Agg')
from matplotlib import pyplot as plt
import numpy as np
here=Path(__file__).resolve().parent
audit=here.parent/'cl_mainline_overlap_20261221/audit.py'
assert hashlib.sha256(audit.read_bytes()).hexdigest()=='e88b7b2a3129d99dea756ba34347c2318e660a92c5f411757dd0f6f1841bdaa5'
with contextlib.redirect_stdout(io.StringIO()):o=runpy.run_path(str(audit))['order']
def amounts(rows):
    y=np.array([v['N6 - C-med']['value'] for v in rows])
    x=y+np.array([v['S - N6']['value'] for v in rows])
    return x,y
print('matplotlib numpy',mpl.__version__,np.__version__)
for seed in ('20261006','20261007','20261008'):
    for layer in ('actual_J','P_diff'):
        table=o[layer][seed]
        x,y=amounts(list(table['margins'].values())[:5])
        a,b=amounts(list(table['cells'].values()))
        print(seed,layer,'gaps, |X|<|Y| margins, cells, cells also with same sign',np.round(x-y,5),sum(abs(x)<abs(y)),sum(abs(a)<abs(b)),sum((abs(a)<abs(b))&(a*b>0)))
        if seed=='20261007':
            if layer=='actual_J':assert (abs(x)<abs(y)).all() and (x*y>0).all()
            else:assert (abs(x)>abs(y)).all() and (x>y).all()
navy='#142e47';teal='#006d70';orange='#bc4b17';muted='#476077';gray='#dbe4ec'
mpl.rcParams.update({'font.family':'Arial','font.size':10.5,'text.color':navy,'axes.unicode_minus':True})
fig=plt.figure(figsize=(12.65,5.64),facecolor='white')
def txt(x,y,s,size=11,color=navy,bold=False,ha='left'):
    fig.text(x,y,s,fontsize=size,color=color,weight='bold' if bold else 'normal',ha=ha,va='center')
txt(.04,.932,'The same policies, grouped by two different scores',19,navy,True)
txt(.04,.863,'AutoBot   /   nuPlan held-out   /   fit 07      •      Positive gain means lower 3-second Top-1 ADE relative to calibration.',11.6,muted)
for i,(lab,title,sub,lim,ticks) in enumerate([('actual_J','A    Observed native ADE','Defined after the outcome is known',(-42,70),[-40,-20,0,20,40,60]),('P_diff','B    Predicted difficulty','Available when choosing an action',(-3,16),[0,5,10,15])]):
    x0=.04+i*.49
    txt(x0,.761,title,13.3,navy,True)
    txt(x0,.708,sub,10.4,muted)
    x,y=amounts(list(o[lab]['20261007']['margins'].values())[:5])
    ax=fig.add_axes([x0+.036,.25,.268,.386])
    v=np.arange(5)[::-1]
    ax.set_xticks(ticks)
    ax.grid(axis='x',color=gray,zorder=0,lw=.8)
    ax.axvline(0,lw=1.1,color='#8294a6',zorder=1)
    ax.hlines(v,y,x,lw=2.1,color='#a4b3c1',zorder=2)
    ax.scatter(y,v+.018,s=48,c=orange,marker='s',zorder=3,edgecolors='white',linewidths=.7)
    ax.scatter(x,v-.018,s=53,c=teal,zorder=4,edgecolors='white',linewidths=.75)
    ax.set_yticks(v,['Q'+str(j) for j in range(1,6)],weight='bold',color=muted)
    ax.set_xlim(*lim);ax.set_ylim(-.45,4.45)
    ax.tick_params(axis='both',length=0,pad=7,labelsize=10,colors=muted)
    for s in ax.spines.values():s.set_visible(False)
    for j,(name,a,col) in enumerate([('N6',y,orange),('S',x,teal),('S − N6',x-y,navy)]):
        tx=x0+.343+.052*j
        txt(tx,.663,name,10.0,col,True,'center')
        for vy,val in zip(v,a):txt(tx,.25+.386*(vy+.45)/4.9,('%+.2f'%val).replace('-','−'),10.5,col,False,'center')
    txt(x0+.167,.163,'Gain relative to C (mm)',10.8,muted,False,'center')
fig.add_artist(plt.Line2D([.04,.967],[.117,.117],lw=.8,color=gray,transform=fig.transFigure))
txt(.04,.067,'Each panel partitions 4,081 replaceable windows. Means reweight the days represented in each bin. Different x-scales. Point estimates only.',10.6,muted)
fig.savefig(here/'profiles.png',dpi=156,metadata={'Software':'Matplotlib '+mpl.__version__})
plt.close(fig)
