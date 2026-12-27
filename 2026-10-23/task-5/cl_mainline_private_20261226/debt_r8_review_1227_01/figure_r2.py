"""Rendering-only r2. Mask the zero line behind point labels to distinguish their signs. Same numbers.
Forest plot from authorized aggregates only. No access to underlying data."""
from pathlib import Path
from hashlib import sha256
import json,re,math
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.ticker import FuncFormatter
from matplotlib.lines import Line2D
p=Path(__file__).resolve().parent
def read(f,h):
    b=Path(f).read_bytes()
    print('input',f,'observed',sha256(b).hexdigest(),'expected',h)
    assert sha256(b).hexdigest()==h
    return b.decode('utf-8-sig')
source=read(*["cl_mainline_board_dense_20261222\\codex_science_20261226\\MAINLINE_BOARD_6_20261226_r6.md","3cfbdde57f7dfade2d2ba19ef901415b99fad9455a28c3747ab02ce72bdc1258"]).splitlines()
pairs=json.loads(read(*["cl_mainline_private_20261226\\mtr_womd_sc_resume_1227\\tail.json","946ad18ac665962d6b2af813a6dc263312f880969b12abeb9308ea75f8667cd8"]))['by_support']['all']['pairs']
other={}
for i in (112,113,114):
    t=source[i-1].split('|')
    other[t[1]]=[float(x) for x in re.findall(r'-?\d+\.\d+',t[3].replace('−','-'))]
print('old rows',other,'expected 3 rows, 3 numbers each')
assert all(len(t)==3 for t in other.values()) and len(other)==3
other['MTR']=[min(x['point'] for x in pairs.values())]+[min(x['simultaneous95'][i] for x in pairs.values()) for i in range(2)]
INK='#192D41'; C='#34627C'; G='#007767'; L='#CAD5DC'; dark='#A85519'
plt.rcParams.update({'font.family':'DejaVu Sans','font.size':10,'axes.labelcolor':INK,'text.color':INK,'xtick.color':INK,'ytick.color':INK,'axes.unicode_minus':True,'svg.fonttype':'path'})
fig=plt.figure(figsize=(11.5,6.1),facecolor='white')
left=fig.add_axes([.098,.235,.36,.548]); right=fig.add_axes([.58,.235,.383,.548])
fig.text(.037,.927,'How much does selecting an agent add on WOMD?',weight='bold',size=17)
fig.text(.037,.875,'All evaluation scenes   /   S minus direct correction in mm of 3 s ADE reduction   /   Positive favors S',size=10.3,color=C)
fig.text(.037,.81,'A   Against the best of ten fixed corrections',weight='bold',size=11)
fig.text(.505,.81,'B   MTR against each fixed correction',weight='bold',size=11)
for ax in [left,right]:
    ax.set_axisbelow(True);ax.grid(axis='x',color='#E5EBEF',lw=.8)
    for s in ax.spines.values():s.set_visible(False)
    ax.axvline(0,color=INK,lw=1.15,ls='--')
    ax.tick_params(axis='both',length=0,pad=7)
    ax.xaxis.set_major_formatter(FuncFormatter(lambda x,_: f'{x:g}'.replace('-','−')))
    ax.set_xlabel('Improvement (mm)',labelpad=8,fontsize=10)
def mark(ax,i,l,h,c,w):
    ax.plot([l,h],[i,i],color=c,lw=w,solid_capstyle='round',zorder=3)
for i,(j,(v,l,h)) in enumerate(other.items()):
    c=G if l>0 else C
    mark(left,i,l,h,c,2.5)
    left.scatter(v,i,color=c,s=49,zorder=4,edgecolor='white',lw=.9)
    left.text(v,i-.21,f'{v:+.3f}',ha='center',color=c,fontsize=9,weight='bold',bbox=dict(facecolor='white',edgecolor='none',pad=.55),zorder=6)
left.set(yticks=range(4),yticklabels=list(other),ylim=(3.48,-.62),xlim=(-1.83,3.11),xticks=[-1,0,1,2,3])
order=['CG|F0','C|F0','N1|F0','N2|F0','N3|F0','N4|F0','N5|F0','N6|F0','N6-1se','M1']
for i,j in enumerate(order):
    a=pairs[j];l,h=a['simultaneous95'];v=a['point']
    c=G if l>0 else C
    if i==0: right.axhspan(-.4,.4,color='#F0F4F7')
    mark(right,i,l,h,L,2.2);mark(right,i,*a['ordinary95'],c,2.65)
    right.scatter([v],[i],s=33,color=c,edgecolor='white',lw=.8,zorder=4)
right.set(yticks=range(10),yticklabels=[j.split('|')[0] for j in order],ylim=(9.6,-.62),xlim=(-.36,1.17),xticks=[-.25,0,.25,.5,.75,1.])
for i,l in enumerate(right.get_yticklabels()):
    if pairs[order[i]]['simultaneous95'][0]>0:l.set_color(G);l.set_weight('bold')
fig.text(.037,.092,'A   Projected simultaneous 95% intervals within each model.',size=9.1)
fig.text(.505,.092,'B   Thick lines show paired 95% intervals. Pale extensions show simultaneous 95%.',size=8.55)
fig.text(.037,.047,'Green indicates a positive simultaneous lower limit. DenseTNT lacks a comparable band here. Models share scenes.   /   Internal review',size=9,color=C)
out=p/'mtr_fixed_r2.png'
with out.open('xb') as f:fig.savefig(f,dpi=150,format='png')
print('figure',out.name,'observed panels',len(fig.axes),'expected 2',sha256(out.read_bytes()).hexdigest())