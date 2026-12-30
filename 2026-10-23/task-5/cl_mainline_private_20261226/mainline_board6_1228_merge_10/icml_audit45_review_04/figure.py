from pathlib import Path
import os, json,sys
from hashlib import sha256
p=Path(__file__).resolve().parent
os.environ['MPLCONFIGDIR']=str(p/'mpl_local')
import matplotlib
matplotlib.use("Agg")
from matplotlib import font_manager as fm, pyplot as plt
from matplotlib.ticker import FormatStrFormatter
r=p/'records'/'synthetic.json'
digest=sha256(r.read_bytes()).hexdigest()
want='8ed0198a99d8b3e2efd5d93723a9c592bc4e22e3b3de11fad37e8d7b0f7d4e88'
print('input observed',digest,'expected',want)
assert digest==want
series=json.loads(r.read_text(encoding='utf8'))
print(sys.version,matplotlib.__version__)
fontfile=r'C:\Windows\Fonts\msyh.ttc'
bold=r'C:\Windows\Fonts\msyhbd.ttc'
if not Path(bold).is_file():bold=fontfile
ft=lambda size,heavy=False:fm.FontProperties(fname=bold if heavy else fontfile,size=size)
ink,slate,blue,rust='#15191D','#515961','#175C80','#A74325'
plt.rcParams.update({'axes.spines.top':False,'axes.spines.right':False,'axes.spines.left':False,'axes.spines.bottom':False,'axes.unicode_minus':False,'font.family':'DejaVu Sans'})
fig,axs=plt.subplots(1,2,figsize=(13.0,6.25),dpi=150)
fig.patch.set_facecolor('white')
fig.subplots_adjust(left=.063,right=.978,top=.745,bottom=.217,wspace=.205)
def label(x,y,s,fs,c=ink,heavy=False):
    fig.text(x,y,s,fontproperties=ft(fs,heavy),color=c,ha="left",va="center")
label(.029,.925,'同一动作要应付更多未来，曲线能告诉我们什么？',21,ink,True)
label(.029,.852,'合成反例    /    一帧距离误差，允许不动。每个点用精确概率计算，未使用五个模型的真实样本。',11.7,slate)
ms=list(range(1,21))
for ax in axs:
    ax.set_xlim(.75,20.25)
    ax.set_xticks([1,2,5,10,15,20])
    ax.tick_params(length=0,colors=slate,labelsize=10.5,pad=5)
    ax.grid(axis="y",color='#E0E5E9',lw=.8)
    ax.set_axisbelow(True)
    ax.set_xlabel('共同计分的未来数  m',labelpad=9,fontproperties=ft(11),color=ink)
    ax.yaxis.set_major_formatter(FormatStrFormatter('%.1f'))
axs[0].set_ylabel('平均改善（合成单位）',fontproperties=ft(11.5),color=ink,labelpad=10)
def series_line(ax,seq,col,marker):
    ax.plot(ms,seq,color=col,lw=2.25,marker=marker,markersize=5.5,markevery=[0,1,4,9,19],clip_on=False,zorder=3)
def t(ax,x,y,s,col,fs=11):
    ax.text(x,y,s,color=col,fontproperties=ft(fs),va='center')
a,b=axs
a.set_title('A   借来的残差会抹去场景差异',fontproperties=ft(14,True),loc='left',pad=13)
a.set_ylim(-.032,.867);a.set_yticks([0,.2,.4,.6,.8])
a.axhline(y=.2,color=ink,lw=1.4,dashes=(4,3))
series_line(a,series['stratified']['U'],blue,'o')
series_line(a,series['donor']['U'],rust,'s')
t(a,6.7,.55,'按真实场景抽取（有信号）',blue)
t(a,16.75,.463,'0.402',blue)
t(a,2.4,.147,'直接修正  0.200',ink,10.4)
t(a,10.65,.08,'两世界共用供窗  0.159',rust,10.5)
b.set_title('B   保留九成，决策收益仍可为零',fontproperties=ft(14,True),loc='left',pad=13)
b.set_ylim(-.04,1.070);b.set_yticks([0,.2,.4,.6,.8,1])
series_line(b,series['rare']['U'],rust,'s')
t(b,1.4,.838,'按所见未来择优',rust)
t(b,16.7,.821,'0.905',rust)
b.axhline(0,color=blue,lw=2.3)
t(b,1.35,.094,'决策时最优  0',blue)
t(b,3,.55,'99.5% 的时候赚 1',ink,12.2)
t(b,3,.425,'0.5% 的时候亏 199',ink,12.2)
label(.03,.055,'图 A    两世界的真实决策最优分别为 0 和 0.4。图 B    20 个未来都没遇到大损失的概率仍有 90.46%。',11,slate)
out=p/'future_panels.png'
with out.open('xb') as f:fig.savefig(f,format='png',facecolor='white')
plt.close(fig)
print(out.name,sha256(out.read_bytes()).hexdigest())
