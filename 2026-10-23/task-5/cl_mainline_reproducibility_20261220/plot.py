"""Display empirical ceilings with hierarchy and the separate synthetic sign-transfer contrast."""
import matplotlib as mpl
mpl.use('Agg')
import matplotlib.pyplot as plt
import matplotlib.ticker as ticker
import numpy as np
from pathlib import Path
from math import ceil
p=Path(__file__).resolve().parent
g=(p/'GRANULARITY.txt').read_text(encoding='utf8').splitlines()
s=(p/'SWITCH.txt').read_text(encoding='utf8').splitlines()
def row(data,label):return next(z for z in data if z.startswith(label)).split()
def val(label):return float(row(g,label)[-4])
u=float(row(g,'average W')[-7])
first=[u,val('7 perseed'),val('7 shared'),val('8 shared')]
assert 16<u<17
signed=[float(row(s,r+' all same')[-3]) for r in ('I','II')]
ink='#142f43';mute='#486172'; teal='#09736c';gray='#dbe6eb';slate='#245783';orange='#b34930'
mpl.rcParams.update({'font.family':'Microsoft YaHei','font.size':10,'axes.spines.left':False,'axes.spines.top':False,'axes.spines.right':False,'axes.spines.bottom':False,'axes.axisbelow':True,'text.color':ink,'xtick.color':mute,'ytick.color':ink,'axes.unicode_minus':False})
fig=plt.figure(figsize=(12.0,5.05),dpi=150,facecolor='white')
left=fig.add_axes([.177,.26,.335,.44])
right=fig.add_axes([.650,.26,.31,.44])
fig.text(.03,.89,'选择可以细到哪一步，决定了多少事后收益还能保留',weight='bold',size=17)
fig.text(.03,.831,'单位为 mm，均相对固定使用 S。正值表示三秒首选 ADE 降低。',color=mute,size=10.4)
fig.add_artist(plt.Line2D([.03,.97],[.79,.79],transform=fig.transFigure,color=gray,lw=1))
fig.add_artist(plt.Line2D([.539,.539],[.125,.747],transform=fig.transFigure,color=gray,lw=1))
fig.text(.03,.726,'A   AutoBot nuPlan 留出  |  已有汇总给出的样本上界',size=11.2,weight='bold')
fig.text(.57,.726,'B   合成反例  |  照搬另一颗的事后赢家',size=11.2,weight='bold')
for ax in [left,right]:
    ax.tick_params(axis='both',length=0,pad=6)
    ax.grid(axis='x',linewidth=.8,color=gray)
left.set(xlim=(0,19.6),ylim=(-.63,3.54),xticks=[0,4,8,12,16],yticks=[3,2,1,0],yticklabels=['逐颗逐窗选','每颗每车日选一次','三颗每车日共选一次','三颗每城市层共选一次'])
right.set(xlim=(-5.75,5.75),ylim=(-.63,1.48),xticks=[-4,-2,0,2,4],yticks=[1,0],yticklabels=['构造甲','构造乙'])
for i,v in enumerate(first):
    left.barh(3-i,v,height=.45,color=teal if not i else slate)
    label=f'{v:.3f}' if not i else '≤'+f'{ceil(v*1000)/1000:.3f}'
    left.text(v+.34,3-i,label,va='center',fontweight='bold',size=10.1)
right.axvline(0,lw=1,color=ink)
for i,v in enumerate(signed):
    right.barh(1-i,v,height=.27,color=teal if not i else orange)
    right.text(v-.22 if v>0 else v+.22,1-i,f'{v:+.3f}',color='white',ha='right' if v>0 else 'left',va='center',fontweight='bold',size=11)
fig.text(.03,.136,'逐窗择优是事后参照。其余数值为向上取整的上界，',color=mute)
fig.text(.03,.082,'未新增真值读取。车日按原权重汇总，城市层含未认证组。',color=mute)
fig.text(.57,.136,'两张合成表的逐颗差值分布、协方差和逐场景均值相同。',color=mute)
fig.text(.57,.082,'迁移方向仍可相反。此处没有测量真实模型的迁移收益。',color=mute)
fig.savefig(p/'choice.png',dpi=155)
