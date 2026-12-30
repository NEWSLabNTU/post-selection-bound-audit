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
 return b.decode('utf-8-sig')
doc=read(Path(r'cl1329_keyan11\b2_1226\deliv\B2_BATCH2_K115_FSTAT_ITEM4A_20261226.md'),'c1ca19d83f10a998501216f0e7c2e99411f741dcef995a60ff2675c4c3e348a9').splitlines()
case=read(root/'records/layer_example.txt','f1442ecbb56153483c549015c51c770d8806d484265abf86a54df5e442d549f6')
def num(i,j):
 return float(doc[i-1].strip('|').split('|')[j].split()[0].replace(',',''))
E=np.array([num(k,3) for k in [114,116,118]])
H=np.array([num(k,5) for k in [114,116,118]])
h15=np.array([num(k,5) for k in [144,146,148]])
R15=100*h15/E;R=100*H/E
section=case.split('coarse-cell W2 ')[1].split(' post-standardization')[0]
vals=np.fromstring(section.replace('[',' ').replace(']',' '),sep=' ').reshape(3,3)
effect=vals[-1]-vals[0]; std=float(case.split('post-standardization delta high-minus-low ')[1].split()[0])
print('native ratio at 15 and full',R15,R,'synthetic delta',effect,std,'mpl',mpl.__version__)
reg=FontProperties(fname=r'C:\Windows\Fonts\msyh.ttc');bold=FontProperties(fname=r'C:\Windows\Fonts\msyhbd.ttc')
mpl.rcParams.update({'font.size':11,'axes.spines.right':False,'axes.spines.top':False,'axes.spines.left':False,'axes.spines.bottom':False})
fig=plt.figure(figsize=(14,6.6),facecolor='white')
def line(x,y,s,size=12,b=False,color='black'):
 fig.text(x,y,s,fontsize=size,fontproperties=bold if b else reg,color=color)
line(.038,.918,'固定抽取次数后，原生误差和速度分层怎样影响判断？',21,True)
line(.039,.815,'A   抽 15 条时占比接近，完整菜单时差距变大',14,True)
line(.542,.815,'B   三档内都占优，十层内仍可能全部持平',14,True)
line(.039,.754,'已交 WOMD 汇总，各自可替换窗，事后改善占原生误差的比例',10.7)
line(.542,.754,'合成反例，最挤档减最空档的 S−N6 差值（毫米）',10.7)
a=fig.add_axes([.129,.302,.331,.373]);a.set_xlim(0,36);a.set_ylim(-.60,2.68)
a.grid(axis='x',color='.89',lw=.8);a.set_xticks([0,10,20,30],['0','10%','20%','30%'])
a.set_yticks([2,1,0],['NDPNet','AutoBot','Wayformer']);a.tick_params(axis='both',length=0,pad=7)
for idx,y in enumerate([2,1,0]):
 s,t=R15[idx],R[idx]
 a.plot([s,t],[y,y],lw=1.7,c='.4')
 a.scatter([s],[y],c='black',s=60,zorder=3)
 a.scatter([t],[y],fc='white',ec='black',s=60,zorder=3,lw=1.8)
 a.text(s-.88,y,f'{s:.2f}%',ha='right',va='center',fontsize=10.7)
 a.text(t+.88,y,f'{t:.2f}%',va='center',fontsize=10.7)
line(.076,.193,'●  至多随机抽 15 条后择优        ○  完整菜单择优',11)
line(.04,.113,'AutoBot 用 4,972 窗，另两格各用 3,247 窗。',10.5)
line(.04,.056,'各点为均值之比，尚无三格共同窗的配对差区间。',10.5,color='.25')
a=fig.add_axes([.584,.302,.37,.373]); a.set_xlim(-.58,4.62);a.set_ylim(0,1.99);a.grid(axis='y',lw=.8,color='.89')
a.set_axisbelow(True);a.tick_params(axis='both',length=0,pad=7)
a.set_yticks([0,.5,1,1.5,2])
a.set_xticks(range(5),['低速','中速','高速','三档调整','十层调整'],fontproperties=reg)
a.axhline(0,color='.3',lw=.8);a.axvline(2.51,color='.8',ls='--',lw=1)
for i,u in enumerate(np.r_[effect,std,0.]):
 if i!=4:a.bar(i,u,color='.53' if i<3 else '.08',width=.53)
 else:a.scatter([i],[u],s=62,marker='o',fc='white',ec='black',zorder=4,clip_on=False,lw=1.6)
 a.text(i,u+.075,f'{u:.3f}',ha='center',fontsize=11.2)
line(.565,.193,'三档的速度分界为 0.5 和 5 m/s。灰柱是各档内差值。',10.5)
line(.543,.113,'构造保留 NDPNet 已报的十层均值和三个菜单档均值。',10.5)
line(.543,.056,'交叉窗数为合成，不能据此推测真实调整结果。',10.5,color='.25')
target=root/'fixed_search_speed.png'
with target.open('xb') as f:fig.savefig(f,dpi=135)
print('output',sha256(target.read_bytes()).hexdigest())
print('RESULT: PASS')