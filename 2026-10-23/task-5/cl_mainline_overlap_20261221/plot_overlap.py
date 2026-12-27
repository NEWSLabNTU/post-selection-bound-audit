"""Deterministic paper figure, Python 3.9, Matplotlib 3.9.4, Agg and Arial.
From T5: python -I -B -X utf8 cl_mainline_overlap_20261221/plot_overlap.py
"""
from pathlib import Path
from hashlib import sha256
import matplotlib
matplotlib.use("Agg")
from matplotlib import pyplot as plt
from matplotlib.ticker import FuncFormatter
from matplotlib.lines import Line2D
here=Path(__file__).resolve().parent
b=(here/'CHECKS.txt').read_bytes()
assert sha256(b).hexdigest()=='b2502b2c7e6f740230b986d56ac0b884367d1178da5981c38d81ef7381a491d7'
lines=b.decode('utf8').splitlines()
seeds=('06','07','08')
interval=[]; signed=[]
for i,k in enumerate(seeds):
    row=next(v for v in lines if v.startswith('202610'+k+' common counts;'))
    x=lines[27+i].split()
    assert x[0]=='202610'+k
    interval.append([float(h)*100 for h in row.split()[-4:-2]])
    a,bb,net=map(float,(x[10],x[11],x[5]))
    assert abs(a+bb-net)<1e-8
    signed.append([a,bb,net])
navy='#182c40';muted='#42596b';teal='#056a65';blue='#1766a0';amber='#ad4b10';light='#e0e6eb'
plt.rcParams.update({'font.family':'Arial','font.size':12,'text.color':navy,
                     'axes.labelcolor':muted,'xtick.color':muted,'ytick.color':navy,
                     'figure.facecolor':'white','savefig.facecolor':'white','axes.unicode_minus':True})
fig=plt.figure(figsize=(12.6,5.32),dpi=180)
ax,bx=[fig.add_axes(box) for box in ([.106,.25,.337,.55],[.538,.25,.354,.55])]
def fl(x,y,msg,sz=12,color=navy,bold=False,align='left'):
    fig.text(x,y,msg,size=sz,color=color,weight='bold' if bold else 'normal',
             ha=align,va='center')
for a in (ax,bx):
    a.set_ylim(-.55,2.55)
    a.set_yticks([])
    a.set_axisbelow(True);a.grid(axis='x',c=light,lw=.65)
    a.tick_params(axis='x',length=0,labelsize=11.5,pad=8)
    for sp in a.spines.values():sp.set_visible(False)
    for h in (.5,1.5):a.axhline(h,c=light,lw=.6,zorder=0)
ax.set_xlim(0,102);ax.set_xticks([0,25,50,75,100]);ax.xaxis.set_major_formatter(FuncFormatter(lambda v,p:'%d%%'%v))
ax.axvline(50,c=muted,lw=1.15,ls=(0,(3,3)))
bx.set_xlim(-3.65,7.72);bx.set_xticks([-2,0,2,4,6])
bx.axvline(0,c=navy,lw=1.12,zorder=2)
fl(.036,.929,'a',17,teal,True);fl(.067,.929,'How often do both policies act?',16,navy,True)
fl(.067,.855,'Bounds on the share of S actions with N6 active',11.8,muted)
fl(.501,.929,'b',17,teal,True);fl(.531,.929,'What contributes to the net gain?',16,navy,True)
for xpos,c,text in [(.537,blue,'Additional gains'),(.703,amber,'Losses avoided')]:
    fig.lines.append(Line2D([xpos,xpos+.014],[.855,.855],color=c,lw=6,transform=fig.transFigure,
                           solid_capstyle='butt'))
    fl(xpos+.022,.855,text,11.6,c,True)
fl(.942,.855,'Net',11.6,navy,True,'center')
for i,k in enumerate(seeds):
    row=2-i
    ypos=.25+.55*((row+.55)/3.10)
    fl(.036,ypos,'Fit '+k,13,navy,True)
    l,h=interval[i]
    ax.plot([l,h],[row-.045,row-.045],lw=5,color=teal,solid_capstyle='butt')
    ax.vlines([l,h],row-.133,row+.043,lw=1.8,color=teal)
    ax.text((l+h)/2,row+.13,'%.1f–%.1f%%'%(l,h),ha='center',va='bottom',color=teal,
            size=12.4,weight='bold',bbox={'fc':'white','ec':'none','pad':.45})
    a,b1,net=signed[i]
    for v,y,c in ((a,row+.163,blue),(b1,row-.163,amber)):
        bx.barh(y,v,.194,color=c,zorder=3)
        bx.text(v+(.11 if v>=0 else -.11),y,('%+.2f'%v).replace('-','−'),size=11.6,weight='bold',
                color=c,va='center',ha='left' if v>=0 else 'right')
    fl(.942,ypos,'%+.2f'%net,12.8,navy,True,'center')
fl(.267,.134,'Day-weighted share among S actions',11.8,muted,False,'center')
fl(.725,.134,'Contribution to S over N6 on S-active windows (mm)',11.8,muted,False,'center')
fig.lines.append(Line2D([.036,.966],[.092,.092],color=light,lw=.9,transform=fig.transFigure))
fl(.036,.047,'AutoBot  /  nuPlan held-out     •     243 vehicle-days     •     Panel b includes S-only actions. Contributions use all 4,817 windows.',11.1,muted)
img=here/'overlap.png'
fig.savefig(img,dpi=180,metadata={'Software':'Matplotlib '+matplotlib.__version__})
plt.close(fig)
print('Figure',matplotlib.__version__,img,sha256(img.read_bytes()).hexdigest())
