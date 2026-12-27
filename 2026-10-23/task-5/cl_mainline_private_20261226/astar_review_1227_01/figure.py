"""Illustrations from closed-form constructions only. Never imports any scoring module."""
from pathlib import Path
import numpy as np, hashlib, sys, os, io
base=Path(__file__).parent
os.environ['MPLCONFIGDIR']=str(base/'records'/'plotcache')
import matplotlib as mpl
mpl.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.font_manager import FontProperties
from matplotlib.ticker import FuncFormatter
font=r'C:\Windows\Fonts\msyh.ttc'
ft=lambda s: FontProperties(fname=font,size=s)
print(sys.version,np.__version__,mpl.__version__,font)
seed=2727667
rng=np.random.default_rng(seed)
p=np.full((10,2),160)
dr=rng.multinomial(3200,p.ravel()/3200,2000).reshape(-1,10,2)
y=np.maximum(dr[:,:,0]-dr[:,:,1],0).sum(axis=1)/(3*np.sqrt(2)*3200)
q=np.quantile(y,[.025,.975])
print('seed, mean, quantiles, zero',seed,y.mean(),q,(y==0).sum(),'expected endpoints same as boundary.py')
assert np.allclose(q,[.0011785113019775792,.010901229543292607],rtol=0,atol=1e-12)
ink='#142D43';muted='#465F70';red='#B94B27';blue='#13609A';green='#007669'
fig=plt.figure(figsize=(13.7,5.95),dpi=132,facecolor='white')
def label(fig,x,y,s,sz,col=ink,**kw):fig.text(x,y,s,fontproperties=ft(sz),color=col,**kw)
label(fig,.047,.915,'一次小步能否赚到，与重抽下端是否为正，是两个问题',20)
label(fig,.048,.851,'合成反例  ·  每窗 30 帧，按帧平均距离  ·  以下均非真实模型读数',11,muted)
a,b=[fig.add_axes([x,.22,.394,.483]) for x in [.092,.573]]
for ax in (a,b):
    ax.spines[['right','top','left']].set_visible(False)
    ax.spines['bottom'].set_color('#8097A6')
    ax.tick_params(axis='both',labelsize=10,color='#8CA4B1',labelcolor=muted)
    ax.tick_params(axis='y',length=0,pad=6)
    ax.grid(axis='y',color='#DCE5EA',lw=.8)
    ax.set_axisbelow(True)
label(fig,.05,.758,'A    单位步打平，半步能严格胜出',14)
label(fig,.532,.758,'B    原样本没有收益，重抽下端却为正',14)
t=np.linspace(0,1,501)
a.plot(t,1-abs(1-2*t),color=green,lw=2.8,zorder=4)
a.plot(t,2*t-2*t*t,color=blue,lw=2,ls='--',zorder=3)
a.plot(t,2*t,color=red,lw=1.7,ls=':')
a.scatter([.5,1],[1,0],s=46,c=green,zorder=5)
a.set(xlim=(-.015,1.035),ylim=(-.05,1.55),xticks=[0,.25,.5,.75,1],yticks=[0,.5,1,1.5])
a.set_ylabel('相对最优直接修正的改善（mm）',fontproperties=ft(10),color=muted)
a.set_xlabel('共同倍数 t',fontproperties=ft(11),color=muted,labelpad=7)
a.text(.705,1.19,'投影上界',fontproperties=ft(10.5),color=red)
a.text(.48,1.067,'实得 1 mm',fontproperties=ft(11),ha='right',color=green)
a.text(.50,.30,'二次下界',fontproperties=ft(10.5),ha='center',color=blue)
bins=np.arange(0,.0161,.0005)
ct,_=np.histogram(y,bins)
b.bar(bins[:-1]*1000,ct,width=.46,align='edge',color='#82B8CB')
b.axvline(0,color=ink,lw=1.6)
for z in q:b.axvline(1000*z,color=red,lw=1.5,ls='--')
b.set(xlim=(-.65,16.1),ylim=(0,max(ct)*1.14),xticks=[0,4,8,12,16])
b.set_xlabel('重抽斜率（千分之一毫米）',fontproperties=ft(11),color=muted,labelpad=7)
b.set_ylabel('重抽次数',fontproperties=ft(10),color=muted,labelpad=5)
b.text(.49,.89,'原样本斜率为 0',fontproperties=ft(11),color=ink,transform=b.transAxes)
b.text(.49,.78,'下端为 1.179',fontproperties=ft(11),color=red,transform=b.transAxes)
label(fig,.05,.040,'左图取精确解，残差长度为 1，S 同向走 2。',10,muted)
label(fig,.532,.040,'右图有 10 个均衡块。虚线是 2,000 次配对重抽的两端分位。',10,muted)
buf=io.BytesIO()
fig.savefig(buf,format='png')
data=buf.getvalue()
with (base/'direction_and_resampling.png').open('xb') as f:f.write(data)
print('png',len(data),hashlib.sha256(data).hexdigest())
print('RESULT: PASS')