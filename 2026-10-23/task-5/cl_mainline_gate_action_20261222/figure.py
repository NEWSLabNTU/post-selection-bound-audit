"""Plot only verified full-step comparison amounts. Run at T5 using python -IB -X utf8."""
from pathlib import Path
import io,hashlib,contextlib,runpy
import matplotlib
matplotlib.use("Agg")
from matplotlib import pyplot as plt
from matplotlib.font_manager import FontProperties
from matplotlib.ticker import FuncFormatter
here=Path(__file__).resolve().parent
script=here/'review.py'
assert hashlib.sha256(script.read_bytes()).hexdigest()=='6cd893eb497eee2f2e07d624ac046c88f478a83bb92a1b60cd59abde0095434e'
with contextlib.redirect_stdout(io.StringIO()) as b:
    out=runpy.run_path(str(script))
assert b.getvalue().splitlines()==(here/'JOINT.txt').read_text('utf8').splitlines()
font=FontProperties(fname='C:/Windows/Fonts/msyh.ttc')
strong=FontProperties(fname='C:/Windows/Fonts/msyhbd.ttc')
ink,slate='#152E43','#415768'
teal,orange='#006F68','#97401A'
fig,ax=plt.subplots(figsize=(12.3,6.0),dpi=127)
fig.subplots_adjust(left=.17,right=.767,bottom=.195,top=.77)
def text(x,y,t,size=11,c=ink,ba=False,align='left'):
    fig.text(x,y,t,fontproperties=strong if ba else font,fontsize=size,color=c,ha=align)
text(.035,.928,'AutoBot   |   两臂都出手时，正反两个方向都有差异',17,ba=True)
text(.035,.868,'整条表示全体金额。深色为至少发生在共同出手窗的部分，浅色的归属仍未确定。',11.3,c=slate)
text(.310,.806,'N6 误差较小',12,orange,True,'center')
text(.618,.806,'S 误差较小',12,teal,True,'center')
text(.822,.806,'W2 净值',11.3,ink,True,'center')
text(.928,.806,'共同占比下界',11.3,ink,True,'center')
ys=[5.5,4.5,3.5,2,1,0]
ax.set(xlim=(-36,36),ylim=(-.50,6),xticks=range(-30,31,10),yticks=[])
ax.tick_params(axis='both',labelsize=10.5,colors=slate,length=0,pad=7)
ax.xaxis.set_major_formatter(FuncFormatter(lambda x,p:str(abs(int(x)))))
ax.spines[:].set_visible(False)
ax.grid(axis='x',color='#E3E9EC',lw=.75,zorder=0)
ax.set_axisbelow(True)
ax.axvline(0,color=ink,linewidth=.9)
ax.axhline(2.75,color='#D4DEE6',linewidth=1,xmin=-.22,xmax=1.33,clip_on=False)
for r,y in zip(out['rows'][:6],ys):
    for v,c in [(-r['N'],'#EFD6C6'),(r['P'],'#C0E4DF'),(-r['Ln'],orange),(r['Lp'],teal)]:
        ax.barh(y,v,height=.63,color=c,edgecolor='none')
    for v in (-r['Ln'],r['Lp']):
        ax.text(v/2,y,'%.2f'%abs(v),color='white',va='center',ha='center',fontsize=10.8,fontweight='bold')
    for v in (-r['N'],r['P']):
        ax.text(v/2,y, '',ha='center',va='center')
        end=v+(-.6 if v<0 else .6)
        ax.text(end,y,'%.2f'%abs(v),color=slate,va='center',ha='right' if v<0 else 'left',fontsize=9.6)
    for x,s,c in [(-52,'nuPlan' if r['source']=='AB-N' else 'WOMD',ink),(-44,r['k'][-2:],ink),(42.7,'%+.3f'%r['D'],ink),(55.4,'%.1f%%'%(r['L']/r['gross']*100),slate)]:
        ax.text(x,y,s,fontsize=11.4,ha='center',va='center',color=c,clip_on=False,fontweight='bold' if x==42.7 else 'normal')
text(.465,.093,'逐窗 ADE 差额按方向分别求和，再按全体原权重平均（mm）',10.6,slate,False,'center')
text(.035,.03,'每行是一颗拟合。右列是共同出手的绝对差额下界除以全体绝对差额，按最近一位小数展示。图中未使用假设的缩步结果。',10.1,slate)
with (here/'gate_actions.png').open('xb') as f:
    fig.savefig(f,format='png',facecolor='white',metadata={'Software':'Matplotlib'})
