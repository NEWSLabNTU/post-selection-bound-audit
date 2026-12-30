from pathlib import Path
from hashlib import sha256
from math import comb
import re, numpy as np
import matplotlib as mpl
mpl.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.font_manager import FontProperties as FP
q=Path(__file__).parent
def read(path,h):
    b=path.read_bytes()
    print('source',path.name,'observed',sha256(b).hexdigest(),'expected',h)
    assert sha256(b).hexdigest()==h
    return b.decode('utf-8-sig').splitlines()
src=read(Path(r'cl1329_keyan11\b2_1226\deliv\B2_BATCH2_K115_FSTAT_ITEM4A_20261226.md'),'c1ca19d83f10a998501216f0e7c2e99411f741dcef995a60ff2675c4c3e348a9')
c=read(q/'records/calc.txt','d28de3503e6daa30864ca0374b597957795573cdb8a3ff6d9144747130c52dc0')
z=read(q/'records/examples.txt','ef102f2f167b8624beaf40973ec9d6296480494fe5abb043933931de0a569158')
def v(i,j):
    return float(src[i-1].strip('|').split('|')[j].strip().split()[0])
H=[v(114,5),v(118,5),v(186,4)]
bline=next(l for l in c if 'AB fixed 15 common:' in l)
L=[v(144,5),v(148,5),float(bline.split('rounding ')[1].split()[0])]
print('H and L',H,L)
x=np.array([1,3,7,15,930]); y=np.array([v(144,j) for j in range(2,6)]+H[:1])
ks=[[int(k) for k in line.split('[')[1].split(']')[0].split()] for line in z if line.startswith('top-k spacings ')]
reg=FP(fname=r'C:\Windows\Fonts\msyh.ttc')
bld=FP(fname=r'C:\Windows\Fonts\msyhbd.ttc')
mpl.rcParams.update({'axes.spines.top':False,'axes.spines.right':False,'font.size':11})
fig=plt.figure(figsize=(13.5,6.0),facecolor='white')
def tx(x,y,t,size=13,b=False,color='black'):
    fig.text(x,y,t,fontproperties=bld if b else reg,fontsize=size,color=color)
tx(.043,.908,'菜单条数能解释多少事后收益？',22,True)
tx(.044,.818,'A   相同的 3,247 个 WOMD 可换窗',14,True)
tx(.535,.818,'B   两份合成菜单都能复现已报的五个点',14,True)
tx(.044,.757,'每窗事后最佳改善（毫米，允许不换）',11)
tx(.535,.757,'每窗随机抽取后再择优的期望改善（毫米）',11)
a=fig.add_axes([.048,.275,.419,.416])
a.set_xlim(-.46,2.46);a.set_ylim(0,105)
a.set_xticks([0,1,2],['NDPNet','Wayformer','AutoBot'])
a.set_yticks([0,25,50,75,100]);a.grid(axis='y',color='.90',lw=.75)
a.set_axisbelow(True);a.tick_params(axis='both',length=0,pad=6)
for i in range(3):
    a.bar(i-.18,H[i],width=.32,color='.14')
    a.bar(i+.18,L[i],width=.32,facecolor='white',edgecolor='.1',lw=1.2,hatch='///' if i==2 else None)
    for dx,t,d in [(-.18,H[i],f'{H[i]:.1f}'),(.18,L[i],('≥' if i==2 else '')+f'{L[i]:.1f}')]:
        a.text(i+dx,t+2.8,d,ha='center',va='bottom',fontsize=11)
tx(.069,.15,'黑柱为完整菜单，白柱为随机抽 15 条。',11)
tx(.069,.094,'斜纹只标可证下界。各柱是本批点值或其界。',10,color='.25')
a=fig.add_axes([.56,.275,.404,.416]);a.set_xscale('log');a.set_xlim(.85,1150);a.set_ylim(0,72)
a.set_xticks([1,3,7,15,60,160,465,930],[1,3,7,15,60,160,465,930]);a.set_xticks([],minor=True);a.set_yticks([0,15,30,45,60]);a.tick_params(axis='both',length=0,pad=5)
a.grid(axis='y',color='.90',lw=.75)
xx=np.unique(np.rint(np.geomspace(1,930,220)).astype(int))
vals=[]
for i,k in enumerate(ks):
    def P(m):return np.array([1-comb(930-ki,int(m))/comb(930,int(m)) for ki in k])
    w=np.linalg.solve(np.stack([P(m) for m in x]),y)
    actual=np.array([P(m)@w for m in x])
    print(k,'observed',actual,'expected',y)
    assert w.min()>0 and np.allclose(actual,y,atol=1e-8,rtol=0)
    a.plot(xx,[P(m)@w for m in xx],lw=2.1,c='black' if i==0 else '.42',ls='-' if i==0 else '--')
    vals.append(P(465)@w)
a.vlines(465,*vals,color='.25',lw=1);a.scatter([465,465],vals,s=27,fc='white',edgecolor='black',zorder=3)
a.scatter(x,y,s=20,color='black',zorder=4)
# Display revision only, 56.82 overlapped the solid line. Unchanged calculations and input data.
a.text(482,53.9,'56.82',va='top',ha='right',fontsize=10)
a.text(345,66.7,'65.74',va='bottom',ha='right',fontsize=10)
tx(.538,.15,'横轴为抽取条数（对数刻度）。从 465 到 930 条，',11)
tx(.538,.094,'实线多 15.7%，虚线几乎不变。两条曲线都只是假设。',10,color='.25')
tx(.044,.021,'右图只匹配 NDPNet 抽 1、3、7、15 条及全菜单时的改善均值。930 是合成菜单长度，真实菜单长度随窗变化。',9,color='.33')
out=q/'menu_at_fixed_budget_r2.png'
with out.open('xb') as f:fig.savefig(f,dpi=142,format='png')
print('Matplotlib',mpl.__version__,'output',sha256(out.read_bytes()).hexdigest());print('RESULT: PASS')