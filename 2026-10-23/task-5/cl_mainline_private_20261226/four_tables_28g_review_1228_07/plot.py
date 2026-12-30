# coding: utf-8
from pathlib import Path
import os,sys
home=Path(__file__).parent
os.environ['MPLCONFIGDIR']=str(home/'mpl_cache')
import matplotlib as mpl
mpl.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.font_manager import FontProperties
from matplotlib.backends.backend_pdf import PdfPages
from matplotlib.lines import Line2D
from hashlib import sha256
import re,math
print('Python',sys.version.split()[0],'Matplotlib',mpl.__version__)
R=(home/'records'/'review.txt').read_bytes()
print('review input observed',sha256(R).hexdigest(),'expected 379cc36cc40a2c5830c14568bffc132d93484779ab9f01b9505c97a0012ebb40')
assert sha256(R).hexdigest()=='379cc36cc40a2c5830c14568bffc132d93484779ab9f01b9505c97a0012ebb40'
s=R.decode('utf-8-sig').splitlines()
def row(n):return s[n-1]
def vals(v):return [float(x) for x in re.findall(r'-?\d+\.\d+',v)]
ms=['AutoBot','NDPNet','Wayformer']
names=['32–44','45–64','≥65']
counts=[int(row(x).split()[-1]) for x in (25,36,47)]
fs=['C:/Windows/Fonts/msyh.ttc','C:/Windows/Fonts/msyhbd.ttc']
def font(size,b=False):
    return FontProperties(fname=fs[int(b)],size=size)
mpl.rcParams.update({'pdf.fonttype':42,'axes.unicode_minus':False,'figure.facecolor':'white','axes.facecolor':'white','xtick.color':'#222','ytick.color':'#222'})
def label(c,x,y,s,sz=12,b=False,**kw):
    return c.text(x,y,s,fontproperties=font(sz,b),**kw)
def rule(f,y):
    f.add_artist(Line2D([.046,.954],[y,y],transform=f.transFigure,color='#939393',lw=.85))
def page(tag,h1,h2):
    f=plt.figure(figsize=(13.7,8.35))
    label(f,.047,.943,'WOMD   /   '+tag,11,True,color='#535353')
    label(f,.953,.943,'三模型共同可换窗     n = 3,247',11,False,ha='right',color='#535353')
    label(f,.046,.866,h1,23,True)
    label(f,.047,.811,h2,13)
    rule(f,.773)
    return f
def labels(ax):
    for sp in ax.spines.values():sp.set_visible(False)
    ax.tick_params(length=0,pad=8)
    for l in ax.get_xticklabels()+ax.get_yticklabels():l.set_fontproperties(font(11))
def output(pdf,f,name):
    f.savefig(home/(name+'.png'),dpi=145,facecolor='white')
    pdf.savefig(f)
    plt.close(f)
    p=home/(name+'.png')
    print(p.name,p.stat().st_size,sha256(p.read_bytes()).hexdigest())
