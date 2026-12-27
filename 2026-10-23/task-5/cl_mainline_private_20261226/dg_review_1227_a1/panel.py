"""Generate quantitative visualization using only the algebraic examples and already checked aggregate contrasts."""
from pathlib import Path
from hashlib import sha256
import os,sys
p=Path(__file__).resolve().parent
os.environ["MPLCONFIGDIR"]=str(p/'plot_config')
import matplotlib as mpl
mpl.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.font_manager import FontProperties
import numpy as np
print('Python',sys.version,'numpy',np.__version__,'matplotlib',mpl.__version__)
q=p/'records/menu.txt'
h=sha256(q.read_bytes()).hexdigest()
pin='26f719d50a3902be9faeb3c45c74f1fe4421c7b26057c4c936ce75fe98226a69'
print('logged aggregates observed',h,'expected',pin)
assert h==pin
L=q.read_text(encoding='utf8').splitlines()
select=[x for x in L if x.startswith('compression ') and '三颗均值' in x]
print('aggregate rows observed',len(select),'expected 9')
assert len(select)==9
labels=['NDPNet','AutoBot','Wayformer']
values=[]
for name in labels:
    v=[x.split()[-6:] for x in select if x.split()[1]==name]
    values.append([float(v[0][0])]+[float(x[1]) for x in v])
    print(name,values[-1])
fontfile=Path(os.environ.get("WINDIR","C:/Windows"))/"Fonts"/"msyh.ttc"
font=FontProperties(fname=fontfile) if fontfile.is_file() else None
mpl.rcParams.update({'font.family':font.get_name() if font else 'DejaVu Sans','axes.unicode_minus':False,'axes.spines.left':False,'axes.spines.top':False,'axes.spines.right':False,'axes.edgecolor':'#C6CFD7','savefig.facecolor':'#FCFBF8','axes.facecolor':'#FCFBF8','axes.axisbelow':True,'xtick.color':'#354A5B','ytick.color':'#354A5B','font.size':10.5})
print('font',mpl.rcParams['font.family'])
ink='#132E43'; teal='#047D7B'; orange='#B5492C'; muted='#475F71'; bkg='#FCFBF8'
fig=plt.figure(figsize=(14.2,6.25),facecolor=bkg)
def zh(a,b):return a if font else b
fig.text(.044,.927,zh('保住事后最优动作，能保住有噪声时的选择价值吗？','Does keeping hindsight winners preserve value under uncertainty?'),fontsize=21,weight='bold',color=ink)
fig.text(.044,.861,zh('左图给出可精确求解的反例。右图只比较事后上界，真实策略的损失仍待测量。','Exact synthetic counterexample at left. At right, only hindsight losses are known.'),fontsize=12,color=muted)
a=fig.add_axes([.066,.255,.387,.465]);b=fig.add_axes([.548,.255,.407,.465])
fig.text(.044,.779,zh('A   合成菜单   |   同一未来的正反两种可能','A    Two possible futures, synthetic menu'),fontsize=13,color=ink,weight='bold')
fig.text(.524,.779,zh('B   WOMD   |   只保留不动和七个代表，少了多少事后空间','B    WOMD   |   Headroom lost with seven swaps + stay'),fontsize=13,color=ink,weight='bold')
r=np.linspace(0,1,601);A=np.maximum(r-.5,0.);B=np.maximum(.4*r,A)
a.set_xlim(-.012,1.026);a.set_ylim(-.009,.544);a.set_yticks(np.arange(0,.51,.1));a.set_xticks([0,.25,.5,.75,1]);a.grid(axis='y',color='#E1E7EA',lw=.8);a.tick_params(length=0,pad=7)
a.fill_between(r,A,B,color='#C3E5E1',alpha=.72)
a.plot(r,.5*r,ls=(0,(3,3)),lw=1.9,color='#8599A5')
a.plot(r,B,lw=3.2,color=teal);a.plot(r,A,color=orange,lw=2.6,ls=(0,(6,2)))
a.plot([.5,.5],[0,.2],lw=1.3,color=ink);a.scatter([.5,.5,1],[.2,0,.5],s=49,c=[teal,orange,ink],zorder=5,ec=bkg,lw=1,clip_on=False)
def word(ax,x,y,string,color):ax.text(x,y,string,fontsize=10,color=color,va='center',ha='left',bbox={'pad':.7,'fc':bkg,'ec':'none','alpha':.9})
word(a,.035,.458,zh('间歇揭示方向，两菜单相同','Intermittent reveal, both menus'),'#627781')
a.annotate('',xy=(.66,.33),xytext=(.34,.434),arrowprops=dict(arrowstyle='-',lw=1,color='#8396A1'))
word(a,.035,.276,zh('B  保留短步','B   Short step kept'),teal);a.annotate('',xy=(.36,.144),xytext=(.25,.247),arrowprops=dict(arrowstyle='-',color=teal))
word(a,.585,.049,zh('A  缺少短步','A   No aligned short step'),orange)
word(a,.511,.141,'0.20',ink)
a.set_xlabel(zh('提示强度 r     （猜对符号的概率为 (1 + r) / 2）','Signal strength r     (accuracy = (1 + r) / 2)'),labelpad=8,color=ink)
a.set_ylabel(zh('最优期望改善（误差单位）','Expected gain (units)'),color=ink,labelpad=7)
b.set_ylim(-.63,2.58);b.set_xlim(0,2.26);b.set_xticks([0,.5,1,1.5,2]);b.set_yticks([]);b.tick_params(length=0,pad=7)
b.grid(axis='x',color='#E1E7EA',lw=.8)
for v,y,name in zip(values,[2,1,0],labels):
    b.hlines(y,min(v),max(v),color='#B9C5CE',lw=1.7)
    b.scatter(v[1:],[y]*3,s=56,facecolor=bkg,edgecolor=orange,lw=1.8,zorder=4)
    b.scatter(v[0],y,s=78,c=teal,ec=bkg,lw=1.1,zorder=5)
    b.text(.02,y+.02,name,color=ink,va='center',weight='bold')
    b.text(v[0],y-.18,'%.3f'%v[0],color=teal,va='top',ha='center',fontsize=10)
    b.text(np.mean([min(v[1:]),max(v[1:])]),y+.19,'%.3f – %.3f'%(min(v[1:]),max(v[1:])),color=orange,ha='center',fontsize=10)
b.set_xlabel(zh('每个可替换窗损失的原生事后上界（毫米）','Native headroom loss per eligible window (mm)'),labelpad=8,color=ink)
fig.text(.045,.091,zh('两菜单的事后改善同为 0.50。符号正确率 75% 时，','At 75% sign accuracy, a short step is useful,'),color=ink,fontsize=10)
fig.text(.045,.046,zh('菜单 B 多保住了 0.20，而这个动作从未赢过事后择优。','although it never wins in hindsight.'),color=ink,fontsize=10)
fig.text(.529,.091,zh('实心为真实误差，空心为三种时间形状的随机方向对照。','Filled = real errors. Hollow = three random-direction profiles.'),fontsize=10,color=ink)
fig.text(.529,.046,zh('三颗拟合等权。数值范围代表形状差异，不代表置信区间。','Equal fit weights. Ranges are across profiles, not confidence intervals.'),fontsize=10,color=ink)
nm=p/'menu_value.png'
with nm.open('xb') as f:fig.savefig(f,dpi=134,format='png')
print(nm.name,sha256(nm.read_bytes()).hexdigest())
print('RESULT: PASS')
