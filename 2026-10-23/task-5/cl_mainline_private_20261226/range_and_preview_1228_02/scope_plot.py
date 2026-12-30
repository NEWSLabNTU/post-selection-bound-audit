"""Conditional menu combinatorics and outer count bounds from the local review, no window data."""
from pathlib import Path
import hashlib,re
import matplotlib as mpl
mpl.use('Agg')
from matplotlib.font_manager import FontProperties
import matplotlib.pyplot as plt
import numpy as np
root=Path(__file__).parent
src=root/'records'/'capacity_review.txt'
want='af0807dd55f487125ea393b324770a02c9fcf2520b5640fa0cca9a3d793d2a87'
got=hashlib.sha256(src.read_bytes()).hexdigest()
print('input SHA',got,'expected',want)
assert want==got
summary=next(x for x in src.read_text(encoding='utf-8-sig').splitlines() if x.startswith('outer envelope'))
m=re.findall(r'\[([ \d]+)\]',summary)
n,L,H=[np.fromstring(t,sep=' ',dtype=int) for t in m]
l,h=L/n*100,H/n*100
print('supports',n,L,H,'only earlier aggregate inputs; matplotlib',mpl.__version__)
fig=plt.figure(figsize=(12.8,6.36),facecolor='white')
regular=FontProperties(fname=r'C:\Windows\Fonts\msyh.ttc')
bold=FontProperties(fname=r'C:\Windows\Fonts\msyhbd.ttc')
ink='#151515'; g='#49515c';blue='#145487'; rust='#993b17'
def tx(x,y,s,sz=12,c=ink,b=False,ha='left'):
    fig.text(x,y,s,color=c,size=sz,fontproperties=bold if b else regular,ha=ha,va='center')
tx(.04,.923,'输入位数改变了哪些场景可以换对象',22,b=True)
tx(.04,.85,'WOMD 的 5,858 个窗口，按 AutoBot 与 NDPNet 能否单换分组。右图展示共用同一候选池时的动作数。',12,g)
tx(.04,.752,'各组中速度低于 0.5 m/s 的比例',15,b=True)
tx(.542,.752,'可选的单换动作数',15,b=True)
ax=fig.add_axes([.172,.26,.292,.408])
ax.set(xlim=(10,45),ylim=(-.49,2.62),yticks=[],xticks=[10,20,30,40])
ax.set_xticklabels(['10%','20%','30%','40%'])
ax.axvline(1963/5858*100,color='#767676',lw=1,ls='--')
for i,label in enumerate(['两者都不能换','仅 AutoBot 能换','两者都能换']):
    y=2-i
    clip=.26+(y+.49)/3.11*.408
    tx(.04,clip+.016,label,11,b=True)
    tx(.04,clip-.026,f'{n[i]:,} 窗',10,g)
    ax.plot([l[i],h[i]],[y,y],linewidth=3.2,color=blue)
    ax.plot([l[i],h[i]],[y,y],ls='none',marker='|',ms=10,mew=2,color=blue)
    ax.text((l[i]+h[i])/2,y+.112,f'{l[i]:.1f}–{h[i]:.1f}%',va='bottom',ha='center',size=11,color=blue,weight='bold')
tx(.04,.166,'蓝线为汇总计数界，虚线标出全窗占比 33.51%。',11,g)
bx=fig.add_axes([.587,.26,.371,.408])
N=np.linspace(0,62,125)
for K,col in [(14,blue),(31,rust)]: bx.plot(N,K*np.maximum(N-K,0),color=col,lw=2.8)
bx.set(xlim=(0,62),ylim=(-20,1030),xticks=[0,14,31,45,60],yticks=[0,200,400,600,800,1000])
bx.plot([45,45],[0,434],color='#737373',ls='--',lw=1)
bx.plot([45],[434],'ko',ms=6)
bx.annotate('45 个对象时均有 434 种',xy=(45,434),xytext=(0.7,663),arrowprops=dict(arrowstyle='-',color=g),fontproperties=regular,size=11)
bx.text(51,890,'31 位',fontproperties=bold,fontsize=11,ha='right',color=rust)
bx.text(59,482,'14 位',fontproperties=bold,fontsize=11,ha='right',color=blue)
tx(.542,.166,'横轴为截断前的周边对象数，不含自车。',11,g)
for a in [ax,bx]:
    a.spines[['left','right','top']].set_visible(False)
    a.spines['bottom'].set_color(g)
    a.tick_params(color=g,labelsize=10,labelcolor=g)
    a.set_axisbelow(True)
bx.grid(axis='y',lw=.6,color='#e3e6e9')
tx(.04,.070,'左图依据 B3-2 和表 H 补，计数界不代表抽样区间。右图假定全部位内、位外配对均合法，各模型的实际对象池仍须核对。',10,g)
out=root/'scope_and_capacity.png'
with out.open('xb') as f:fig.savefig(f,format='png',dpi=140,facecolor='white')
print(out.name,hashlib.sha256(out.read_bytes()).hexdigest())