pdfp=home/'WOMD_28G_figures.pdf'
with PdfPages(pdfp,metadata={'Title':'WOMD 28G / 共同可换窗','Creator':'Codex'}) as pdf:
    fig=page('审计一    /    事后择优','对象多的窗里，固定抽 15 条能保留的上界份额更低','分母统一为各格、各档的原生误差。每窗允许不换，随机抽取按无放回择优的期望计算。')
    for j,m in enumerate(ms):
        ax=fig.add_axes([.077+j*.309,.332,.249,.342])
        label(ax,.5,1.18,m,15,True,ha='center',transform=ax.transAxes)
        seq=[vals(row(x+j).split('R15 ')[-1]) for x in (26,37,48)]
        ax.set_ylim(9,39);ax.set_xlim(-.3,2.3)
        ax.set_yticks([10,20,30],['10%','20%','30%'])
        ax.set_xticks(range(3),names)
        ax.grid(axis='y',c='#dddddd',lw=.8);ax.set_axisbelow(True)
        for i in (3,0):
            y=[r[i] for r in seq]
            err=[[r[i]-r[i+1] for r in seq],[r[i+2]-r[i] for r in seq]]
            ax.errorbar(range(3),y,yerr=err,color=('#141414' if i else '#565656'),fmt='o-' if i else 's--',ms=7,mfc='black' if i else 'white',mec='black',capsize=4,elinewidth=1.1,lw=1.8)
            for k,v in enumerate(y):
                label(ax,k,seq[k][i+2]+1.2 if i else seq[k][i+1]-1.1,f'{v:.1f}',10.5,ha='center',va='bottom' if i else 'top')
        labels(ax)
        label(fig,.2015+j*.309,.242,'抽 15 条保留上界的比例',10.2,False,ha='center',color='#505050')
        label(fig,.2015+j*.309,.194,'     /     '.join(f'{100*r[0]/r[3]:.1f}%' for r in seq),13,True,ha='center')
    labelspec=[Line2D([0],[0],marker='o',color='black',lw=1.8,label='完整菜单'),Line2D([0],[0],marker='s',ls='--',color='#565656',mfc='white',lw=1.8,label='随机 15 条')]
    fig.legend(handles=labelspec,ncol=2,frameon=False,loc='center',bbox_to_anchor=(.5,.13),prop=font(11))
    rule(fig,.093)
    label(fig,.047,.049,'横轴为周边对象数，三档各有 '+ '、'.join(f'{n:,}' for n in counts)+' 窗。误差线是各档原报的名义 95% 带，未给跨档差的配对带。',10.5,color='#404040')
    output(pdf,fig,'search')
    fig=page('审计一    /    相同候选数','等量抽取在两端改变差距的方向相反','每窗取两模型中较短菜单的长度，各自随机抽足该数量。纵轴为事后改善占原生误差的份额差，单位为百分点。')
    for i,m in enumerate(ms[1:]):
        ax=fig.add_axes([.091+.475*i,.32,.36,.377])
        low,mid,hi=vals(row(65+3*i).split('matched')[0])[-3:]
        adj=vals(row(65+3*i).split('matched')[1])
        overall=vals(row(75+i))
        ys=[[low,mid,hi,overall[3]],adj+[overall[6]]]
        label(ax,.5,1.085,m+' 减 AutoBot',15,True,transform=ax.transAxes,ha='center')
        ax.set_xlim(-.42,3.6);ax.set_ylim(-.95,8.45)
        xx=[0,1,2,3.18]
        ax.set_xticks(xx,names+['全体']);ax.set_yticks([0,2,4,6,8])
        ax.grid(axis='y',c='#dedede',lw=.8);ax.set_axisbelow(True)
        ax.axvline(2.58,color='#b5b5b5',lw=.95,ls=':')
        for k,x in enumerate(xx):
            l,r=ys[0][k],ys[1][k]
            ax.plot([x,x],[l,r],color='#787878',lw=2)
            for v,mark,fc,d in [(l,'o','black',1 if l>r else -1),(r,'s','white',-1 if l>r else 1)]:
                ax.plot(x,v,marker=mark,mec='black',mfc=fc,ms=8,mew=1.3)
                label(ax,x,v+d*.40,f'{v:.2f}',11,ha='center',va='bottom' if d>0 else 'top')
        labels(ax)
        label(fig,.271+.475*i,.211,f'低档到高档的差距增幅从 {hi-low:.2f} 降到 {adj[2]-adj[0]:.2f} 个百分点',12,True,ha='center')
    legend=[Line2D([0],[0],marker='o',color='black',ms=8,ls='',label='各用完整菜单'),Line2D([0],[0],marker='s',color='black',mfc='white',ms=8,ls='',label='逐窗等量抽取')]
    fig.legend(handles=legend,ncol=2,frameon=False,loc='center',bbox_to_anchor=(.5,.137),prop=font(11))
    rule(fig,.093)
    label(fig,.047,.049,'横轴为周边对象数。低档 AutoBot 菜单始终较长，高档始终较短。图示为点值，跨档差距增幅没有联合重抽区间。',10.5,color='#404040')
    output(pdf,fig,'matched')
print(pdfp.name,pdfp.stat().st_size,sha256(pdfp.read_bytes()).hexdigest())
