"""Plot finite synthetic price and assignment contrasts from worlds.txt. No empirical data."""
from pathlib import Path
import sys,os
from hashlib import sha256
P=Path(__file__).resolve().parent
os.environ['MPLCONFIGDIR']=str(P/'records'/'mpl')
import matplotlib as mpl
mpl.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.font_manager import FontProperties
from matplotlib.lines import Line2D
import numpy as np
fp=FontProperties(fname='C:/Windows/Fonts/msyh.ttc')
fb=FontProperties(fname='C:/Windows/Fonts/msyhbd.ttc')
def F(x,y,s,size=12,bold=False,color='#222222',align='left'):
    fig.text(x,y,s,fontproperties=fb if bold else fp,fontsize=size,ha=align,va='center',color=color)
p=P/'records'/'worlds.txt'
h=sha256(p.read_bytes()).hexdigest()
print(sys.version,'matplotlib',mpl.__version__,'source',h)
assert h=='710af82ed7d5bc0500e8b9a9d8d6fcccaa1204359fabc033c8805de4fccb5e04'
text=p.read_text(encoding='utf-8-sig').split('\nJ 201 atom counts')[1].split('\nJ 101 atom counts')[0]
vals={l.split()[0]:l.split()[1:] for l in text.strip().splitlines() if len(l.split())>0}
names=['match','common_X','reverse']
data=np.array([[float(vals[n][j]) for j in [1,5,6]] for n in names])
print('rows',names,'H, mixed, H-mixed',data.tolist())
np.testing.assert_allclose(data[:,0],data[:,1:].sum(1),atol=2.e-9)
fig=plt.figure(figsize=(12,6.72),facecolor='white',dpi=140)
navy='#115676';orange='#a64018';dk='#151718';gray='#536068'
F(.05,.934,'同样的收益，可能来自匹配，也可能来自全池选错',21,True,dk)
F(.05,.865,'合成手例   /   两组等权，每组 201 份，中心、菜单与出手窗固定。局部预测依次为 X、Y，全池各占一半。',11.5,False,gray)
# Labels and approximate scale.
for x,lab,sub in [(.05,'评估组的实际误差','X 横向散布，Y 纵向散布'),(.462,'局部相对全池的增益 H','各窗用自己的未来计分'),(.814,'扣除混排后的差值','H 减去打散对应后的增益')]:
    align='left' if x<.1 else 'center'
    F(x,.75,lab,14,True,dk,align);F(x,.698,sub,11,False,gray,align)
ys=[.581,.441,.301]
for y,label in zip(ys,['匹配     X、Y','同律     X、X','反向     Y、X']):F(.05,y,label,13.5,False,dk)
for a,x in enumerate([.313,.665]):
    ax=fig.add_axes([x,.23,.298,.42])
    ax.set_xlim(-.28,.225);ax.set_ylim(-.5,2.5)
    ax.axvline(0,color='#777777',lw=.95)
    for yy in [.5,1.5]:ax.axhline(yy,ls=':',lw=.75,color='#c0c2c5',zorder=1)
    for y,z in zip([2,1,0],data[:,2*a]):
        col=navy if z>=0 else orange
        ax.barh(y,z,height=.26,color=col,zorder=3)
        if z==0:ax.plot(0,y,'o',markersize=5.5,color=dk,zorder=4)
        ax.text(z+(.012 if z>=0 else -.012),y,('%+.4f'%z).replace('-','−') if z!=0 else '0',ha='left' if z>=0 else 'right',va='center',color=col if z!=0 else dk,fontsize=11.3,fontweight='semibold')
    ax.set_yticks([]);ax.set_xticks([-.2,-.1,0,.1,.2])
    ax.set_xticklabels(['−0.2','−0.1','0','0.1','0.2'])
    ax.tick_params(axis='x',length=0,labelcolor=gray,labelsize=10,pad=6)
    for spine in ax.spines.values():spine.set_visible(False)
fig.lines.append(Line2D([.05,.96],[.155,.155],transform=fig.transFigure,color='#c4c7c9',linewidth=.9))
F(.05,.1,'单位为合成毫米。混排时保持已选动作不变，只把评分用的中心残差与目标窗独立配对，取所有配对的平均。',11,False,dk)
F(.05,.049,'右图衡量原配对相对混排的差，不能单独证明车速提供了额外信息。各数来自精确枚举，未使用五个模型的新读数。',10.5,False,gray)
out=P/'matched_or_pooled.png'
assert not out.exists()
fig.savefig(out,dpi=140)
print(out.name,sha256(out.read_bytes()).hexdigest())