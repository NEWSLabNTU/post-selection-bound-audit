"""python -I -B cl_mainline_geometry_audit_20261220/plot.py. Inputs are arithmetic outputs in VERIFIED.txt."""
from pathlib import Path
import matplotlib as mpl
mpl.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.ticker import FormatStrFormatter
p=Path(__file__).resolve().parent
r=(p/'VERIFIED.txt').read_text(encoding='utf-8-sig').splitlines()
assert r[-1]=='COMPLETE'
tab=[l.split() for l in r if l.startswith(('all 20261','on_A 20261','all pool ','on_A pool '))]
assert len(tab)==8
x,y=map(float,next(l for l in r if l.startswith('pooled 6.')).split()[1:3])
t=2/3
d,lb,_,v,n=map(float,tab[6][4:9])
col='#142d41';teal='#046d66';amber='#ad4906';muted='#506678';grid='#dce4eb'
mpl.rcParams.update({'font.family':'DejaVu Sans','font.size':10.2,'axes.spines.top':False,'axes.spines.right':False,'axes.edgecolor':grid,'axes.labelcolor':col,'text.color':col,'xtick.color':muted,'ytick.color':muted,'axes.titleweight':'bold','axes.titlelocation':'left','axes.axisbelow':True})
fig,(ax,bx)=plt.subplots(1,2,figsize=(12.1,5.45),gridspec_kw={'width_ratios':[1.04,1]})
fig.subplots_adjust(left=.082,right=.971,bottom=.245,top=.767,wspace=.29)
fig.text(.047,.923,'Can smaller output changes still beat the original correction?',size=16.3,weight='bold')
fig.text(.047,.862,'AutoBot   /   nuPlan holdout   /   4,817 windows   /   weighted 3 s top-1 ADE   /   post hoc arithmetic',color=muted,fontsize=10.5)
ax.set_title('A   Pooled gain above calibration',pad=10,fontsize=11.5)
ax.set(xlim=(0,55),ylim=(0,7),xlabel='Mean displacement from C (mm)',ylabel='ADE reduction (mm)')
ax.grid(color=grid,lw=.65)
ax.plot([0,d/t],[0,x],color=teal,lw=2.2)
ax.scatter([0,d/t],[0,x],s=50,color=teal,zorder=4,clip_on=False)
ax.plot([0,d,d],[v,v,0],color=teal,ls=(0,(3,4)),lw=1)
ax.scatter([d],[v],facecolors='white',edgecolors=teal,lw=2.1,s=72,zorder=5)
ax.text(d-2,v+.43,'Use S with probability 2/3\n30.60 mm, gain 4.216',ha='right',color=teal,fontsize=9.3)
ax.text(d/t-1.5,x+.19,'S    45.90, 6.324',ha='right',weight='bold',color=teal,fontsize=9.7)
ax.plot([lb,lb],[0,y],color=amber,ls=(0,(3,4)),lw=1)
ax.annotate('',xy=(54,y),xytext=(lb,y),arrowprops=dict(arrowstyle='->',lw=2,color=amber,shrinkA=0,shrinkB=0))
ax.scatter([lb],[y],s=95,marker='|',lw=2.5,color=amber)
ax.text(53.5,y-.35,'N6    gain 2.530\nmovement ≥ 38.829',color=amber,ha='right',va='top',weight='bold',fontsize=9.3)
ax.text(1.25,.23,'C',color=muted,ha='right',va='bottom')
bx.set_title('B   Sufficient ranges for both comparisons',pad=10,fontsize=11.5)
bx.set_xlim(.16,1.02);bx.set_ylim(-.6,4.65)
bx.set_xticks([.2,.4,.6,.8,1.]);bx.set_xlabel('Probability of using S instead of C')
bx.set_yticks([3.6,2.6,1.6,.24],['06','07','08','Pooled'])
bx.grid(axis='x',color=grid,lw=.65);bx.tick_params(axis='y',length=0)
l=max(float(t0[2]) for t0 in tab[:6]);u=min(float(t0[3]) for t0 in tab[:6])
bx.axvspan(l,u,color='#d0eee8')
for i,y0 in enumerate([3.6,2.6,1.6,.24]):
    for j,c in enumerate([col,teal]):
        low,high=map(float,tab[2*i+j][2:4]);y=y0+(.14 if j==0 else -.14)
        bx.plot([low,high],[y,y],lw=3.7,color=c,solid_capstyle='butt',label=('All windows' if j==0 else 'S-active mask') if not i else None)
        bx.scatter([low,high],[y,y],s=24,lw=1.2,facecolors=['white','white'],edgecolors=c,zorder=3)
bx.axvline(t,color=amber,ls='--',lw=1.4)
bx.text(t+.012,4.15,'2/3',weight='bold',color=amber)
bx.axhline(.95,lw=1,color=grid)
bx.legend(loc='upper left',bbox_to_anchor=(0,1.025),borderaxespad=.3,ncol=2,frameon=False,fontsize=8.7,handlelength=1.5,columnspacing=1.3)
fig.text(.047,.096,'Each segment gives higher gain and less movement than unchanged N6 in expectation over independent use of S.',fontsize=9.5)
fig.text(.047,.045,'The mask zeros other windows for both arms. Ranges are algebraic and describe this sample only. No new evaluation.',fontsize=9.2,color=muted)
fig.savefig(p/'movement.png',dpi=162,facecolor='white')
print('matplotlib',mpl.__version__,l,u)
