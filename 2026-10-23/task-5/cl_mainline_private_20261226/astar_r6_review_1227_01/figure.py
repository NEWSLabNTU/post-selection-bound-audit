from pathlib import Path
from hashlib import sha256
import matplotlib as mpl,sys
mpl.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.font_manager import FontProperties
import numpy as np
print(sys.version, mpl.__version__, np.__version__,sys.argv)
root=Path(__file__).parent
def read(n,h):
    b=(root/'records'/(n+'.txt')).read_bytes()
    print(n,sha256(b).hexdigest(),'expected',h)
    assert sha256(b).hexdigest()==h
    return b.decode('utf-8-sig').splitlines()
A=read('stable','5781a7b507282cbee92c94bc82074a0bc251f6a0f6452f3977dcf8190822bbb2')
B=read('profile','d4ec8136fc0c2abecc656123aa185338931f4fc1173e32d1428c85dfd0cbc3e2')
x=[int(s.split('#negative ')[1].split()[0]) for s in A if s.startswith("('all'")]
y=[int(s.split('#negative ')[1].split()[0]) for s in A if s.startswith("('identical")]
n,v=np.array([[float(s.split()[-5]),float(s.split()[-3])] for s in B if s.startswith("train count")]).T
print('plotted observations',x,y,n,v)
font=r'C:\Windows\Fonts\msyh.ttc'
def fp(size):return FontProperties(fname=font,size=size)
def label(a,x,y,t,sz=12,c='#142c43',**kw):a.text(x,y,t,fontproperties=fp(sz),color=c,**kw)
ink='#122c42'; gray='#4c6374'; teal='#006c73'; rail='#d7e3eb'; brown='#ad471b'
fig=plt.figure(figsize=(13,6.2),dpi=140,facecolor='white')
label(fig,.048,.905,'真实最优处没有增量，为什么第六版仍会判正？',20)
label(fig,.048,.845,'合成反例   /   同一场景分布，训练与评价沿用相同的三列位移。每次抽场景时同时保留三颗拟合。',11,gray)
ax=fig.add_axes([.075,.225,.383,.469]);bx=fig.add_axes([.586,.225,.365,.469])
for g in (ax,bx):
    g.spines[:].set_visible(False)
    g.yaxis.grid(True,lw=.8,color=rail)
    g.set_axisbelow(True)
    g.tick_params(length=0,labelsize=10,colors=gray,pad=7)
label(fig,.048,.74,'A    300 批中，Z 的区间下端大于零的批数',12.5)
label(fig,.545,.74,'B    训练量增加，平均斜率逐渐趋近零',12.5)
t=np.arange(3)
for color,shift,vals in [(teal,-.17,x),('#a2bdcc',.17,y)]:
    ax.bar(t+shift,vals,width=.305,color=color)
    for j,w in enumerate(vals):label(ax,j+shift,w+6,str(w),10,ha='center')
ax.set_xticks(t,['0 mm','3 mm','10 mm'])
ax.set_ylim(0,300);ax.set_yticks([0,100,200,300])
ax.set_xlabel('加在 S 上的扰动幅度',fontproperties=fp(10.5),color=gray,labelpad=8)
label(ax,.96,282,'三颗响应不同',10,teal,ha='center')
label(ax,1.99,282,'三颗完全相同',10,'#476a7b',ha='center')
ax.plot(.49,289,marker='s',ms=8,color=teal);ax.plot(1.51,289,marker='s',ms=8,color='#a2bdcc')
t=np.arange(len(n))
bx.plot(t,v,color=teal,marker='o',ms=7,lw=2)
for i,u in enumerate(v):label(bx,i,u+.022,'%.3f'%u,10,teal,ha='center')
bx.set_ylim(-.028,.552);bx.set_yticks([0,.1,.2,.3,.4,.5])
bx.axhline(0,color=brown,lw=1.4,ls='--')
label(bx,0,.02,'最优直接修正处始终为 0',9.5,brown)
label(bx,4.1,.45,'每单位 S 的斜率（mm）',10,gray,ha='right')
bx.set_xticks(t,['%d'%z for z in n]);bx.set_xlim(-.35,4.35)
bx.set_xlabel('每个训练块的窗数（扰动为零）',fontproperties=fp(10.5),color=gray,labelpad=8)
label(fig,.048,.058,'A   每批 3,250 个场景，配对重抽 2,000 次，每抽重配。    B   枚举训练块所有可能的正号个数，用整个总体评价。两图均非模型实测。',10,gray)
dest=root/'two_slopes.png'
with dest.open('xb') as stream:fig.savefig(stream,format='png',dpi=140)
plt.close(fig)
print('figure',dest.name,sha256(dest.read_bytes()).hexdigest())
print('RESULT: PASS')