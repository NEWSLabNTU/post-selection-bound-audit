"""Render the synthetic proof and, separately, the registered estimate. python -IB cl_mainline_precision_20261220/figure.py"""
from pathlib import Path
import matplotlib as mpl
mpl.use('Agg')
import matplotlib.pyplot as plt
wd=Path(__file__).resolve().parent
lines=(wd/'CHECKS.txt').read_text('utf8').splitlines()
assert lines[-1]=='Verified all assertions.'
def get(p):return next(r for r in lines if r.startswith(p))
w=float(get('AB-W/S-C mean').split()[2])
orig=list(map(float,get('AB active_support_max').split()[-2:]))
bounds=[list(map(float,get('illustrative synthetic shared-index percentile interval '+str(i)+' ').split()[6:8])) for i in (0,1)]
assert bounds[0][0]>0 and bounds[1][0]<0 and orig[0]<0
ink='#183348';muted='#506679';grid='#d9e2ea';teal='#007b76';blue='#4358a7'
mpl.rcParams.update({'font.family':'Microsoft YaHei','axes.spines.left':False,'axes.spines.top':False,'axes.spines.right':False,'axes.edgecolor':grid,'axes.axisbelow':True,'xtick.color':muted,'ytick.color':ink,'text.color':ink,'axes.unicode_minus':False})
fig,ax=plt.subplots(figsize=(11.55,5.2),dpi=140)
fig.subplots_adjust(left=.236,right=.944,bottom=.272,top=.759)
ax.set(xlim=(-1.11,3.56),ylim=(-.58,2.76),yticks=[],xticks=[-1,0,1,2,3])
ax.tick_params(axis='x',length=0,pad=7)
ax.grid(axis='x',linewidth=.7,color=grid)
ax.axvline(0,color=ink,linewidth=1.25)
ax.axvline(w,color='#8ca5b7',linewidth=1,linestyle=(0,(2.5,3.5)))
ax.axhline(.60,color=grid,lw=1)
fig.text(.037,.897,'相同的正反向贡献，能对应不同的区间判断',fontsize=17.6,weight='bold')
fig.text(.037,.811,'AutoBot WOMD     /     两个合成例中每颗的记录完全相同，只改变跨种子的场景配对',fontsize=11.1,color=muted)
for i,(name,sub,y,ci,col) in enumerate(zip(['合成例 A','合成例 B','论文登记结果'],['弱正相关','强正相关','真实数据，单列作参照'],[2.23,1.25,-.05],bounds+[orig],[teal,blue,ink])):
    ax.text(-.256,y+.08,name,fontsize=11.8,transform=ax.get_yaxis_transform(),ha='left',weight='bold',va='center',color=col)
    ax.text(-.256,y-.199,sub,fontsize=9.4,transform=ax.get_yaxis_transform(),ha='left',va='center',color=muted)
    lo,hi=ci
    ax.plot([lo,hi],[y,y],color=col,lw=3,solid_capstyle='butt')
    ax.vlines([lo,hi],y-.093,y+.093,color=col,lw=1.4)
    ax.scatter(w,y,s=73,color=col,edgecolors='white',linewidths=1.0,zorder=4)
    for x,val in [(lo,lo),(hi,hi)]:
        ax.text(x,y+.148,('%+.3f'%val).replace('-','−'),ha='center',va='bottom',color=col,fontsize=10)
    ax.text(w,y-.164,'+1.209',ha='center',va='top',fontsize=10,weight='bold',color=col)
fig.text(.036,.118,'横轴为 S 相对 N6 的三秒首选 ADE 改善量（mm），正值有利于 S。线段为 95% 场景重抽百分位区间。',color=ink,fontsize=10)
fig.text(.036,.056,'合成例只检验汇总信息能支持何种推断。未重读真实逐窗数据，未改动登记区间。',color=muted,fontsize=9.5)
fig.savefig(wd/'pairing.png',facecolor='white',dpi=155)
