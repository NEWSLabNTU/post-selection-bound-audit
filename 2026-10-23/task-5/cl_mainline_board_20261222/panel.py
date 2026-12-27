"""Run python -IB -X utf8 cl_mainline_board_20261222/panel.py in T5."""
from pathlib import Path
import hashlib,sys,numpy as np,matplotlib
matplotlib.use('Agg')
from matplotlib import pyplot as plt
from matplotlib.font_manager import FontProperties
here=Path(__file__).resolve().parent
def lines(n,h):
    x=(here/n).read_bytes()
    assert hashlib.sha256(x).hexdigest()==h
    return x.decode('utf8').splitlines()
m=lines('NET07.txt','e7b300f069cd6a8725b4d5a41d7809858efefc4bbfe68e5cd63084ddb2616719')
w=lines('TWINS.txt','96d933f371689e7717b046c1aa1c961da594681c759911d180cef0e375e7541d')
D,da,h,b0,b1=map(float,m[3].split()[2:7])
p=b1;cb=-b0
xx=[list(map(float,w[j-1].split()[8:])) for j in (36,39,37)]
assert all(abs(x[0]+x[1]-da)<1e-8 for x in xx)
font=FontProperties(fname='C:/Windows/Fonts/msyh.ttc')
strong=FontProperties(fname='C:/Windows/Fonts/msyhbd.ttc')
fig=plt.figure(figsize=(12.8,6.45),dpi=145,facecolor='white')
ink='#162f43';grey='#445d70';sea='#006e6c';red='#a93720';mid='#87580a'
def txt(x,y,v,sz=11,c=ink,b=False):
    fig.text(x,y,v,fontproperties=strong if b else font,color=c,fontsize=sz,va='center')
txt(.046,.926,'共同出手窗的分歧有多大，能否判断谁净胜？',19,ink,True)
txt(.047,.858,'AutoBot   /   3 秒首选 ADE    ·    同一数据域的三颗拟合共用案例    ·    均按全体分母计算',11.4,grey)
txt(.048,.749,'A    共同窗占全体绝对差额的比例下界',13,ink,True)
txt(.521,.749,'B    仅 S 出手的贡献，决定共同窗净额的符号',13,ink,True)
txt(.048,.694,'原策略的汇总点值推导，标签就近显示',10.5,grey)
txt(.521,.694,'nuPlan 07    /    共同窗净额 = 3.8082 − 仅 S 出手净额',10.5,grey)
a=fig.add_axes([.138,.233,.305,.39]);b=fig.add_axes([.562,.221,.389,.41])
labels=[('nuPlan' if i<3 else 'WOMD')+'   0'+str(i%3+6) for i in range(6)]
ys=[6,5,4,2.4,1.4,.4];xs=[float(r.split()[12])*100 for r in m[2:8]]
a.axvline(50,c='#b0bcc5',zorder=0,ls=(0,(3,3)),lw=1.05)
for i,(y,x) in enumerate(zip(ys,xs)):
    color=sea if i<3 else '#4864a1'
    a.barh(y,x,height=.53,color=color)
    a.text(x+1,y,'%.2f%%'%x,va='center',size=10.6,bbox=dict(facecolor='white',edgecolor='none',pad=.25),color=color,fontweight='bold' if i==1 else 'normal')
a.set_xlim(0,64);a.set_xticks([0,10,20,30,40,50,60]);a.set_yticks(ys,labels,fontproperties=font,fontsize=10.4);a.spines['left'].set_visible(False)
a.set_xlabel('绝对差额份额（%）',fontproperties=font,labelpad=7,color=grey,fontsize=10.6)
# B versus G. Fill only the elementary amount polygon, not a fitted feasibility region.
gx=np.linspace(0,p+cb,1001)
lb=np.maximum(-gx,gx-2*cb);ub=np.minimum(gx,2*p-gx)
for lo,hi,c in [(-6,h,'#d5efea'),(h,da,'#fbebc9'),(da,8,'#f8dcd4')]:
    low=np.maximum(lb,lo);up=np.minimum(ub,hi)
    b.fill_between(gx,low,up,where=(low<=up),color=c,zorder=1)
b.plot([0,p,p+cb,cb,0],[0,p,p-cb,-cb,0],color=grey,lw=1.2)
for ht,c in [(da,red),(h,mid)]:b.axhline(ht,c=c,ls='--',lw=.9,zorder=2)
b.plot([xx[0][3]]*3,[z[0] for z in xx],color=ink,ls=':',lw=1.2)
for r,c in zip(xx,[sea,mid,red]):
    b.scatter(r[3],r[0],s=43,c=c,edgecolors='white',lw=1,zorder=3)
    b.text(r[3]+.34,r[0]+.03,'%+.3f mm'%r[1],va='center',color=c,size=10.3,fontweight='bold')
for x,y,label,c in [(9.9,5.18,'共同窗净负',red),(.15,2.59,'正且未过半',mid),(4.72,-2.37,'净贡献过半',sea)]:
    b.text(x,y,label,color=c,fontproperties=strong,fontsize=10.3)
b.set_xlim(-.1,12.95);b.set_ylim(-5.5,7.95);b.set_yticks([-5,0,h,da,7],['−5','0','1.536','3.808','7'])
b.set_xlabel('仅 S 出手的绝对收益总额（mm）',fontproperties=font,labelpad=7,color=grey,fontsize=10.6)
b.set_ylabel('仅 S 出手的净额（mm）',fontproperties=font,labelpad=6,color=grey,fontsize=10.6)
for ax in (a,b):
    for s in ['top','right']:ax.spines[s].set_visible(False)
    for s in ['left','bottom']:ax.spines[s].set_color('#b3c4cc')
    ax.tick_params(axis='both',colors=grey,length=0,pad=5)
txt(.047,.081,'左图分母是全体逐窗两臂误差之差的加权绝对总量。右图轮廓为金额外界，三点标注共同窗净贡献，均为合成例。',10.7,ink)
txt(.047,.038,'三例的共同窗绝对差额同为 27.345 mm。格内日权出手率按混合平均匹配，未重现原样本或统计带。',10.5,grey)
fig.savefig(here/'common.png')
print(sys.version.split()[0],np.__version__,matplotlib.__version__)
