"""python -B scene_complexity_20261215/plot.py (Matplotlib, Microsoft YaHei)."""
import json,sys
from pathlib import Path
import matplotlib as mpl
mpl.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.ticker import MultipleLocator
import numpy as np
D=Path(__file__).resolve().parent
a=json.loads((D/'RESULTS.json').read_text())
plt.rcParams.update({'font.sans-serif':['Microsoft YaHei','DejaVu Sans'],'axes.unicode_minus':False,'font.size':11})
fig,axes=plt.subplots(1,2,figsize=(12.8,5.8),sharey=True)
fig.subplots_adjust(left=.085,right=.976,top=.765,bottom=.22,wspace=.085)
fig.text(.043,.92,'30 米内车辆数与换对象的相对误差',fontsize=19,weight='bold',color='#122e45')
fig.text(.043,.856,'E < 0 表示换对象误差更小。点为每箱三种子等权的等窗均值，竖线为逐点 95% 窗口重抽区间。',color='#425b6d',fontsize=11.5)
for ax,tag,c in zip(axes,['dev','WOMD'],['#00786f','#3d5ca6']):
    b=a[tag]['window']
    name='nuPlan 开发集' if tag=='dev' else tag
    ax.set_title(name+'    n = '+format(a[tag]['n'],','),loc='left',color=c,pad=10,fontsize=13,weight='bold')
    x=np.array([z['k'] for z in b['curve']])
    y=np.array([z['value']['point'][-1] for z in b['curve']])
    lo,hi=np.array([z['value']['ci'][-1] for z in b['curve']]).T
    ax.grid(axis='y',color='#e3eaf0',lw=.9)
    ax.axhline(0,color='#516273',lw=1,ls='--')
    ax.errorbar(x,y,yerr=[y-lo,hi-y],fmt='o-',color=c,lw=1.9,elinewidth=1.4,capsize=4,ms=7,mec='white',mew=1.1)
    for xx,t in zip(x,b['curve']):
        ax.text(xx,-14.6,str(t['n']),color='#516273',fontsize=9,ha='center')
    ax.set(xlim=(-.55,26),ylim=(-15.5,11),xticks=range(0,26,5),yticks=[-10,-5,0,5,10])
    ax.tick_params(length=0,pad=7,labelcolor='#425b6d')
    ax.spines[:].set_visible(False)
    ax.set_xlabel('箱内平均车辆数（辆）',labelpad=7)
axes[0].set_ylabel('E = S − N6（毫米）',labelpad=9)
fig.text(.043,.066,'底部数字为各箱窗口数。每 3 辆一箱，末箱为 18 辆及以上。连线只连接分箱均值，斜率由未分箱的全部窗口估计。',fontsize=10,color='#425b6d')
fig.text(.043,.022,'AutoBot   /   事后探索性分析，非登记读数',fontsize=10,color='#425b6d')
fig.savefig(D/'curve.png',dpi=165,facecolor='white',metadata={'Software':f'Matplotlib {mpl.__version__}'})
print(sys.version,mpl.__version__)
