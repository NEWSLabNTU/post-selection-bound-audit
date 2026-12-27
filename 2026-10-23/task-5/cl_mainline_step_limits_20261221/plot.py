"""Generate the analytical figure from checked aggregates. No experimental data access."""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.font_manager import FontProperties
from pathlib import Path
import hashlib,io,runpy,contextlib
import numpy as np
here=Path(__file__).resolve().parent
p=here/'limits.py'
assert hashlib.sha256(p.read_bytes()).hexdigest()=='70f2c9e614c4d68eb6a47687f6e0a458dacaa7fc4b06b870d5c36008210e0c7f'
with contextlib.redirect_stdout(io.StringIO()) as b:
    obj=runpy.run_path(str(p))
assert hashlib.sha256((here/'LIMITS.txt').read_bytes()).hexdigest()=='6493c852bbc9db1679d2869ae5274f860a35178930acd174e8c761b71fecef11'
assert b.getvalue().splitlines()==(here/'LIMITS.txt').read_text('utf8').splitlines()
s,w,D,*_=obj['g']['values'][1]
ell=w+2*obj['g']['values'][1][12]
m=obj['minimum_m'](s,w,ell)
font=FontProperties(fname='C:/Windows/Fonts/msyh.ttc')
bold=FontProperties(fname='C:/Windows/Fonts/msyhbd.ttc')
ink,teal,rust,slate='#162E44','#007C76','#AE4A1A','#536779'
plt.rcParams.update({'font.size':11,'axes.spines.top':False,'axes.spines.right':False,
                     'axes.spines.left':False,'axes.edgecolor':'#B6C7D3','xtick.color':slate,'ytick.color':slate,
                     'axes.unicode_minus':False,'xtick.major.size':0,'ytick.major.size':0})
fig,(a,b)=plt.subplots(1,2,figsize=(12.1,4.65),dpi=136)
fig.subplots_adjust(wspace=.22,left=.058,right=.97,top=.77,bottom=.205)
def note(ax,x,y,t,col=ink,sz=11,ha='left',bf=False):
    ax.text(x,y,t,transform=ax.transAxes,fontproperties=bold if bf else font,color=col,ha=ha,fontsize=sz)
for ax in (a,b):
    ax.set_axisbelow(True)
    ax.grid(axis='y',color='#DFE7ED',lw=.84)
    ax.tick_params(pad=6)
    note(ax,.5,-.24,'缩步比例',ha='center')
note(a,-.07,1.255,'A   07 要追平 S，N6 至少须移动多少？',sz=14,bf=True)
note(a,-.07,1.10,'全体日权平均位移的必要下限（mm）',slate,10.4)
x0=1-D/m
xs=sorted([*np.linspace(.20,.976,1251),x0])
mn=lambda r:obj['fixed'](s,w,ell,r)
a.fill_between(xs,52.990649,[mn(r) for r in xs],color='#DCEFEA')
a.plot(xs,[mn(r) for r in xs],color=teal,lw=2.5)
a.set(xlim=(.2,1.),ylim=(51.5,69.3),yticks=[53,57,61,65,69],xticks=[.2,.4,.5,.6,.8,1.])
a.axhline(ell,ls='--',lw=1.1,color=slate)
a.text(.22,53.7,'已知下界 52.99',color=slate,fontproperties=font,fontsize=10)
for r,label,pt in [(.5,'半步  64.95',(.292,66.55)),(.6,'0.60 需 62.48',(.628,64.1)),(x0,'最低 58.16  @ 0.922',(.520,55.6))]:
    a.scatter(r,mn(r),c=teal,s=31,zorder=4,edgecolor='white')
    a.annotate(label,(r,mn(r)),pt,color=ink,fontproperties=font,fontsize=10.4,arrowprops=dict(arrowstyle='-',color=slate,lw=.85))
note(b,-.07,1.255,'B   读前固定一点，最多会漏掉多少收益？',sz=14,bf=True)
note(b,-.07,1.10,'最坏漏峰量占 N6 平均位移的比例',slate,10.4)
x=np.linspace(.32,.78,1001)
b.plot(x,[obj['both'](t) for t in x],lw=2.55,c=rust)
b.plot(x,[obj['plus'](t) for t in x],lw=2.55,c=teal,ls=(0,(4,1.6)))
b.set(xlim=(.32,.78),ylim=(.14,.41),yticks=[.15,.2,.25,.3,.35,.4],xticks=[.35,.4,.5,.6,.7,.75])
b.axvline(.6,color=slate,zorder=0,ls=':',lw=1.1)
for r,fn,col in [(.5,'both',rust),(.6,'both',rust),(.6,'plus',teal),(obj['a0'],'plus',teal)]:
    b.scatter(r,obj[fn](r),c=col,s=37,zorder=4,edgecolor='white')
for xx,yy,tx,color in [(.345,.374,'不限制全步收益',rust),(.610,.286,'0.300',rust),(.535,.177,'0.200',teal),(.344,.233,'全步收益非负',teal),(.668,.154,'0.172',teal)]:
    b.text(xx,yy,tx,color=color,fontproperties=font,fontsize=10.4)
b.annotate('半步  0.250',(.5,.25),(.46,.322),color=rust,fontproperties=font,fontsize=10.1,arrowprops=dict(arrowstyle='-',color=rust,lw=.8))
fig.text(.02,.025,'A 仅表示达到目标的必要条件。B 保留原有零步和全步作比较，曲线给出理论最坏值，未使用新格结果。',fontsize=10,color=slate,fontproperties=font)
with (here/'limits.png').open('xb') as f:
    fig.savefig(f,format='png',facecolor='white',metadata={'Software':'Matplotlib'})
