"""Plot only previously released summaries. Run python -IB .../figure.py. No resampling."""
from pathlib import Path
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.font_manager import FontProperties
from matplotlib.colors import to_rgba
from statistics import mean
import csv,hashlib,sys
h=Path(__file__).resolve().parent
b=(h/'CELLS.tsv').read_bytes()
assert hashlib.sha256(b).hexdigest()=='a15be661b8e552d29cee8a1b2e8b65f5882ab506802f71650223a338e047c651'
print(matplotlib.__version__,sys.version)
d=list(csv.DictReader(b.decode().splitlines(),delimiter='\t'))
t=FontProperties(fname='C:/Windows/Fonts/msyh.ttc')
bold=FontProperties(fname='C:/Windows/Fonts/msyhbd.ttc')
fig=plt.figure(figsize=(12,6.05),dpi=165,facecolor='#fafaf8')
ink='#142d36';sub='#425761'
def tx(x,y,s,size=11,color=ink,heavy=False,**kw):
    fig.text(x,y,s,fontproperties=bold if heavy else t,fontsize=size,color=color,**kw)
tx(.036,.914,'同一预测难度档内，候选增多时，事后空间和实际增量怎样变？',18,heavy=True)
tx(.036,.855,'AutoBot   /   nuPlan 留出集   ·   三个训练实例同名格等权   ·   单位为毫米   ·   各格只报点值',11,sub)
for x0,title,mkey,color in ((.104,'原生预测上的事后替换空间   H','H_native','#12645e'),(.57,'相对一次前向修正的实际增量   W2','S - N6','#81430e')):
    ax=fig.add_axes((x0,.226,.39,.499),frameon=False)
    tx(x0+.005,.777,title,13,color,True)
    ax.set(xlim=(0,3),ylim=(0,5));ax.axis('off')
    for x,L in enumerate(('L=1-26','L=27-52','L>=53')):
        ax.text(x+.5,-.29,['1 – 26','27 – 52','≥ 53'][x],ha='center',fontproperties=t,fontsize=11,color=sub)
        for row in range(5):
            y=4-row; key=f'Q{row+1}|'+L
            vals=[float(a[mkey]) for a in d if a['cell']==key];assert len(vals)==3
            v=mean(vals);lo,hi=(40,132) if mkey=='H_native' else (0,9.5)
            scale=min(1,max(0,(v-lo)/(hi-lo)))
            mix=.06+.74*scale
            face=[1-(1-a)*mix for a in to_rgba(color)[:3]]
            ax.add_patch(plt.Rectangle((x+.01,y+.022),.98,.956,lw=0,facecolor=face))
            ax.text(x+.5,y+.5,format(v,'.1f' if mkey=='H_native' else '+.2f'),ha='center',va='center',fontproperties=bold,fontsize=14,color='white' if mix>.58 else ink)
            if x==0:ax.text(-.075,y+.5,'Q'+str(row+1),ha='right',va='center',fontproperties=bold,fontsize=11,color=sub)
tx(.036,.093,'横轴为输入槽外的对象数 L，纵轴按事前难度分数从低到高排列。左右分别着色，颜色深浅只在同一表内比较。',10,sub)
tx(.036,.042,'每颗种子各有 4,081 个可替换窗。每格按原车日层级重新加权，各颗同名格的窗口可不同。H 和 W2 的基线不同。',10,sub)
fig.savefig(h/'cells.png',facecolor=fig.get_facecolor(),metadata={'Software':'Matplotlib '+matplotlib.__version__})
