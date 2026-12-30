"""Published speed-layer point differences and A95 only. Independent x-axis scales."""
from pathlib import Path
import re,sys,hashlib
import numpy as np
import matplotlib as mpl
mpl.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.font_manager import FontProperties
fontfile=r'C:\Windows\Fonts\msyh.ttc'
boldfile=r'C:\Windows\Fonts\msyhbd.ttc'
regular=FontProperties(fname=fontfile)
bold=FontProperties(fname=boldfile if Path(boldfile).is_file() else fontfile)
print(sys.version,mpl.__version__,np.__version__)
path=Path(r'cl1329_keyan11\b2_1226\deliv3\B3_ITEM4B_SPEED_LAYERS_R2_20261226.md')
print('B3',hashlib.sha256(path.read_bytes()).hexdigest())
L=path.read_text(encoding='utf-8-sig').splitlines()
fig=plt.figure(figsize=(13.3,7.45),dpi=125,facecolor='white')
dark='#131415'
gray='#4c4f52'
blue='#195584'
orange='#a03f1f'
def caption(x,y,s,f=12,col=dark,b=False,ha='left'):
 fig.text(x,y,s,ha=ha,va='center',fontproperties=bold if b else regular,fontsize=f,color=col)
caption(.038,.932,'最低三层之外，AutoBot 的正负差额几乎抵消',23,b=True)
caption(.038,.867,'WOMD 各 5,858 窗。横轴为 S 相对带门直接修正 CG 的每窗改善（毫米）。往右表示 S 更准。两图横轴刻度不同。',12,gray)
for j,(name,first,lim,ticks) in enumerate([('AutoBot',140,(-21.7,31.2),[-20,-10,0,10,20,30]),('NDPNet',125,(-2.35,3.1),[-2,-1,0,1,2,3])]):
  x=[.038,.533][j]
  width=.425
  ax=fig.add_axes([x+.084,.227,width-.130,.485])
  rows=[]
  for row in L[first-1:first+9]:
    c=row.split('|')
    rows.append((int(c[2]),*map(float,re.findall(r'-?\d+\.\d+',c[10]))))
  a=np.array(rows)
  print(name,'data shape',a.shape,'expected 10 x 4, n',a[:,0].sum(),'expected 5858')
  caption(x,.793,name,16,b=True)
  caption(x,.741,'层',10,gray); caption(x+.070,.741,'窗数',10,gray,ha='right')
  caption(x+width+.007,.741,'点值',10,gray,ha='right')
  ax.set_xlim(*lim);ax.set_ylim(9.55,-.55)
  ax.set_yticks([]);ax.set_xticks(ticks)
  ax.tick_params(axis='x',length=3,labelsize=10,colors=gray,pad=4)
  for k in ['right','top','left']: ax.spines[k].set_visible(False)
  ax.spines['bottom'].set_color('#909090')
  for z in ticks: ax.axvline(z,color='#d9d9d9' if z else '#252525',lw=.7 if z else 1.25,zorder=0)
  for z in [2.5,6.5]:ax.axhline(z,color='#adb3b8',linestyle=(0,(4,3)),lw=.9)
  for i,(n,est,lo,hi) in enumerate(a):
    y=.227+.485*(9.55-i)/10.1
    caption(x,y,str(i+1),11)
    caption(x+.070,y,str(int(n)),11,gray,ha='right')
    color=blue if est>0 else orange
    ax.plot([lo,hi],[i,i],lw=1.9,c=color,solid_capstyle='butt')
    ax.scatter(est,i,s=41,c=color,zorder=4,edgecolor='white',linewidth=.6)
    caption(x+width+.007,y,f'{est:+.2f}',11,color,ha='right')
  vals=[np.average(r[:,1],weights=r[:,0]) for r in (a[:3],a[3:7],a[7:],a[3:])]
  print(name,'weighted splits',vals)
  caption(x,.140,'第 4–7 层 %+.3f     第 8–10 层 %+.3f     后七层 %+.3f'%tuple(vals[1:]),11,b=True)
caption(.038,.075,'点和线为各层点估计与原表配对 95% 区间。各模型分别按折划层，层号从低速到高速，同号层不保证是同一批窗。',10,gray)
caption(.038,.039,'虚线分组用于说明加权平均如何抵消。组均值来自表 B3-2、B3-3 的窗数和已舍入点值，无合并区间。',10,gray)
target=Path(__file__).with_name('WOMD_speed_layers_20261228.png')
with target.open('xb') as fh: fig.savefig(fh,format='png',facecolor='white',dpi=145)
print(target.name,hashlib.sha256(target.read_bytes()).hexdigest())