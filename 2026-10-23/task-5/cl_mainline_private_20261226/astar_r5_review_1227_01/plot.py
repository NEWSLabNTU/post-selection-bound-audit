"""Two illustrations of the same stationary null with one constant action (panels A and B)."""
from pathlib import Path
import sys,os,io,hashlib
root=Path(__file__).parent
os.environ['MPLCONFIGDIR']=str(root/'records'/'cache')
import matplotlib as mpl
mpl.use('Agg')
from matplotlib.font_manager import FontProperties
import matplotlib.pyplot as plt
import numpy as np
print(sys.version,'matplotlib',mpl.__version__,'numpy',np.__version__)
r=(root/'records'/'direct_loss.txt').read_text(encoding='utf-8-sig').splitlines()
row=next(line for line in r if line.startswith('constant vector first [A,l,r,2A-r]'))
p,l,u,f=map(float,row.split()[-4:])
hits=int(next(line for line in r if line.startswith('constant vector percentile,')).split('both- ')[1].split()[2])
v=60*.1/np.hypot(1,.1)
t=np.linspace(0,1,301)
loss=(np.hypot(100,10-60*t)+100+v*t+100)/3
print('observed',2*p-u,'expected',f)
assert abs(2*p-u-f)<1e-9
print('observed at t=0,1',loss[0],loss[-1],'expected',r[21])
assert np.allclose(loss[[0,-1]],list(map(float,r[21].split()[-2:])))
font=r'C:\Windows\Fonts\msyh.ttc';ft=lambda n:FontProperties(fname=font,size=n)
fig=plt.figure(figsize=(13,5.45),dpi=136,facecolor='white')
ink='#102F46';sub='#476174';red='#B03D25';blue='#106694';green='#007768'
def put(x,y,s,sz,c=ink):
    fig.text(x,y,s,color=c,fontproperties=ft(sz))
put(.035,.905,'总体上加一步都无益，样本上两条带却同时为正',19)
put(.035,.838,'合成反例   /   所有场景使用同一个 S    ·    直接修正可按组取任意正负权重    ·    每批 3,250 个场景',11,sub)
a=fig.add_axes([.09,.235,.365,.458]);b=fig.add_axes([.603,.235,.36,.458])
for ax in (a,b):
    ax.spines[['top','right','left']].set_visible(False)
    ax.spines['bottom'].set_color('#8198AC')
    ax.tick_params(axis='both',labelsize=10,color='#8CA4B1',labelcolor=sub)
    ax.tick_params(axis='y',length=0,pad=7)
    ax.set_axisbelow(True)
put(.04,.741,'A   总体损失在零步最低',13)
put(.519,.741,'B   第一批的重抽区间均排除了零',13)
a.grid(axis='y',color='#DFE6EA',lw=.8)
a.plot(t,loss-loss[0],color=blue,lw=2.8)
a.set(xlim=(-.025,1.025),ylim=(-.25,6.2),yticks=[0,2,4,6])
a.set_ylabel('额外误差（mm）',fontproperties=ft(10),color=sub)
a.set_xlabel('S 的共同倍数',fontproperties=ft(10.5),color=sub)
a.scatter([0,1],[0,loss[-1]-loss[0]],c=blue,s=42,zorder=4)
a.text(.96,5.55,'整步多错 %.3f mm'%(loss[-1]-loss[0]),ha='right',fontproperties=ft(10.5),color=blue)
b.axvline(0,color=ink,ls='--',lw=1.55)
b.set(xlim=(-.27,4.75),ylim=(0,2.15),xticks=[0,1,2,3,4],yticks=[.53,1.41])
b.set_yticklabels(['反射带','分位带'],fontproperties=ft(11))
b.set_xlabel('斜率（mm / 单位倍数）',fontproperties=ft(10.5),color=sub)
for h,L,U,col in [(1.41,l,u,red),(.53,f,2*p-l,green)]:
    b.plot([L,U],[h,h],color=col,lw=4,solid_capstyle='round')
    b.scatter([p],[h],s=64,color=col,zorder=3)
    for xx in (L,U):b.text(xx,h+.13,'%.3f'%xx,ha='center',fontproperties=ft(10),color=col)
b.text(.1,1.96,'总体斜率为 0',fontproperties=ft(10),color=ink)
put(.04,.059,'每个倍数都已允许直接修正重新调到最优。',10.5,sub)
put(.518,.059,'300 批中有 %d 批同时判正。这是压力测试，不是实测预测。'%hits,10.5,sub)
buf=io.BytesIO()
fig.savefig(buf,format='png')
data=buf.getvalue()
with (root/'common_step.png').open('xb') as f:f.write(data)
print('png sha256',hashlib.sha256(data).hexdigest())
print('RESULT: PASS')