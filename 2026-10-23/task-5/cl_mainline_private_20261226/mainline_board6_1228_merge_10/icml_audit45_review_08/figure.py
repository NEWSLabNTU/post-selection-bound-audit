"""White background figure using only the verified finite-distribution example. Run python -B -u figure.py."""
from pathlib import Path
from hashlib import sha256
import ast
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.font_manager import FontProperties
from matplotlib.lines import Line2D
from matplotlib.patches import Circle
base=Path(__file__).resolve().parent
raw=(base/'records'/'paths.txt').read_bytes()
expect='701b5832f8fd5800752dcbf9ae67e4ea285c7755af560f8a984ba7845984a941'
print('input expected',expect,'observed',sha256(raw).hexdigest(),'matplotlib',matplotlib.__version__)
assert sha256(raw).hexdigest()==expect
data=raw.decode('utf-8-sig').splitlines()
n,p=ast.literal_eval(next(s.split('risks r4 and raw ')[1].split(' choices')[0] for s in data if s.startswith('local, pooled centers 4 4 ')))
def fp(s,b=False):
    return FontProperties(fname=r'C:\Windows\Fonts\msyh'+('bd' if b else '')+'.ttc',size=s)
fig=plt.figure(figsize=(12,5.65),dpi=155,facecolor='white')
dark='#171717'; shade='#555555';soft='#dddddd'
def put(x,y,msg,size=12,b=False,c=dark,ha='left'):
    fig.text(x,y,msg,fontproperties=fp(size,b),ha=ha,va='center',color=c)
def rule(x1,x2,y,c=soft,lw=.9):
    fig.add_artist(Line2D([x1,x2],[y,y],color=c,lw=lw,transform=fig.transFigure))
put(.047,.914,'中心没动，换一种误差分布就能改变选择',22,True)
put(.048,.824,'三组等量供窗  ·  只看中间速度组  ·  两种规则都出手  ·  距离越小越好',12,c=shade)
rule(.047,.955,.767,dark,1)
ax=fig.add_axes([.046,.248,.391,.425])
ax.set_xlim(2.53,5.62);ax.set_ylim(-.41,1.18);ax.set_aspect('equal');ax.axis('off')
for x in [3,4,5]:
    ax.plot([x,x],[-.08,.05],color=shade,lw=.9)
    ax.text(x,-.215,str(x),ha='center',va='center',fontsize=13)
ax.plot([2.72,5.35],[0,0],color='#888888',lw=1.1,zorder=0)
ax.plot([4,4,5],[.8,0,0],color=dark,lw=1.3,ls='--',zorder=1)
ax.scatter([3,4,5],[0,0,0],s=53,color='#111111',zorder=4)
ax.scatter([4],[0],s=226,facecolor='none',edgecolor=dark,lw=1.4,zorder=4)
ax.scatter([4,5],[.8,0],s=185,marker='s',facecolor='none',edgecolor=dark,lw=1.4,zorder=3)
ax.text(4.14,.8,'乙 (4, 0.8)',va='center',fontproperties=fp(12,True))
ax.text(5.0,.215,'甲 (5, 0)',ha='center',fontproperties=fp(12,True))
ax.text(3.92,.44,'0.8',ha='right',fontsize=11)
ax.text(4.5,.082,'1',ha='center',fontsize=11)
put(.053,.690,'两种打分的中心和评价目标都在 (4, 0)',12,True)
put(.053,.255,'黑点为原始全池的三个位置。逐组居中后，',11,c=shade)
put(.053,.192,'三个位置重合在圆圈处。方框为两个可选动作。',11,c=shade)
for x,lab,ha in [(.49,'评分依据','left'),(.727,'甲','center'),(.825,'乙','center'),(.926,'选择','center')]:
    put(x,.685,lab,12,True,ha=ha)
rule(.49,.956,.628)
for y,lab,vals,k in [(.55,'原始全池',p,0),(.43,'各自居中后合并',n,1),(.31,'评价目标',n,None)]:
    put(.49,y,lab,12)
    for j,x in enumerate([.727,.825]):
        put(x,y,f'{vals[j]:.3f}',12,k==j,ha='center')
    put(.926,y,'甲' if k==0 else '乙' if k==1 else '—',12,True,ha='center')
    rule(.49,.956,y-.063)
put(.49,.19,'从甲换成乙，评价误差少了 0.2。中心位移为 0。',12,True)
rule(.047,.955,.124,dark,1)
put(.048,.067,'合成手例，单位任意。每组 201 份，二维位置逐帧重复。这里展示的是组内差，不是五个模型的结果。',10,c=shade)
f=base/'fixed_center.png'
assert not f.exists()
fig.savefig(f,facecolor='white')
print(f.name,sha256(f.read_bytes()).hexdigest())
