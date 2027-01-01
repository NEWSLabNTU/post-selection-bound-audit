"""Private Wayformer figure, run inside the handover folder with python -IB plot_WF_0101.py.
Data are aggregates only, no server access. No resampling. PDF and PNG tagged by private path.
"""
from pathlib import Path
import hashlib,json,os,sys
from math import fsum
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.lines import Line2D
from matplotlib.ticker import MultipleLocator

p=Path(__file__).resolve().parent
def read(n,h):
    raw=(p/'ssh_log'/('%04d_10.4.42.241'%n)/'stdout.txt').read_bytes()
    assert hashlib.sha256(raw).hexdigest()==h
    return json.loads(raw)
wf=read(16,'16b2f00eb7d6065d5336187bb9d13becf9c6e7689a380175a9fd1fa46a74265c')
cal=read(18,'89f19aeb94a3680c6c97c13d9f060a9f0adea0fd8ff11fde8c4214eacf3411e2')
chk=read(19,'764c8bc3b692c71fc9a70216c031b28ea2ddced5751075ace144c318f125b134')
b=wf['bands']
v=cal['points']
j=cal['decomposition']
hc=v['H_C']
w1=v['W1']
a=chk['cal3_shared']['ratio']
assert abs(fsum([j['missed'],j['forced_loss'],j['choice_gap'],w1])-hc)<1e-9
assert abs(w1-b['S-C-med']['point'])<1e-9
assert not chk['cal3_shared']['support_differs'] and a['support']['D']['days']==243
assert abs(a['D_mean']/hc-a['point'])<1e-9
for k in ('S-CG(F0)','S-CG_S','S-N6','S-C-med','N6-C-med'):
    assert abs(wf['full']['values']['average'][k]-b[k]['point'])<1e-9
plt.rcParams.update({'font.family':'DejaVu Sans','font.size':10.7,'axes.spines.top':False,
'axes.spines.right':False,'axes.spines.left':False,'axes.spines.bottom':False,
'pdf.fonttype':42,'axes.unicode_minus':True,'xtick.color':'#414B56','ytick.color':'#111820'})
fig=plt.figure(figsize=(13.4,6.65),facecolor='white')
ink='#101B23'; muted='#3E4F60'; blue='#105980'; rust='#AB4825'; grey='#D0D9DF'
fig.text(.026,.93,'Wayformer on nuPlan held-out recordings',fontsize=20.2,weight='bold',color=ink)
fig.text(.026,.873,'Three fitted systems on the same 4,817 windows and 243 vehicle-days.  All comparisons use 3 s top-1 ADE.',fontsize=11.6,color=muted)
fig.add_artist(Line2D([.026,.974],[.835,.835],lw=1,color=grey))
fig.text(.026,.77,'a   Opportunity after calibration',color=ink,fontsize=14,weight='bold')
fig.text(.497,.77,'b   Paired gains across comparators',color=ink,fontsize=14,weight='bold')
ax=fig.add_axes([.026,.29,.397,.406])
bb=fig.add_axes([.665,.29,.30,.424])
ax.set_xlim(0,63);ax.set_ylim(-.57,2.7)
ax.set_yticks([])
ax.xaxis.set_major_locator(MultipleLocator(10))
for a0 in (ax,bb):
    a0.set_axisbelow(True)
    a0.tick_params(axis='both',length=0,pad=6)
    a0.grid(axis='x',color='#E7ECEF',linewidth=.85)
    a0.spines['bottom'].set_visible(True)
    a0.spines['bottom'].set_color('#A8B4BE')
for y,lab,val,color in [(2,'Best swap in hindsight, including no change',hc,'#485763'),(1,'Best swap with a donor error direction',a['D_mean'],'#91A6B3'),(0,'Realized gain of S over calibration',w1,blue)]:
    ax.text(0,y+.23,lab,va='bottom',fontsize=10.8,color=ink)
    ax.barh(y,val,color=color,height=.29)
    ax.text(val+1.05,y,f'{val:.2f}',va='center',ha='left',fontsize=11.4,weight='bold',color=ink)
ax.set_xlabel('Mean gain from C-med (mm)',labelpad=9)
bb.set_xlim(-1.46,4.83);bb.set_ylim(-.55,5.62)
bb.set_xticks([-1,0,1,2,3,4])
bb.axvline(0,lw=1.3,color='#35404B')
for y,(label,name) in enumerate([('S vs. CG with S settings','S-CG_S'),('S vs. tuned CG(F0)','S-CG(F0)'),('S vs. uniform, same gate','S-A-S'),('S vs. C-med','S-C-med'),('S vs. N6','S-N6'),('N6 vs. C-med','N6-C-med')]):
    row=b[name]
    bb.text(-1.59,y,label,va='center',ha='right',fontsize=10.7,weight='bold' if name=='S-CG(F0)' else 'normal',color=ink,clip_on=False)
    for col,dyy,marker,c in [('day',.105,'o',blue),('cluster',-.105,'s',rust)]:
        lo,hi=row[col]
        bb.plot([lo,hi],[y+dyy]*2,color=c,lw=1.7,solid_capstyle='round')
        bb.scatter([row['point']],[y+dyy],s=25,color=c,marker=marker,edgecolors='white',linewidths=.5,zorder=4)
bb.set_yticks([])
bb.set_xlabel('Mean gain of first policy over second (mm)',labelpad=9)
fig.text(.026,.143,f"S captured {100*w1/hc:.2f}% of the calibrated hindsight gain.",fontsize=11.8,weight='bold',color=blue)
fig.text(.026,.09,'The donor control preserves error scale and reselects a',fontsize=10.4,color=muted)
fig.text(.026,.053,'swap after seeing each pseudo-target. It is not deployable.',fontsize=10.4,color=muted)
for x,m,c,label in [(.504,'o',blue,'City-stratified vehicle-day'),(.74,'s',rust,'Vehicle × date clustering')]:
    fig.add_artist(Line2D([x,x+.025],[.148,.148],lw=1.7,color=c))
    fig.add_artist(Line2D([x+.0125],[.148],marker=m,markersize=5,color=c))
    fig.text(x+.033,.148,label,va='center',fontsize=10.6,color=ink)
fig.text(.497,.09,'Both bands are nominal 98.75% descriptive intervals. The same-gate',fontsize=10.4,color=muted)
fig.text(.497,.053,'control averages the losses of all legal swaps when S acts.',fontsize=10.4,color=muted)
for ext in ('png','pdf'):
    fig.savefig(p/('WF_CG30_0101.'+ext),dpi=145,facecolor='white',**({'metadata':{'CreationDate':None}} if ext=='pdf' else {}))
print(sys.version.split()[0],matplotlib.__version__,np.__version__)
