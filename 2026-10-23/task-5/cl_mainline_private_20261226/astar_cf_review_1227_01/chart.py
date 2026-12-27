"""Cross-fit diagnostic, synthetic. The right panel is an exact balanced population, no draws."""
import os,io,sys,hashlib
from pathlib import Path
root=Path(__file__).resolve().parent
os.environ['MPLCONFIGDIR']=str(root/'records'/'cache')
import matplotlib as mpl
mpl.use('Agg')
from matplotlib.font_manager import FontProperties as FP
import matplotlib.pyplot as plt
import numpy as np
print(sys.version,'matplotlib',mpl.__version__,'numpy',np.__version__)
rows=(root/'records'/'crossfit.txt').read_text(encoding='utf-8-sig').splitlines()
def count(t,k):return int(next(s for s in rows if s.startswith(t+' '+k+' mean ')).split('double- ')[1].split()[3])
modes=['same','CF','CFfixed','known'];data=np.asarray([[count(t,k) for t in modes] for k in ['constant','variable']])
print('observed',data.tolist(),'expect previous + measured CF',[[265,96,152,8],[262,94,162,8]])
assert np.array_equal(data,[[265,96,152,8],[262,94,162,8]])
def curve(d):
    h=.1;qm=np.hypot(1+d,h);qp=np.hypot(1-d,h)
    v=6/np.hypot(1,h)
    z=10*h*(1/qm+1/qp)-v/3
    gap=100*((qm+qp)/2-np.hypot(1,h))/3
    m=(1800*(1/qm+1/qp)+v*v)/300
    return z,z-np.sqrt(np.maximum(0.,2*gap*m))
at=curve(.8)[0]
print('d=.8 projected signal observed',at,'expected',3.0367617708048313)
assert abs(at-3.0367617708048313)<1e-8
fp=lambda s:FP(fname=r'C:\Windows\Fonts\msyh.ttc',size=s)
ink='#142F44'; muted='#415E70';blue='#196499';red='#A74124';green='#007666'
fig=plt.figure(figsize=(13,5.9),dpi=140,facecolor='white')
def write(x,y,msg,size,c=ink):fig.text(x,y,msg,fontproperties=fp(size),color=c)
write(.035,.913,'换折能减少误判，仍须扣掉直接修正可追回的部分',19)
write(.035,.847,'合成检验    /    总体最优处的收益斜率为零    ·    300 批，每批 3,250 个独立场景    ·    各折按速度组配权',11,muted)
write(.04,.754,'A   两条带同时判正的批数',13)
write(.543,.754,'B   换到无限多新场景，斜率仍会偏正',13)
a=fig.add_axes([.166,.218,.295,.445]);b=fig.add_axes([.615,.218,.345,.445])
for ax in (a,b):
    ax.spines[['top','right','left']].set_visible(False);ax.spines['bottom'].set_color('#A1B2BC')
    ax.tick_params(axis='both',labelsize=10,color='#8DA4B0',labelcolor=muted)
    ax.tick_params(axis='y',length=0,pad=7);ax.set_axisbelow(True)
a.grid(axis='x',color='#E2E9ED',lw=.8)
y=np.arange(4)[::-1]
a.set_xlim(0,305);a.set_ylim(-.45,3.5)
a.set_yticks(y,['同折配权','交叉拟合，每抽重配','交叉拟合，固定权重','已知总体最优'],fontproperties=fp(10.5))
for delta,z,c in [(.155,data[0],blue),(-.155,data[1],green)]:
    a.barh(y+delta,z,.26,color=c)
    for xx,yy in zip(z,y+delta):a.text(xx+5,yy,str(xx),color=c,va='center',fontsize=10)
a.set_xticks([0,75,150,225,300])
write(.169,.684,'■  固定 S',10,blue);write(.283,.684,'■  随场景变化的 S',10,green)
b.grid(axis='y',color='#E2E9ED',lw=.8);d=np.linspace(-.91,.91,501)
z,lo=curve(d);b.axhline(0,color=ink,lw=1.2,ls='--')
b.plot(d,z,color=red,lw=2.5);b.plot(d,lo,color=blue,lw=2.5)
b.set_xlim(-.95,.95);b.set_ylim(-2.1,6.45);b.set_xticks([-.8,-.4,0,.4,.8])
b.set_xlabel('训练端水平配偏 d（100 mm 为 1）',fontproperties=fp(10))
b.set_ylabel('收益斜率（mm / 单位倍数）',fontproperties=fp(10))
write(.611,.685,'去掉可复制分量后',10,muted);write(.741,.685,'— 起点斜率',10,red);write(.840,.685,'— 扣除后下界',10,blue)
for x in [-.8,.8]:b.scatter(x,at,color=red,zorder=4,s=24)
b.text(0,3.65,'左右配偏都可能造成正斜率',fontproperties=fp(10),color=red,ha='center')
write(.04,.052,'A 使用相同抽号。已知总体最优是一项合成对照。',10,muted)
write(.543,.052,'B 固定 S，采用已知总体的最优误差作参照。',10,muted)
buf=io.BytesIO();fig.savefig(buf,format='png')
with (root/'crossfit.png').open('xb') as f:f.write(buf.getvalue())
print('png sha256',hashlib.sha256(buf.getvalue()).hexdigest())
print('RESULT: PASS')