"""python -I -B cl_mainline_q_geometry_20261220/figure.py. Pure aggregate figure."""
from pathlib import Path
import matplotlib as mpl
mpl.use('Agg')
import matplotlib.pyplot as plt
p=Path(__file__).resolve().parent
rows=(p/'STATS.txt').read_text(encoding='utf-8-sig').splitlines()
assert rows[-1]=='FULL PASS'
names=['Hold','WOMD','WF']
titles=['AutoBot   ·   nuPlan holdout','AutoBot   ·   WOMD','Wayformer   ·   WOMD']
get=lambda name:list(map(float,next(z for z in rows if z.startswith(name+' ')).split()[1:]))
navy='#112F45';muted='#4D6277';teal='#026E64';amber='#BA4C0F';grid='#D7E3EA'
colors=['#245294','#A34412','#00796B']
mpl.rcParams.update({'font.family':'DejaVu Sans','font.size':10.8,'text.color':navy,'axes.labelcolor':navy,'xtick.color':muted,'ytick.color':muted,'axes.edgecolor':grid,'axes.spines.right':False,'axes.spines.top':False,'axes.titleweight':'bold','axes.titlelocation':'left','axes.axisbelow':True})
fig,(a,b)=plt.subplots(1,2,figsize=(13.1,5.65),gridspec_kw={'width_ratios':[1,1.08]})
fig.subplots_adjust(left=.082,right=.966,bottom=.244,top=.746,wspace=.205)
fig.text(.043,.918,'A larger share of improvement need not yield a larger net gain',weight='bold',size=16.9)
fig.text(.043,.856,'Three-second top-1 ADE     /     C is the calibration for each dataset     /     descriptive point estimates',color=muted,size=10.8)
a.set_title('A    S and N6 compared separately with C',size=11.9,pad=12)
b.set_title('B    S compared directly with N6',size=11.9,pad=12)
a.set(xlim=(0,8.15),ylim=(-.58,5.65),xlabel='Improvement share of S minus N6 (percentage points)',ylabel='Net gain of S over N6 (mm)')
a.grid(color=grid,linewidth=.75)
a.axhline(0,color=muted,lw=1.1)
b.set(xlim=(-31,31),ylim=(-.4,3.45),yticks=[],xlabel='Paired ADE contributions (mm)')
b.spines['left'].set_visible(False);b.grid(axis='x',color=grid,linewidth=.75)
b.axvline(0,color=muted,lw=.95)
offs=[[(6,5),(-24,-9),(-19,-12)],[(6,4),(6,-12),(5,-12)],[(5,-11),(5,4),(6,3)]]
for k,name in enumerate(names):
    for i,seed in enumerate(['06','07','08']):
        z=get(name+'202610'+seed)
        a.scatter(z[7],z[2],s=66,c=colors[k],marker=['o','s','D'][k],zorder=5)
        a.annotate(seed,(z[7],z[2]),xytext=offs[k][i],textcoords='offset points',color=colors[k],size=9.5,weight='bold')
    z=get(name+'pool'); v=2.45-1.13*k
    pos,neg=z[12],z[13]
    b.barh(v,-neg,height=.31,color=amber);b.barh(v,pos,height=.31,color=teal)
    b.text(-30.5,v+.37,titles[k],weight='bold',size=10,color=colors[k],bbox=dict(facecolor="white",edgecolor="none",pad=0.4))
    b.text(30.5,v+.37,f'Net +{z[2]:.3f}',ha='right',size=10.3,weight='bold')
    for t,sgn in [(pos,1),(neg,-1)]:
        b.text(sgn*(t+.43),v,f'{sgn*t:+.2f}'.replace('-','−'),va='center',ha='left' if sgn==1 else 'right',color=teal if sgn==1 else amber,size=9.0,weight='bold')
b.text(-15,3.22,'N6 better',ha='center',color=amber,weight='bold',size=10)
b.text(15,3.22,'S better',ha='center',color=teal,weight='bold',size=10)
fig.text(.043,.103,'A   Labels identify the training seed. Improvement share weights each case by its absolute change in ADE relative to C.',color=muted,size=9.8)
fig.text(.043,.053,'B   Paired positive and negative contributions use all cases and equal seed weights. Neither panel displays confidence intervals.',color=muted,size=9.8)
fig.savefig(p/'paired.png',dpi=142,facecolor='white')
