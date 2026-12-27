"""Figure for Step sensitivity. Run from T5:
python -IB -X utf8 cl_mainline_short_step_20261221/plot_step.py
"""
import io, runpy, contextlib, hashlib
from pathlib import Path
import matplotlib as mpl
mpl.use('Agg')
import matplotlib.pyplot as plt
import numpy as np
root=Path(__file__).resolve().parent
p=root/'step.py'
assert hashlib.sha256(p.read_bytes()).hexdigest()=='7b71f53f02ee4a028fa12067c31305bcb71d236c203f744f499ba6cce8b480db'
with contextlib.redirect_stdout(io.StringIO()) as s:r=runpy.run_path(str(p))
assert s.getvalue().splitlines()==(root/'STEP.txt').read_text('utf8').splitlines()
print('matplotlib',mpl.__version__,'numpy',np.__version__)
q=r['v7']['x'];w=r['v7']['y'];delta=r['delta'];net=r['net']
c0='#152f46';c1='#077e76';c2='#a7491a';c3='#576d87';grid='#dce4eb'
plt.rcParams.update({'font.size':10,'axes.spines.top':False,'axes.spines.right':False,'axes.edgecolor':'#aec1cf','text.color':c0,
                     'axes.labelcolor':c0,'axes.titlecolor':c0,'xtick.color':c3,'ytick.color':c3,'mathtext.fontset':'dejavusans'})
fig,(f,h)=plt.subplots(1,2,figsize=(12.15,4.95),dpi=150)
fig.subplots_adjust(left=.074,right=.972,top=.745,bottom=.201,wspace=.24)
fig.text(.022,.929,'Can a shorter N6 step match S?',size=17,weight='bold')
fig.text(.023,.866,'AutoBot nuPlan   /   Seed 07     •     Original N6 gate and direction     •     Full vehicle-day weights',color=c3,size=11)
rr=np.linspace(0,1,2001)
for ax in [f,h]:
    ax.set_xlim(-.005,1.015);ax.set_xticks([0,.25,.5,.75,1.],['0','0.25','0.5','0.75','1'])
    ax.grid(axis='y',color=grid,lw=.8)
    ax.axvline(.5,color='#8ca1b5',lw=1.,ls=':')
    ax.tick_params(length=0,pad=5)
f.set_title('A   Two synthetic cases with identical endpoints',loc='left',pad=10,size=11,weight='bold')
f.set_ylim(-.2,9.52);f.set_yticks(range(0,10,2));f.set_xlabel('Fraction of the original step',labelpad=6)
f.set_ylabel('Gain over calibration (mm)',labelpad=8)
f.axhline(q,ls='--',color=c3,lw=1.1)
f.text(.022,q+.23,'S   7.411',ha='left',size=10,color=c3)
for case,color,offset in [('linear',c0,-.66),('curved',c1,.5)]:
    y=[net(t,case)[0] for t in rr]
    val=net(.5,case)[0]
    f.plot(rr,y,color=color,lw=2.2)
    f.scatter([.5],[val],s=34,ec='white',zorder=3,color=color)
    f.text(.5,val+offset,f'{val:.3f}',ha='center',size=10,color=color,weight='bold')
f.plot(1,w,marker='o',clip_on=False,ms=5.5,color=c0)
f.text(.99,w-1.0,'N6   2.866',ha='right',size=9.5,color=c0)
h.set_title('B   What any successful shortening would require',loc='left',pad=10,size=11,weight='bold')
h.set_ylim(-.1,5.25);h.set_yticks(range(6))
h.set_xlabel('Fraction chosen for one additional measurement',labelpad=6)
h.set_ylabel('Necessary gain at that fraction (mm)',labelpad=8)
for goal,color,lab in [(q,c1,'Match S'),(q-delta,c2,r'Leave a gap of at most $\Delta$')]:
    h.plot(rr,np.minimum(rr*goal,(1-rr)*goal+rr*w),lw=2.2,color=color,label=lab)
    h.scatter([.5],[goal/2],s=34,ec='white',zorder=3,color=color)
    h.text(.485,goal/2+.12,f'{goal/2:.3f}',ha='right',color=color,size=10,weight='bold')
h.legend(frameon=True,framealpha=1.,edgecolor='none',facecolor='white',loc='upper left',fontsize=9,handlelength=1.65,borderpad=.08)
fig.text(.023,.041,'Only the original endpoints are observed. Panel B gives necessary conditions from concavity, with no sampling interpretation.',size=9.5,color=c3)
fig.savefig(root/'step.png',dpi=155,facecolor='white')
