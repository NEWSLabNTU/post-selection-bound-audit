"""Two views of one synthetic example. Read only the saved rows."""
import os,hashlib,re,sys
from pathlib import Path
base=Path(__file__).resolve().parent
os.environ['MPLCONFIGDIR']=str(base/'mpl_local')
import matplotlib as mpl
mpl.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.font_manager import FontProperties
print(sys.version,sys.argv,'mpl',mpl.__version__)
data=(base/'records/slope_scope.txt').read_bytes()
ref='30ed48b7bf6be972a96985e409d8cbbd63d0238239b6a9ded4894fbfb3830e66'
h=hashlib.sha256(data).hexdigest()
print('observed',h,'expected',ref);assert ref==h
rows=data.decode('utf-8-sig').splitlines()
def get(st):return next(z for z in rows if z.startswith(st))
def intervals(s):return [[float(k) for k in pair.split()] for pair in re.findall(r'\[([^\]]+)\]',get(s))]
v=[float(x) for x in get('three cheap slopes').split()[-4:]]
w=[float(x) for x in get('R9 A, absorbable').split()[-4:]]
l=[intervals('cheap slope band '+str(k))[0] for k in range(3)]+[intervals('S slope band')[0]]
r=[intervals('A R9 interval')[0]]+intervals('pooled point and interval')
print(v,l,w,r)
f=FontProperties(fname='C:/Windows/Fonts/msyh.ttc').get_name()
ink='#173247';gray='#475f70';blue='#125a91';teal='#007967';orange='#b3522a';bg='#fafaf8'
mpl.rcParams.update({'font.family':f,'axes.unicode_minus':False,'axes.spines.left':False,'axes.spines.top':False,'axes.spines.right':False,'axes.edgecolor':'#b9c6cc','xtick.color':gray,'ytick.color':ink,'font.size':11.5,'axes.facecolor':bg,'axes.axisbelow':True})
fig=plt.figure(figsize=(14,6.05),facecolor=bg)
def t(x,y,s,size=11,clr=ink,bold=False):fig.text(x,y,s,fontsize=size,color=clr,weight='bold' if bold else 'normal')
t(.037,.898,'只靠折号和一列修正就能复现 S，跨折共用权重仍会判本窗组合领先',20,bold=True)
t(.037,.834,'合成反例   /   3,000 个场景，五折，两个速度组。三个训练实例设为相同，按场景配对重抽 2,000 次。',12,gray)
t(.037,.71,'A    固定原起点，再给哪一列加一点权重？',15,bold=True)
t(.037,.65,'斜率为正，说明沿该列的小步能降低误差。',11.5,gray)
t(.53,.71,'B    本窗组合能领先多少？',15,bold=True)
t(.53,.65,'比较组的误差减去本窗组合误差。正值为领先。',11.5,gray)
def panel(pos,lab,x,ci,col,limits,ticks):
    ax=fig.add_axes(pos)
    ax.set_xlim(*limits);ax.set_ylim(-.65,len(x)-.38)
    ax.set_yticks(range(len(lab)),lab);ax.invert_yaxis()
    ax.set_xticks(ticks)
    ax.grid(axis='x',c='#dfe6e8',lw=1)
    ax.axvline(0,c='#526c7b',lw=1.3)
    ax.tick_params(axis='y',length=0,pad=9)
    for i,(p,(l,u),c) in enumerate(zip(x,ci,col)):
        ax.plot([l,u],[i,i],c=c,lw=5,solid_capstyle='round')
        ax.plot([p],[i],'o',ms=9,c=c)
        ax.annotate(('%+.4f'%p).replace('-','−'),(u,i),xytext=(11,0),textcoords='offset points',va='center',color=c,fontsize=11.5,weight='bold')
    return ax
panel([.134,.239,.328,.341],['修正轴一','修正轴二','N6','S 的位移'],v,l,[blue]*3+[teal],(-.085,.088),[-.08,-.04,0,.04,.08])
panel([.662,.239,.301,.341],['折外拟合的底','跨折共用＋底','折内分别调权'.replace('折内分别','按折分别')],[w[0],w[2],w[3]],r,[teal,teal,orange],(-.012,.085),[0,.02,.04,.06,.08])
t(.037,.092,'点为原样本值，线为重抽的中间 95% 范围，极短的线由点覆盖。左图单位为毫米／单位权重，右图单位为毫米。',11,gray)
t(.037,.041,'本例只检验解释范围。实际模型是否存在这种差异，仍须用获准实验判断。',11,gray)
out=base/'scope.png'
with out.open('xb') as writer:fig.savefig(writer,format='png',dpi=150)
print(out,hashlib.sha256(out.read_bytes()).hexdigest())