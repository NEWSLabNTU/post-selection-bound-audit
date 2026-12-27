"""Figure and independent finite gain calculation. Synthetic only."""
from pathlib import Path
import hashlib
import numpy as np
import matplotlib as mpl
mpl.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.font_manager import FontProperties
root=Path(__file__).resolve().parent
print('numpy matplotlib',np.__version__,mpl.__version__)
def read(n,d):
    b=(root/'records'/(n+'.txt')).read_bytes()
    print('record',n,'expect',d,'observed',hashlib.sha256(b).hexdigest())
    assert hashlib.sha256(b).hexdigest()==d
    return b.decode('utf-8-sig').splitlines()
a=read('replay','be9b5e391de5b880e57b45c2eae54083f9616e24ac2c66fd52a8be7bb2c2ed28')
b=read('plateau','4e454ca390610756e6e71c7d5b28ee7822149cf43eaae5f8b7a7a84a00a76b0c')
f1=np.array([[float(s.split()[2][:-1]),float(s.split()[-1])] for s in a if 'training windows ' in s and 'slope' in s])
f2=np.array([[float(s.split()[7]),float(s.split()[10])] for s in b if s.startswith("n Z4 Z2")])
w0,eta,z=[float(z_) for s in b if 'E_hold_Z 1300 2 ' in s for z_ in s.split()[-3:]]
print('curve data original, plateau, w0 eta Z',f1,f2,w0,eta,z)
# conditional mean over W and T at held-out sites for straight path, target minus baseline
def loss(w,t):
    anchors=13*(np.hypot(300-100*w,.1)+np.hypot(-300-100*w,.1))
    return (anchors+np.hypot(.5*w,1+60*t)+.5*(abs(100-66*t)+abs(100-54*t))+200)/30
def held(t):return loss(w0,0)-loss(w0-t*eta,t)
t=np.linspace(0.,1.,1001)
gap=loss(w0,0)-loss(0,0)
print('direct fitted minus best for 651/649',gap,'slope',z,'straightened gains at t=.01,.05,.1,1',*[held(d) for d in [.01,.05,.1,1.]])
print('max absolute best-vs-best difference on 0:1 steps .001 expect 0',np.abs(loss(0,0)-loss(0,t)).max())
print('max violation of min of fit gap and straight tangent, expect ~0 or less',np.max(held(t)-np.minimum(t*z,gap)))
def fp(s):return FontProperties(fname=r'C:\Windows\Fonts\msyh.ttc',size=s)
ink='#132e44';blue='#086eac';red='#b14617';gray='#50677a';green='#007963'
mpl.rcParams.update({'font.family':'DejaVu Sans','font.size':10,'text.color':ink,'axes.labelcolor':ink,'xtick.color':gray,'ytick.color':gray})
fig,(L,R)=plt.subplots(1,2,figsize=(12.3,5.1),dpi=170)
fig.subplots_adjust(left=.085,right=.975,bottom=.226,top=.76,wspace=.29)
fig.text(.035,.915,'真实方向都为零，拆半估计却随误差形状改变',fontproperties=fp(17))
fig.text(.035,.845,'合成对照   /   四个版本完全一样，三路直接修正均可重配。两图均为总体期望或精确枚举。',fontproperties=fp(10.3),color=gray)
for ax in (L,R):
    ax.grid(axis='y',color='#dfe8ee',linewidth=.8)
    ax.set_axisbelow(True)
    ax.spines[['top','right','left']].set_visible(False)
    ax.spines['bottom'].set_color('#ccd7df')
    ax.tick_params(length=0,pad=6)
L.set_title('A    训练窗加倍后，偏差会消失吗？',fontproperties=fp(11.6),loc='left',pad=10)
x=np.arange(4)
for f,col in [(f1,blue),(f2,red)]:
    L.plot(x,f[:,1],color=col,marker='o',lw=2.3,ms=6)
L.set_xticks(x,['650','1,300','2,600','5,200'])
L.set_xlabel('每块完整训练窗数',fontproperties=fp(10),labelpad=7)
L.set_ylabel('拆半估计的期望（毫米 / 份）',fontproperties=fp(10),labelpad=7)
L.set_ylim(-.06,1.05);L.set_xlim(-.17,3.17)
L.axhline(0,lw=.9,ls=':',color=ink)
L.text(.04,.695,'平坦谷底例',color=red,fontproperties=fp(11))
L.text(.04,.107,'原脚本例',color=blue,fontproperties=fp(11))
for f,col in [(f2,red),(f1,blue)]:
    L.text(1.05,f[1,1]+.045,f'{f[1,1]:.3f}',color=col,fontsize=10.5)
R.set_title('B    平坦谷底例，训练窗数为 651 对 649',fontproperties=fp(11.6),loc='left',pad=10)
t=np.linspace(0.,.20,201)
R.plot(t,held(t),lw=2.6,color=blue)
R.plot(t,z*t,lw=1.4,color=blue,linestyle=':')
R.axhline(gap,lw=1.4,ls='--',color=red)
R.axhline(0,lw=2.5,color=green)
R.set_ylim(-.0038,.040);R.set_xlim(0,.20)
R.set_yticks([0,.01,.02,.03,.04])
R.set_xlabel('加入 S 的份数',fontproperties=fp(10),labelpad=7)
R.set_ylabel('相对各自起点的改善（毫米）',fontproperties=fp(10),labelpad=7)
R.text(.072,gap+.00135,'起点距最优仅 %.4f 毫米'%gap,color=red,fontproperties=fp(9.5))
R.text(.081,.018,'从学到的权重沿让位直线走',color=blue,fontproperties=fp(9.4))
R.text(.056,.002,'最优重配后再加 S，改善始终为零',color=green,fontproperties=fp(9.4))
R.annotate('斜率 %.3f'%z,xy=(.039,.039*z),xytext=(.069,.0361),fontproperties=fp(9.3),color=blue,arrowprops={'arrowstyle':'->','lw':.8,'color':blue})
fig.text(.035,.041,'左图用独立评价总体枚举配权误差。右图只画前 0.20 份，虚线表示起点可挽回的总额，点线表示学得路径的切线。',fontproperties=fp(9.3),color=gray)
name=root/'slope_limits.png'
with name.open("xb") as out:fig.savefig(out,format='png',facecolor='white',dpi=170)
print(name.name,hashlib.sha256(name.read_bytes()).hexdigest())