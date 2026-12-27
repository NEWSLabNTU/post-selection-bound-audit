from pathlib import Path
import os,sys,hashlib
base=Path(__file__).resolve().parent
os.environ['MPLCONFIGDIR']=str(base/'mpl_local')
import matplotlib as mpl
mpl.use('Agg')
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.font_manager import FontProperties
print(sys.version,sys.argv,'mpl',mpl.__version__,'np',np.__version__)
for n,h in [('compression','ea30106bf1cb38fc5711c2381059fe5172a882ad45f4007c6f6ad413062d038d'),('weights','d3075245749fb4f3bae69b7174c494e0119753c0024616fdbc213fff48a37a4e')]:
    obs=hashlib.sha256((base/('records/'+n+'.txt')).read_bytes()).hexdigest()
    print(n,obs,'expected',h)
    assert obs==h
f=FontProperties(fname='C:/Windows/Fonts/msyh.ttc').get_name()
c1='#006c6c'; c2='#b44023'; ink='#132c42'; muted='#456176'; paper='#fbfaf6'
mpl.rcParams.update({'font.family':f,'axes.unicode_minus':False,'axes.spines.left':False,'axes.spines.top':False,'axes.spines.right':False,'axes.edgecolor':'#b9c6cc','xtick.color':muted,'ytick.color':muted,'font.size':11,'axes.facecolor':paper,'axes.axisbelow':True})
fig=plt.figure(figsize=(13.6,6.4),facecolor=paper)
fig.text(.046,.907,'整步成绩和最近距离，各自漏掉了什么？',fontsize=21,weight='bold',color=ink)
fig.text(.046,.843,'两组独立合成例。每窗均用三十帧平均位移误差，纵轴单位任意。',size=12,color=muted)
fig.text(.046,.75,'A    整步都亏，能否沿同一方向少走一点？',fontsize=14,weight='bold',color=ink)
fig.text(.53,.75,'B    同一个最近代表，压缩后还会出手吗？',fontsize=14,weight='bold',color=ink)
a=fig.add_axes([.091,.263,.375,.393]); b=fig.add_axes([.584,.263,.365,.393])
for ax in [a,b]:
    ax.grid(axis='y',color='#dde3e6');ax.tick_params(length=0,pad=6)
v=np.array([-1.,1.,1.])
def fun(x,t):return 1-np.abs(v-np.array(x)*t[:,None]).mean(axis=1)
t=np.array([0.,.2,.5,1.])
ya=fun([5,2,2],t);yb=fun([2,5,2],t)
print('endpoints and maxima',ya[-1],yb[-1],ya.max(),yb.max(),'expected -5/3 -5/3 0 1/3')
assert np.allclose([ya[-1],yb[-1],ya.max(),yb.max()],[-5/3,-5/3,0,1/3])
a.axhline(0,color=muted,lw=1)
a.plot(t,yb,color=c1,lw=3.7);a.plot(t,ya,color=c2,ls='--',lw=2.7)
a.scatter([.2,1.],[1/3,-5/3],s=58,c=[c1,ink],zorder=4)
a.set(xlim=(-.015,1.05),ylim=(-1.88,.7),xticks=[0,.2,.5,.75,1],yticks=[-1.5,-1,-.5,0,.5])
a.set_xlabel('叠加比例',color=muted,labelpad=8);a.set_ylabel('相对 CG 的改善',color=muted,labelpad=7)
a.text(.19,.46,'乙   最好 +1/3',color=c1,weight='bold');a.text(.072,-.52,'甲   最好不动',color=c2,weight='bold');a.text(.64,-1.63,'整步均 -5/3',color=ink)
xx=np.linspace(0,.5,1501);p=9.999+.001*xx
scores=np.round(p-np.abs(p-10),11)
aoff=scores<=9.9985
print('last closed position',xx[aoff][-1],'expected 1/4')
assert xx[aoff][-1]==.25
b.plot(xx[aoff],np.zeros(aoff.sum()),lw=3.5,color=c2)
b.plot([.25,.5],[10,10],color=c1,lw=3.5)
b.plot([.25,.25],[0,10],color=muted,ls=':',lw=1.6)
b.scatter([.25],[10],s=65,facecolors=paper,edgecolors=c1,linewidth=2,zorder=4)
b.scatter([0,.25,1/3],[0,0,10],s=55,c=[c2,c2,c1],zorder=4)
b.set(xlim=(-.009,.51),ylim=(-1,12),xticks=[0,.125,.25,.375,.5],yticks=[0,5,10])
b.set_xticklabels(['0','1/8','1/4','3/8','1/2'])
b.text(.05,1.15,'关门，收益 0',color=c2,weight='bold')
b.text(.3,8.03,'开门，收益 10',color=c1,weight='bold')
b.set_xlabel('先验从原赢家向最近代表移动的比例',color=muted,labelpad=8)
b.set_ylabel('压缩后 S 的改善',color=muted,labelpad=7)
fig.text(.046,.1,'两例的甲行增量都是 0。乙在五分之一步时仍能改善。',color=muted,size=11)
fig.text(.53,.1,'最近距离恒为 0.001。压缩后分数恰等于门槛时仍关门。',color=muted,size=11)
fig.savefig(base/'examples.png',dpi=145,facecolor=paper)
print('RESULT: PASS')