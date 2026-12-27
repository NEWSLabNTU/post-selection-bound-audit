"""Plot from previously released aggregate cells only. Run next to the two TSVs."""
from pathlib import Path
import csv,hashlib
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Patch
from matplotlib.lines import Line2D
root=Path(__file__).resolve().parent
def rows(name,pin):
 f=root/name
 assert hashlib.sha256(f.read_bytes()).hexdigest()==pin
 with f.open(encoding='utf-8-sig') as stream:
  return list(csv.reader(stream,delimiter='\t'))[1:]
cells=rows("AUTOBOT_SWINGS.tsv","9731577c2ba3efc9c657434a9c701f193036e2a018501a8a8e9306a807cf968f")
base=rows("AUTOBOT_MAIN.tsv","748e54c6f6055651ea37b327bb23aab696728bb72f7d14184796404aabe4e090")
assert [r[2] for r in cells]==['20261006','20261007','20261008','mean']
[w]=[r for r in base if r[:3]==['WOMD','pool','W2']]
assert w[4]=='95%' and abs(float(cells[-1][3])-float(w[3]))<1e-10
plt.rcParams.update({'font.family':'DejaVu Sans','font.size':10})
fig,axes=plt.subplots(1,2,figsize=(12.4,5.2))
fig.subplots_adjust(left=.093,right=.973,top=.735,bottom=.235,wspace=.20)
ink='#172c3e';muted='#455c6a';loss='#bb5237';gain='#08796f'
fig.text(.044,.917,'AutoBot  /  WOMD',weight='bold',fontsize=12,color=muted)
fig.text(.044,.845,'How much do gains and losses offset each other?',fontsize=19,weight='bold',color=ink)
for i,(ax,positive,negative,net,title) in enumerate(zip(axes,[13,16],[14,17],[3,12],['A    S vs. N6','B    S vs. the better of C and N6, chosen in hindsight'])):
 ax.set_title(title,loc='left',fontsize=11.6,pad=11,weight='bold',color=ink)
 for y,row in zip((3,2,1,0),cells):
  pos,neg,delta=map(float,(row[positive],row[negative],row[net]))
  assert abs(pos-neg-delta)<1e-9
  ax.barh(y,-neg,.43,color=loss)
  ax.barh(y,pos,.43,color=gain)
  ax.text(-neg+1.1,y,f'−{neg:.2f}',va='center',color='white',size=9)
  ax.text(pos-1.1,y,f'+{pos:.2f}',ha='right',va='center',color='white',size=9)
  ax.plot(delta,y,marker='D',markersize=6,color=ink,markeredgecolor='white',markeredgewidth=.9)
  ax.text(delta,y+.286,f'{delta:+.3f}',va='bottom',ha='center',fontsize=9.5,color=ink,weight='bold')
 ax.set_xlim(-45,35);ax.set_ylim(-.50,3.83)
 ax.set_xticks(range(-40,31,10))
 ax.set_yticks([3,2,1,0],['Seed 06','Seed 07','Seed 08','Mean'])
 ax.get_yticklabels()[-1].set_fontweight('bold')
 ax.set_axisbelow(True);ax.grid(axis='x',color='#dfe7ea',lw=.7)
 ax.axvline(0,color=ink,lw=.85,zorder=1)
 ax.spines[:].set_visible(False)
 ax.tick_params(length=0,pad=4,colors=muted,labelsize=9)
 ax.set_xlabel('Reduction in top-1 ADE at 3 s (mm)',color=ink,labelpad=7,fontsize=10)
fig.legend(handles=[Patch(color=loss,label='Loss contribution'),Patch(color=gain,label='Gain contribution'),Line2D([],[],color=ink,marker='D',ls='',label='Net reduction')],frameon=False,loc='lower left',ncol=3,bbox_to_anchor=(.037,.063),labelcolor=ink,fontsize=10)
fig.text(.045,.039,f'Both contributions use all scenes. Means weight seeds equally. The original 95% paired interval for mean W2 in A is [{float(w[5]):.3f}, {float(w[6]):.3f}] mm. Panel B is descriptive.',color=muted,size=9.25)
for ext in ('png','pdf'):
 path=root/f'AutoBot_WOMD_CL1324.{ext}'
 assert not path.exists()
 fig.savefig(path,dpi=180 if ext=='pdf' else 115,facecolor='white')
 print(path.name,hashlib.sha256(path.read_bytes()).hexdigest())
