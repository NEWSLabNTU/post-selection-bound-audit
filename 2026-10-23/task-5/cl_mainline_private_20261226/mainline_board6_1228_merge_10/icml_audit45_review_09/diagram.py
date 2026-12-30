"""Render the two deterministic menu examples from the exact results file.
python -B -u diagram.py. No labels, other results, or random numbers are read."""
from pathlib import Path
from hashlib import sha256
from fractions import Fraction as F
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.font_manager import FontProperties
from matplotlib.lines import Line2D
p=Path(__file__).resolve().parent
raw=(p/'records'/'deterministic.txt').read_bytes()
h='390ffc10740c0f652aff9a457a3333384306efa8e3300197e3f88650b7ca0d39'
print('data expected',h,'observed',sha256(raw).hexdigest(),'matplotlib',matplotlib.__version__)
assert sha256(raw).hexdigest()==h
data=raw.decode('utf8').splitlines()
block=[line.split('observed ')[1] for line in data if line.startswith('CE CL H0 H1 gammaEL')][::2]
means=[list(map(lambda z:float(F(z)),s.split())) for s in block]
print('expected two interaction values +0.85, -0.65 observed',means)
assert [m[-1] for m in means]==[.85,-.65]
def f(s,b=False):return FontProperties(fname=r'C:\Windows\Fonts\msyh'+('bd' if b else '')+'.ttc',size=s)
a='#212931';b='#006797';grey='#495564'
fig=plt.figure(figsize=(12,5.95),dpi=145,facecolor='white')
fig.text(.056,.91,'未来完全确定，只改候选动作，交互就能反号',fontproperties=f(20,True),color=a)
fig.text(.057,.845,'同一合成窗  ·  评价目标为 5  ·  全池中心为 4，局部中心为 5  ·  两种分布下都出手',fontproperties=f(11.6),color=grey)
for i,((ce,cl,h0,h1,gm),title) in enumerate(zip(means,['甲    候选为 3.25 和 4.10','乙    候选为 4.25 和 5.10'])):
    x0=.087+i*.481
    ax=fig.add_axes([x0,.288,.367,.418])
    ax.text(-.055,1.14,title,transform=ax.transAxes,fontproperties=f(12.7,True),color=a)
    ax.set_xlim(-.23,1.23);ax.set_ylim(-1.1,.9)
    ax.set_yticks([-1,-.5,0,.5]);ax.set_xticks([0,1],['全池中心','局部中心'],fontproperties=f(11))
    for u in ['top','right','left']:ax.spines[u].set_visible(False)
    ax.spines['bottom'].set_color('#bbc6ce')
    ax.tick_params(axis='both',length=0,pad=7,labelsize=10.5,colors=grey)
    ax.grid(axis='y',color='#e3e8eb',linewidth=.8)
    ax.set_axisbelow(True)
    ax.axhline(0,c='#b1bdc8',lw=1.1)
    ax.plot([0,1],[0,ce],color=a,marker='o',ms=9,lw=2.6)
    ax.plot([0,1],[h0,h0+cl],color=b,ls='--',lw=2.6,marker='s',ms=6,mfc='white',mew=2)
    for x,y,z in [(0,0,h0),(1,ce,h0+cl)]:
        for t,offset,col in [(y,12,a)]+([(z,-17,b)] if abs(y-z)>1.e-10 else []):
            ax.annotate('0' if abs(t)<1.e-10 else ('%+.2f'%t).replace('-','−'),(x,t),xytext=(0,offset),textcoords='offset points',ha='center',fontsize=11,weight='bold',color=col)
    ax.text(.48,.78 if i==0 else .20,('交互  %+.2f'%gm).replace('-','−'),transform=ax.transAxes,ha='center',fontproperties=f(14,True),color=b)
    fig.text(x0+.18,.174,['局部残差从落后变为持平','局部残差从持平变为落后'][i],ha='center',fontproperties=f(11.8,True),color=a)
fig.legend([Line2D([0],[0],color=a,lw=2.5,marker='o'),Line2D([0],[0],color=b,lw=2.5,ls='--',marker='s',mfc='white',mew=1.5)],['共用残差 E','局部残差 L'],loc='center',bbox_to_anchor=(.5,.105),frameon=False,prop=f(11),ncol=2)
fig.text(.5,.034,'纵轴为相对各自“全池中心＋共用残差”的评价改善，单位为造数单位。交互等于蓝线的增幅减黑线的增幅。',ha='center',fontproperties=f(10.3),color=grey)
with (p/'interaction.png').open('xb') as dst:fig.savefig(dst,format='png',facecolor='white')
print('wrote interaction.png',sha256((p/'interaction.png').read_bytes()).hexdigest())