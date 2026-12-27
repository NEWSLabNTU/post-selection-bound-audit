"""From T5: python -IB -X utf8 cl_mainline_five_models_20261222/figure.py"""
from pathlib import Path
import hashlib,math,matplotlib
matplotlib.use('Agg')
from matplotlib import pyplot as plt
from matplotlib.font_manager import FontProperties
p=Path(__file__).resolve().parent
b=(p/'ELIGIBLE.txt').read_bytes()
assert hashlib.sha256(b).hexdigest()=='b834000b88048e9aed55f984b0d5fc7d8fb52709b3ea88a02e20ed3e630b2bb3'
db={(r[0],r[1][-2:]):tuple(map(float,r[4:7])) for row in b.decode().splitlines()[2:14] if (r:=row.split())[1]!='mean'}
assert len(db)==9
reg,bold=[FontProperties(fname='C:/Windows/Fonts/msyh'+x+'.ttc') for x in ('','bd')]
ink='#172f45'; light='#e6ebef'; grey='#50647b'; blue='#096e9b'; rust='#b7461b'; g='#284759'
fig=plt.figure(figsize=(12.4,7.35),facecolor='white')
def label(x,y,s,c=ink,size=11,weight=False,ha='left'):
    fig.text(x,y,s,color=c,ha=ha,va='center',fontproperties=bold if weight else reg,fontsize=size)
label(.045,.934,'S 选中的窗，也集中了 N6 相对校准的改善和损失',ink,19,True)
label(.045,.865,'仅比较有替换候选的窗口。后两列分别按 N6 正收益总额、损失总额计算落在 S 出手窗上的份额。',grey,11.5)
ax=fig.add_axes([.243,.20,.447,.533])
ax.set_xlim(0,102);ax.set_ylim(0,10)
ax.spines[:].set_visible(False);ax.set_yticks([])
ax.xaxis.set_tick_params(length=0,colors=grey,pad=8)
ax.set_xticks([0,20,40,60,80,100],labels=['0','20','40','60','80','100%'])
ax.grid(axis='x',color=light,lw=1,zorder=0)
for r in [3.34,6.66]:
    yy=.20+r*.0533
    fig.add_artist(plt.Line2D([.045,.956],[yy,yy],transform=fig.transFigure,color=light,lw=1))
xcols=[.743,.837,.929]
for xx,s,c in zip(xcols,('S 出手','正收益','损失'),(g,blue,rust)):
    label(xx,.79,s,c,11,True,'center')
label(.045,.79,'模型与数据集',weight=True);label(.208,.79,'种子',weight=True,ha='center')
for xx,m,c,s in [(.257,'s',g,'S 出手份额'),(.383,'o',blue,'N6 正收益份额'),(.539,'D',rust,'N6 损失份额')]:
    fig.add_artist(plt.Line2D([xx],[.79],marker=m,color=c,markersize=7,linestyle='',transform=fig.transFigure))
    label(xx+.013,.79,s,c,10)
for k,(name,dataset,code) in enumerate([('Wayformer','WOMD','WF-W'),('AutoBot','WOMD','AB-W'),('AutoBot','nuPlan 留出','AB-N')]):
    y0=8.33-3.33*k
    label(.045,.20+y0*.0533+.013,name,ink,12.8,True);label(.045,.20+y0*.0533-.017,dataset,grey,10.8)
    for shift,fit in zip([1,0,-1],['06','07','08']):
        y=y0+shift*.94;yf=.2+y*.0533
        x,up,down=[v*100 for v in db[(code,fit)]]
        assert x<min(up,down)
        label(.208,yf,fit,grey,11,False,'center')
        ax.plot([x,min(up,down)],[y,y],color='#b2c5ce',lw=2.8,zorder=1)
        ax.scatter([x],[y],color=g,marker='s',s=48,zorder=3)
        ax.scatter([up],[y+.135],color=blue,edgecolor='white',lw=.8,s=63,zorder=4)
        ax.scatter([down],[y-.135],color=rust,edgecolor='white',lw=.8,marker='D',s=46,zorder=4)
        for xx,z,c,upper in zip(xcols,(x,up,down),(g,blue,rust),(True,False,False)):
            s=('≤ ' if upper else '≥ ')+format((math.ceil(z*10) if upper else math.floor(z*10))/10,'.1f')+'%'
            label(xx,yf,s,c,10.5,True,'center')
label(.045,.093,'为统一读法，出手份额向上取整，收益与损失份额向下取整。Wayformer 后两列为代数下界，nuPlan 首列为日权上界。',grey,10)
label(.045,.049,'每行是一颗拟合的描述。同一数据集共用案例。图中距离不代表置信区间，不能据此判断出手后的净胜负。',grey,10)
fig.savefig(p/'support.png',dpi=144)
print('matplotlib',matplotlib.__version__)
