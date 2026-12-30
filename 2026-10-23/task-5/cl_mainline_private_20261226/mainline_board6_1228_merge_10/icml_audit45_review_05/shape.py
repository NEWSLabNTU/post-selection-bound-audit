"""Plot the two computed cases in records/bridge.txt. No other data."""
import sys,re,ast,hashlib
from pathlib import Path
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import matplotlib.lines as ml
from matplotlib.patches import Circle
P=Path(__file__).resolve().parent
raw=(P/'records'/'bridge.txt').read_bytes()
print(sys.version,matplotlib.__version__,'source',hashlib.sha256(raw).hexdigest())
assert hashlib.sha256(raw).hexdigest()=='e711467f574587361baff88f813ec383066cdd3eef366a4b7a4b3a74e62b4fa3'
data=[ast.literal_eval(l.split('penalties ')[1].split(' winner')[0]) for l in raw.decode().splitlines() if 'penalties ' in l]
print('example penalties',data,'expected winners A then B')
assert len(data)==2 and data[0][0]<data[0][1] and data[1][1]<data[1][0]
plt.rcParams.update({'font.family':'DejaVu Sans','font.size':11,'text.color':'#16191d','axes.unicode_minus':True})
fig=plt.figure(figsize=(10.8,5.35),dpi=155,facecolor='white')
fig.text(.5,.93,'Changing only the direction of spread can change the selected action',ha='center',size=16,weight='bold')
fig.text(.5,.874,'Synthetic example    /    same median, same mean radius (0.8 mm), same two candidate actions',ha='center',size=11.3)
for j,(u,v,title) in enumerate([(1,0,'Horizontal spread'),(0,1,'Vertical spread')]):
    mid=.26+.48*j
    fig.text(mid,.775,title,ha='center',weight='bold',size=13)
    ax=fig.add_axes([mid-.202,.205,.404,.54],aspect='equal')
    ax.set(xlim=(-1.75,1.75),ylim=(-1.44,1.44))
    ax.axis('off')
    for r in [.8,1]:
        ax.add_patch(Circle((0,0),r,ec='#dcdfe4',fc='none',lw=.9,ls='--'))
    ax.plot([-u,u],[-v,v],lw=2,color='#9a9fa6',zorder=1)
    for k in [-1,0,1]:
        ax.scatter([u*k],[v*k],s=400 if k else 200,color='#d8dde2',zorder=2,edgecolors='#808790',linewidth=.8)
    ax.scatter([0],[0],color='#14181b',marker='+',s=82,linewidths=1.9,zorder=4)
    ax.text(-.1,-.19,'m',ha='right',va='top',style='italic')
    for i,(x,y) in enumerate([(1,0),(0,.8)]):
        c='#006189' if i==j else '#202326'
        ax.scatter([x],[y],marker='D',s=73,edgecolors=c,facecolors=c if i==j else 'white',linewidth=1.8,zorder=4)
        ax.text(x+.19,y,('A','B')[i],ha='left',va='center',weight='bold',size=13,color=c)
    for i,p in enumerate(data[j]):
        fig.text(mid+(i-.5)*.188,.18,f"{('A','B')[i]}    +{p:.3f} mm",weight='bold' if i==j else 'normal',color='#006189' if i==j else '#202326',ha='center',size=12)
fig.text(.5,.095,'Values show excess expected distance over the median m. Blue marks the lower-cost action.',ha='center',size=10.6)
fig.text(.5,.045,'Grey circles show scenario mass (40%, 20%, 40%). A is 1.0 mm to the right of m. B is 0.8 mm above m.',ha='center',size=10.6)
with (P/'paired_shape.png').open('xb') as f:fig.savefig(f,format='png')
print('paired_shape.png',hashlib.sha256((P/'paired_shape.png').read_bytes()).hexdigest())