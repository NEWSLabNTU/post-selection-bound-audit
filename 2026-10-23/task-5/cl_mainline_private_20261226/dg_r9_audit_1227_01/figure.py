from pathlib import Path
import os,hashlib,re,sys
base=Path(__file__).resolve().parent
os.environ['MPLCONFIGDIR']=str(base/'mpl_local')
import matplotlib as mpl
mpl.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.font_manager import FontProperties
print(sys.version,sys.argv,'mpl',mpl.__version__)
arr=[]
for n,ex in [('folds','283f58615459d34f394e8ba8c422deffb0686cafd433fc0f41872f2df82587af'),('boundary_v2','7b44200e3ab4972ffa647d8f2e49bd5cb6ef05a82f62aa96ab19fc550b0b7744')]:
    data=(base/('records/'+n+'.txt')).read_bytes()
    h=hashlib.sha256(data).hexdigest()
    print(h,'expected',ex)
    assert h==ex
    arr.append(data.decode('utf-8-sig').splitlines())
def row(k,s):
    return next(l for l in arr[k] if l.startswith(s))
v=[float(row(0,t).split()[2]) for t in ('pool RD-R1','fold RD-R1')]+[float(row(0,'B V D_oof,').split()[-1])]
r=[int(re.search(r'(\d+) of 256',row(1,s))[1]) for s in ('population null','at least this many')]
print('labels',v,r)
f=FontProperties(fname='C:/Windows/Fonts/msyh.ttc').get_name()
ink='#102e43';teal='#036e68';red='#b23f26';muted='#3f6175';bg='#faf9f6';grid='#d4dee1'
mpl.rcParams.update({'font.family':f,'axes.unicode_minus':False,'axes.spines.left':False,'axes.spines.top':False,'axes.spines.right':False,'axes.edgecolor':'#b9c6cc','xtick.color':muted,'ytick.color':muted,'font.size':11,'axes.facecolor':bg,'axes.axisbelow':True})
fig=plt.figure(figsize=(14,6),facecolor=bg)
def title(x,y,s,fs=11,c=ink,w='normal'):
    fig.text(x,y,s,fontsize=fs,color=c,weight=w)
title(.04,.9,'两个合成反例：怎样的“胜出”容易被误读？'.replace('：','  '),21,w='bold')
title(.04,.83,'仅检验读法。每批以场景作配对单位，2,000 次重抽，每次重求非负最优权重。',12,muted)
title(.04,.705,'A    权重能否按折调整，会改变胜负',15,w='bold')
title(.04,.646,'五折，3,250 个场景。正值表示本窗组合更准。',11,muted)
a=fig.add_axes([.15,.235,.32,.35])
a.axvline(0,color=muted,lw=1.2)
a.set_xlim(-.057,.156);a.set_ylim(-.6,2.65)
a.set_yticks([2,1,0],['事后跨折共用','事后逐折调权','折外拟合（己）'])
a.set_xticks([-.05,0,.05,.10,.15],['−0.05','0','0.05','0.10','0.15'])
a.tick_params(axis='y',length=0,pad=10)
for y,x in zip([2,1,0],v):
    c=teal if x>0 else red
    a.plot([0,x],[y,y],lw=3.7,c=c)
    a.scatter([x],[y],s=62,c=c,zorder=5)
    a.text(x+(.005 if x>0 else -.005),y,('%+.4f'%x).replace('-','−'),va='center',ha='left' if x>0 else 'right',color=c,weight='bold',fontsize=11)
a.set_xlabel('借用组合误差 − 本窗组合误差（毫米）',color=muted,labelpad=8)
title(.535,.705,'B    总体打平，重抽下端仍可能为正',15,w='bold')
title(.535,.646,'256 批，每批 3,200 个场景，三颗拟合、两个速度组。',11,muted)
b=fig.add_axes([.662,.235,.295,.35])
b.set_xlim(0,256);b.set_ylim(-.64,1.66)
b.set_xticks([0,64,128,192,256])
b.set_yticks([1,0],['下端 > 0','下端 > 0.002 毫米\n（保守计数）'])
b.tick_params(axis='y',length=0,pad=10)
for y,cnt in zip([1,0],r):
    b.barh(y,256,.38,color='#e1e8eb')
    b.barh(y,cnt,.38,color=ink if y else '#437287')
    b.text(cnt-5,y,('至少 ' if y==0 else '')+str(cnt)+' / 256',ha='right',va='center',fontsize=11,weight='bold',color='white')
b.set_xlabel('满足条件的合成样本批数',color=muted,labelpad=8)
title(.04,.045,'两种事后对照的差，在 2,000 次重抽中始终异号。',11,ink)
title(.535,.045,'此处的频率只适用于这个边界构造，不能外推到五个模型。',11,ink)
fig.savefig(base/'folds_boundary.png',dpi=150)
print('RESULT: PASS')