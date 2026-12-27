"""Draw within-stratum residual shares for the audit appendix.
From project root, python -IB -X utf8 cl_mainline_difficulty_20261222/plot_within.py
No network, individual records or sampling.
"""
from pathlib import Path
import hashlib, json, statistics as st, math, sys
root=Path(__file__).resolve().parents[1]
pins={748: ('cl_mainline_difficulty_20261222/WITHIN.txt', '1b0991f08287592e4fdf5f78c4b356fca04f4d6b201c1d23e2b64bbffa3a0f38')}
def read(i):
    f,h=pins[i]
    b=(root/f).read_bytes()
    assert hashlib.sha256(b).hexdigest()==h,(i,h)
    return b.decode('utf-8-sig')
def j(i):return json.loads(read(i))
def check(a,b,tol=1e-8):assert abs(a-b)<tol,(a,b)
def emit(*v):print(*(f'{x:.10f}' if type(x) is float else x for x in v))
ks=['20261006','20261007','20261008']
mean=st.fmean
print('Python',sys.version.split()[0],'descriptive, full-precision inputs, no random draws')
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.font_manager import FontProperties
reg,bold=[FontProperties(fname='C:/Windows/Fonts/msyh'+x+'.ttc') for x in ('','bd')]
rows=[l.split() for l in read(748).splitlines() if l.startswith('WITHIN 2026')]
assert len(rows)==12
d={(r[1][-2:],r[3],r[2]):100*float(r[9]) for r in rows}
fig=plt.figure(figsize=(11.8,6.0),facecolor='white')
navy='#142C43';grey='#445D6B';teal='#007568';rust='#AA4B1C'
def label(x,y,s,sz=10,c=navy,b=False,ha='left'):
    fig.text(x,y,s,ha=ha,va='center',fontproperties=bold if b else reg,fontsize=sz,color=c)
label(.035,.932,'AutoBot  /  nuPlan 留出     ·     S 出手窗承载的 N6 正收益与损失',11,grey,True)
label(.035,.859,'扣除分层构成能解释的最大份额后，两个方向仍有剩余',18,navy,True)
label(.035,.79,'每条横线表示实测份额减去分层解释上界的差，单位为百分点。分档越粗，越可能漏掉格内差异。',10.5,grey)
for idx,(g,title,c) in enumerate([('P_diff','预测难度 × 候选数',teal),('actual_J','实际误差 × 候选数',rust)]):
    x0=.144+idx*.435
    ax=fig.add_axes([x0,.23,.37,.435])
    label(x0,.718,title,12,c,True)
    ax.set_xlim(0,10.55);ax.set_ylim(-.55,5.65)
    ax.set_xticks(range(0,11,2));ax.set_yticks([])
    ax.xaxis.grid(True,color='#E0E8EC',lw=.85)
    ax.set_axisbelow(True);ax.axvline(0,color='#93A4AC',lw=1.3)
    for spine in ax.spines.values():spine.set_visible(False)
    ax.tick_params(axis='x',length=0,labelsize=9.5,labelcolor=grey,pad=5)
    for y in [1.5,3.5]:ax.axhline(y,color='#E7EEF1',lw=1.0)
    for k,y in [('06',5),('07',3),('08',1)]:
        for sg,lab,yy in [('+','正收益',y),('-','损失',y-1)]:
            v=d[k,sg,g]
            ax.plot([0,v],[yy,yy],lw=5.2,color=c,solid_capstyle='butt')
            ax.scatter([v],[yy],s=34,color=c,zorder=4)
            ax.text(v+.22,yy,f'{math.floor(v*100)/100:.2f}',ha='left',va='center',fontsize=10,color=c,fontweight='bold')
            if idx==0:
                yf=.23+.435*(yy+.55)/6.2
                label(.035,yf,k if sg=='+' else '',10.5,navy,True)
                label(.074,yf,lab,10.5,grey)
label(.035,.112,'每颗 4,081 个可换窗。两种分层各含 15 格，分别计算。下界向下保留两位，描述已评样本，未作抽样推断。',10,grey)
label(.035,.056,'格内相关仍可能来自细分难度、共享输入或动作幅度。图中没有估计两种策略的胜负。',10,grey)
fig.savefig(Path(__file__).with_name('within.png'),dpi=145,facecolor='white')
print('matplotlib',matplotlib.__version__)