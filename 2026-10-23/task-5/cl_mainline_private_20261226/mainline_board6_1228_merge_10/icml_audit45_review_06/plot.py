"""Plot computed quantities from the rank experiment. No other data."""
from pathlib import Path
import sys,hashlib,math,re
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Circle
P=Path(__file__).resolve().parent
r=(P/'records'/'rank.txt').read_bytes()
print(sys.version,matplotlib.__version__,'observed',hashlib.sha256(r).hexdigest(),'expected e2d56bbecf8a31a6dad61dd718fd960dd00420e0d2d388dc379b407a3a405563')
assert hashlib.sha256(r).hexdigest()=='e2d56bbecf8a31a6dad61dd718fd960dd00420e0d2d388dc379b407a3a405563'
rows=[x.split() for x in r.decode('utf-8-sig').splitlines() if ' real Z ' in x]
ns=[[float(s[s.index('Z')+1]),float(s[-1])] for s in rows]
print('three pairs',ns)
assert len(ns)==3 and ns[0][0]==ns[1][0] and ns[1][1]<0
plt.rcParams.update({'font.family':'DejaVu Sans','font.size':11})
fig=plt.figure(figsize=(11.5,5.8),dpi=155,facecolor='white')
fig.text(.06,.931,'The same gain over a point forecast can conceal opposite results',size=17,weight='bold')
fig.text(.06,.872,'Toy example   /   Two equally frequent groups, the same median and two legal actions. All gates are open.',size=11,color='#333')
xg=[.246,.335]
ink='#181c20';blue='#00567d';red='#933616'
def law(cx,cy,axis):
    ax=fig.add_axes([cx-.035,cy-.053,.07,.106],aspect='equal')
    ax.set(xlim=(-1.55,1.55),ylim=(-1.55,1.55));ax.axis('off')
    u,v=[(1,0),(0,1)][axis]
    ax.plot([-u,u],[-v,v],lw=1.4,color='#72777b')
    ax.scatter([-u,0,u],[-v,0,v],s=[91,45,91],facecolor='#a0acb5',linewidths=.5,edgecolors='#44505a')
    ax.scatter([0],[0],marker='+',s=26,color='k',lw=1.3)
def label(x,y,s,**kw):
    fig.text(x,y,s,ha='center',va='center',**kw)
label(.29,.756,'Actual error spread',weight='bold')
for x,s in zip(xg,['Group 1','Group 2']):label(x,.714,s,size=10)
for x,s in [(.535,'Gain vs. nearest\nto the median'),(.82,'Gain vs. best single\naction for both groups')]:
    label(x,.739,s,weight='bold')
    fig.add_artist(plt.Line2D([x,x],[.224,.662],transform=fig.transFigure,c='#bec6ca',lw=1))
for y in [.68,.212]:
    fig.add_artist(plt.Line2D([.06,.956],[y,y],transform=fig.transFigure,c=ink,lw=.85))
for i,(desc,laws) in enumerate([('Matched',(0,1)),('Common',(0,0)),('Reversed',(1,0))]):
    y=[.599,.448,.297][i]
    fig.text(.06,y,desc,va='center',weight='bold',size=12)
    for x,rn in zip(xg,laws):law(x,y,rn)
    for j,x in enumerate([.535,.82]):
        val=ns[i][j];pos=x+val*.405;col=blue if val>0 else red
        fig.add_artist(plt.Line2D([x,pos],[y,y],transform=fig.transFigure,c=col,lw=12,solid_capstyle='butt'))
        fig.text(pos+(.008 if val>0 else -.008),y,f'{val:+.3f}',ha='left' if val>0 else 'right',va='center',weight='bold',color=col)
fig.text(.06,.133,'The scoring rule always assumes horizontal spread in group 1 and vertical spread in group 2.',size=11)
fig.text(.06,.079,'Values are mean reductions in distance (mm). The best fixed action uses the true pooled law as a benchmark.',size=11)
with (P/'same_gain.png').open('xb') as f:fig.savefig(f,format='png')
print('png',hashlib.sha256((P/'same_gain.png').read_bytes()).hexdigest())