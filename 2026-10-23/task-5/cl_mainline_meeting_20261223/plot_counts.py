"""Internal visual of the original per-seed K2 differences, without generating any new intervals."""
import contextlib, io, runpy
from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.font_manager import FontProperties
from matplotlib.lines import Line2D
P=Path(__file__).resolve().parent
with contextlib.redirect_stdout(io.StringIO()):
    src=runpy.run_path(str(P/'verify_counts.py'))
rows,seeds,diffs=map(src.get,('rows','seeds','diffs'))
ink='#152E45'
mut='#435E72'
teal='#037F79'
rust='#B5512C'
f=plt.figure(figsize=(13.35,7.8),facecolor='#FBFBF9')
def font(sz,bold=False):
    return FontProperties(fname='C:/Windows/Fonts/msyh'+('bd' if bold else '')+'.ttc',size=sz)
def label(x,y,t,sz=11,col=ink,bold=False,**k):
    return f.text(x,y,t,fontproperties=font(sz,bold),color=col,va='center',**k)
label(.047,.943,'WOMD   /   K2 候选数对照',11,teal,True)
label(.957,.943,'内部讨论材料    ·    原正式汇总',10,mut,ha='right')
label(.047,.869,'扩大候选范围后，事后最优改善增加了多少？',21,ink,True)
label(.047,.810,'同一模型、同一批场景。先看一个随机换入者能否胜过删除，再看扩大候选范围增加多少事后改善。',11,mut)
def panel(left,width,title,legends,lims,xticks,first):
    label(left,.727,title,13,ink,True)
    ax=f.add_axes([left,.235,width,.414],facecolor='none')
    ax.set(xlim=lims,ylim=(-.42,6.62),xticks=xticks,yticks=[])
    ax.tick_params(axis='x',colors=mut,length=0,labelsize=10,pad=6)
    ax.grid(axis='x',color='#D6DDDB',linewidth=.72,zorder=0)
    for edge in ax.spines.values(): edge.set_visible(False)
    ax.axvline(0,color='#697D87',lw=1.23,zorder=1)
    ax.axhline(3.1,color='#B8C7C7',lw=.8)
    for x,desc,c,mark in zip([left,left+width*.48],legends,[rust,teal],['s','o']):
        f.add_artist(Line2D([x+.004],[.675],transform=f.transFigure,marker=mark,color=c,ms=6,lw=0))
        label(x+.015,.675,desc,10,c)
    for mi,model in enumerate(('AutoBot','Wayformer')):
        for i,s in enumerate(seeds):
            y=6-3.75*mi-i
            if first:
                yy=.235+.414*(y+.42)/7.04
                if not i:
                    label(.047,yy,model,11,ink,True)
                    label(.047,yy-.033,'2,046 场景' if not mi else '1,121 场景',9.5,mut)
                    label(.047,yy-.064,'14 个槽位' if not mi else '31 个槽位',9.5,mut)
                label(.152,yy,s[-2:],10.5,ink,True,ha='center')
            groups=(('raw',diffs[0]),('abstain',diffs[0])) if first else (('abstain',diffs[1]),('abstain',diffs[2]))
            for (m,k),dy,color,shape in zip(groups,[.155,-.155],[rust,teal],['s','o']):
                d=rows[model,s,m][k]
                val=d['mean']
                lo,hi=d['ci95']
                ax.plot([lo,hi],[y+dy,y+dy],color=color,lw=1.73,zorder=3,solid_capstyle='round')
                ax.plot([val],[y+dy],color=color,marker=shape,ms=6.4,mew=0,zorder=5)
    label(left+width/2,.171,'改善差值（mm）',10,mut,ha='center')
panel(.192,.337,'1    单名换入者相对最优删除',('必须行动','允许弃权'),(-2.28,1.46),[-2,-1.5,-1,-.5,0,.5,1],True)
panel(.602,.353,'2    扩大换入候选范围，允许弃权',('1 名增至 32 名','32 名增至全部'),(-.9,41.2),[0,10,20,30,40],False)
f.add_artist(Line2D([.047,.957],[.127,.127],transform=f.transFigure,color='#C4D1D1',lw=.9))
label(.047,.09,'点为各训练种子的原配对差，线段为原场景重抽 95% 区间。两图横轴刻度不同。正值表示前述改动带来改善。',10,mut)
label(.047,.051,'两模型各取至少 32 名槽外对象的场景，样本不同。选换出位置与多候选择优均用真实未来，不能当作部署时的收益。',10,mut)
f.savefig(P/'K2.png',dpi=144,facecolor=f.get_facecolor())
