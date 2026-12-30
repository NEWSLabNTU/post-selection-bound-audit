from pathlib import Path
from hashlib import sha256
import numpy as np
import re
import matplotlib as mpl
mpl.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.font_manager import FontProperties
root=Path(__file__).parent
def read(p,h):
 b=p.read_bytes();print(p.name,'observed',sha256(b).hexdigest(),'expected',h)
 assert sha256(b).hexdigest()==h
 return b.decode('utf-8-sig').replace('\r\n','\n')
case=read(root/'records/endpoints.txt','8aa1d80044f39fbb71dede55f4cd30a285e09293a774caf8ed0475b5aabd819b')
def parse_block(s,stop):
 return np.fromstring(case.split(s,1)[1].split(stop,1)[0].replace('[',' ').replace(']',' ').replace(',',' '),sep=' ')
cells=parse_block('3x10\n','P3 cells observed').reshape(3,10).astype(int)
end=parse_block('constant-endpoint conditional means','middle conditional means')
middle=parse_block('middle conditional means','alpha, beta')
bars=parse_block('P3 [','P3 average')
v=float(case.split('Cramer V ')[1].split(' ')[0])
av=float(case.split('P3 average ')[1].split(' ')[0])
adj=float(case.split('P10 average ')[1].split()[0])
print('endpoints',end,'middle',middle,'sizes',cells.sum(1),'total',cells.sum(),'V',v,'bars',bars,av,adj,'matplotlib',mpl.__version__)
assert len(end)==len(middle)==10 and len(bars)==3 and adj==0
reg=FontProperties(fname=r'C:\Windows\Fonts\msyh.ttc');bold=FontProperties(fname=r'C:\Windows\Fonts\msyhbd.ttc')
mpl.rcParams.update({'font.size':11,'axes.spines.right':False,'axes.spines.top':False,'axes.spines.left':False,'axes.spines.bottom':False})
fig=plt.figure(figsize=(14.4,6.8),facecolor='white')
def txt(x,y,s,size=12,b=False,color='black',ha='left'):
 fig.text(x,y,s,fontsize=size,fontproperties=bold if b else reg,color=color,ha=ha)
txt(.038,.917,'粗分车速时三档都占优，细分后每层差值都能为零',21,True)
txt(.04,.854,f'合成反例  /  沿用 NDPNet 已报的 3,247 窗、十层和三个菜单档各自的均值与窗数。交叉格为构造值，V = {v:.3f}。',11.5)
txt(.04,.752,'A   每层的两端收益相同，中间档可以不同',14.5,True)
txt(.616,.752,'B   最挤档减最空档',14.5,True)
txt(.04,.698,'格内为 S 相对 N6 多改善的毫米数，正值有利于 S',10.8)
txt(.616,.698,'同一组合成窗，单位为毫米',10.8)
# The three rows are defined by menu counts, used here as crowding groups.
ax=fig.add_axes([.105,.393,.467,.235])
ax.set_xlim(-.5,9.5);ax.set_ylim(-.5,2.5);ax.axis('off')
vals=np.vstack([end,middle,end])
for k in range(10):
 ax.text(k,2.78,'v'+str(k),ha='center',va='center',fontsize=10.6)
for j,label in enumerate(['最空档','中间档','最挤档']):
 y=2-j
 ax.text(-.65,y,label,ha='right',va='center',fontproperties=bold if j!=1 else reg,fontsize=11.5,color='black' if j!=1 else '.36')
 for k in range(10):
    bg='.91' if j!=1 else 'white'
    ax.add_patch(mpl.patches.Rectangle((k-.5,y-.5),1,1,facecolor=bg,edgecolor='white',lw=1.8))
    ax.text(k,y,f'{vals[j,k]:.2f}'.replace('-','−'),ha='center',va='center',fontsize=10.5,color='black' if j!=1 else '.4')
txt(.04,.326,'两端窗数沿速度层分布不同',11.2,True)
ax=fig.add_axes([.105,.171,.467,.117])
for j,label in [(0,'最空档'),(2,'最挤档')]:
 y0=1-j/2;ax.text(-.65,y0,label,ha='right',va='center',fontproperties=reg,fontsize=10.4)
 for k in range(10):
    ax.text(k,y0,str(cells[j,k]),ha='center',va='center',fontsize=10.6)
ax.set_xlim(-.5,9.5);ax.set_ylim(-.5,1.5);ax.axis('off')
a=fig.add_axes([.681,.203,.276,.438]);a.set_xlim(-.04,1.68);a.set_ylim(-.6,4.7)
a.set_xticks([0,.5,1,1.5])
a.grid(axis='x',color='.89',lw=.8);a.set_axisbelow(True);a.tick_params(axis='both',length=0,pad=8)
a.set_yticks(range(5),['十层调整','三档调整','高速','中速','低速'],fontproperties=reg,fontsize=11)
a.axvline(0,color='.55',lw=.8);a.axhline(1.5,color='.8',lw=.9,linestyle='--')
for k,vv in enumerate([adj,av,*bars[::-1]]):
 if k:a.barh(k,vv,color='black' if k==1 else '.56',height=.49)
 else:a.scatter(0,0,s=56,lw=1.4,fc='white',ec='black',zorder=3,clip_on=False)
 a.text(vv+.05,k,f'{vv:.3f}',va='center',ha='left',fontsize=11.1)
txt(.04,.08,'三档用 0.5 和 5 m/s 分界。十层沿用原外折分组。调整按各层共同窗数加权，十个细层内，最挤和最空的增量相同。',10.6,color='.22')
txt(.04,.032,'该例只检验汇总均值与计数能否区分两种解释。图中没有重建真实交叉分布或置信区间。',10.6,color='.22')
target=root/'equal_budget_speed.png'
with target.open('xb') as f:fig.savefig(f,dpi=135)
print('output',sha256(target.read_bytes()).hexdigest())
print('RESULT: PASS')