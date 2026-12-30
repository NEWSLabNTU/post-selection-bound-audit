"""Paper figure from the authorized aggregate-only audit. No original data inputs."""
from pathlib import Path
from hashlib import sha256
import sys,os
base=Path(__file__).parent
os.environ["MPLCONFIGDIR"]=str(base/"plot_cfg")
import matplotlib as mpl
mpl.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.lines import Line2D
from matplotlib.ticker import MultipleLocator
raw=(base/'records'/'audit.txt').read_bytes()
pin='bfba8de2c4f3f9c8c175fd267333ed61d247bcc6708c2322c1384a63165d68b0'
print('Python',sys.version.split()[0],'matplotlib',mpl.__version__,'observed',sha256(raw).hexdigest(),'expected',pin)
assert sha256(raw).hexdigest()==pin
rows={}
for line in raw.decode('utf-8-sig').splitlines():
    a=line.split()
    if a and a[0]=='SINGLE' and a[1]!='columns:':
        rows[a[1],a[2]]=list(map(float,a[3:]))
print('Rows observed',len(rows),'expected 15')
assert len(rows)==15
mpl.rcParams.update({'font.family':'DejaVu Sans','font.size':10,'axes.spines.top':False,'axes.spines.right':False,
    'axes.spines.left':False,'axes.spines.bottom':False,'axes.axisbelow':True,'pdf.fonttype':42,
    'xtick.major.size':0,'ytick.major.size':0,'xtick.color':'#333','ytick.color':'#222'})
fig,axs=plt.subplots(1,3,figsize=(10.8,4.1),sharey=True)
fig.subplots_adjust(left=.067,right=.982,wspace=.10,top=.78,bottom=.265)
pairs=[('white','#606060','32–44 surrounding agents (1,133 windows)'),('black','black','≥65 surrounding agents (1,043 windows)')]
h=[Line2D([0],[0],color=b,ls='none',marker='o',mfc=a,mec=b,mew=1.35,ms=6.4,label=txt) for a,b,txt in pairs]
fig.legend(handles=h,loc='upper center',ncol=2,frameon=False,bbox_to_anchor=(.51,1.004),columnspacing=2.4,handletextpad=.2,fontsize=10)
ks=['rm1','rm3','rm7','rm15','H']
ys=[4.4,3.4,2.4,1.4,0]
for ax,m in zip(axs,['AutoBot','NDPNet','Wayformer']):
    ax.set_title(m,fontsize=12,fontweight='bold',pad=8)
    ax.set_xlim(-.65,38.3)
    ax.set_ylim(-.57,4.93)
    ax.set_xticks([0,10,20,30])
    ax.set_yticks(ys,labels=['1','3','7','15','Full'])
    ax.xaxis.grid(True, color='#dedede', lw=.72)
    ax.axhline(.69,color='#aaa',lw=.82,ls=(0,(3,3)))
    for y,k in zip(ys,ks):
        for i,(fill,edge,txt) in enumerate(pairs):
            v=rows[m,k]
            x=v[i];l,u=v[11+i*2:13+i*2]
            ax.errorbar(x,y+(.145 if i==0 else -.145),xerr=[[x-l],[u-x]],fmt='o',ms=4.65,
                        mfc=fill,mec=edge,color=edge,elinewidth=1.12,capsize=2.6,mew=1.08,clip_on=False)
axs[0].set_ylabel('Swaps considered',labelpad=8)
fig.text(.52,.14,'Hindsight gain (% of mean native error)',ha='center',fontsize=11)
fig.text(.52,.040,'Fixed budgets use uniform sampling without replacement. Full uses all legal swaps. Bars show nominal 95% intervals for each group.',ha='center',fontsize=9,color='#444')
for ext in ('pdf','png'):
    out=base/('WOMD_budget_by_group.'+ext)
    with out.open('xb') as f:fig.savefig(f,format=ext,dpi=200)
    print(out.name,sha256(out.read_bytes()).hexdigest())
