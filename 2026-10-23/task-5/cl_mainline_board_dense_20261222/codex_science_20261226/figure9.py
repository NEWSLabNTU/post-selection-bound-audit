"""Plot only existing aggregate comparisons. Windows default Microsoft YaHei font."""
from pathlib import Path
import hashlib, re, sys
import matplotlib as mpl
mpl.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.font_manager import FontProperties
from matplotlib.lines import Line2D
p=Path(__file__).resolve().parent
r=p/'RESULTS.txt'
b=r.read_bytes()
assert hashlib.sha256(b).hexdigest()=='3e0bbd26344f3f5fb25726b514716d5568d66944482f76a30af5d04ec153530f'
results=b.decode('utf-8').splitlines()
t=p.parents[1]/'cl1329_keyan11/b2_1226/deliv/B2_BATCH2_K115_FSTAT_ITEM4A_20261226.md'
raw=t.read_bytes()
assert hashlib.sha256(raw).hexdigest()=='c1ca19d83f10a998501216f0e7c2e99411f741dcef995a60ff2675c4c3e348a9'
tbl=raw.decode('utf-8-sig').splitlines()
ft=FontProperties(fname='C:/Windows/Fonts/msyh.ttc')
plt.rcParams.update({'font.family':'DejaVu Sans','axes.unicode_minus':True,'font.size':10,'text.color':'#1b3243','xtick.color':'#445560','ytick.color':'#1b3243'})
fig=plt.figure(figsize=(12.2,5.3),facecolor='white')
l=fig.add_axes([.139,.254,.365,.454])
a=fig.add_axes([.567,.254,.394,.454])
for ax in (l,a):
    ax.set_ylim(-.55,2.55)
    ax.set_yticks([])
    ax.tick_params(length=0,pad=6)
    ax.spines[:].set_visible(False)
    ax.grid(axis='x',color='#e3eaef',linewidth=.8)
    ax.set_axisbelow(True)
    for y in (.5,1.5):ax.axhline(y,color='#e3eaef',lw=.8)
l.set_xlim(0,107)
l.set_xticks([0,25,50,75,100])
a.set_xlim(-2.21,7.25)
a.set_xticks([-2,0,2,4,6])
a.axvline(0,color='#506174',lw=1.1)
c=['#516887','#ce611f','#08796e']
for k,(m,n) in enumerate([('NDPNet',3247),('AutoBot',4972),('Wayformer',3247)]):
    row=next(x for x in results if x.startswith(m+' H='))
    xs=[float(row.split(key+'=')[1].split('%')[0]) for key in ['U7/H','M/H','P/H']]
    y=2-k
    l.text(-4,y+.089,m,va="center",ha='right',weight='bold',fontsize=11.4)
    l.text(-4,y-.15,f'n = {n:,}',va="center",ha='right',color='#576c7b',fontsize=9.5)
    l.plot(xs,[y]*3,lw=1.3,color='#b3c2cf')
    for j,x in enumerate(xs):
        l.plot(x,y,marker=['o','s','D'][j],ms=7.6,markeredgecolor='white',color=c[j])
        l.text(x,y+.134,f'{x:.1f}',ha='center',va='bottom',color=c[j],weight='bold',fontsize=9.7)
    for j,idx in enumerate([67+18*k,70+18*k]):
        col=tbl[idx-1].strip('|').split('|')[4].split('；')[0]
        x,lo,hi=map(float,re.findall(r'-?\d+\.\d+',col))
        y0=y+.201-j*.402
        tint=c[0 if j==0 else 2]
        a.errorbar(x,y0,xerr=[[x-lo],[hi-x]],capsize=3,fmt=('o' if not j else 'D'),color=tint,ms=6.3,lw=1.6,markeredgewidth=1.25)
        a.text(hi+.15,y0,f'{x:.2f}',va='center',color=tint,fontsize=9.4)
fig.text(.034,.909,'同样保留七个替换，几何筛选留下更多事后空间',fontproperties=ft,fontsize=17)
fig.text(.034,.804,'A    子菜单事后上界占全菜单的比例（%）',fontproperties=ft,fontsize=12.3)
fig.text(.563,.804,'B    决策时 S 相对两种修正多改善多少（mm）',fontproperties=ft,fontsize=12.3)
def lg(x,y,j,t):
    fig.add_artist(Line2D([x],[y],marker=['o','s','D'][j],markersize=6.3,color=c[j],transform=fig.transFigure))
    fig.text(x+.011,y,t,va='center',fontproperties=ft,fontsize=10.3)
lg(.047,.752,0,'均匀随机七个')
lg(.19,.752,1,'仅最大位移一步')
lg(.348,.752,2,'几何代表七个')
lg(.58,.752,0,'S − N6')
lg(.696,.752,2,'S − CG')
fig.text(.035,.119,'WOMD 各模型自己的可替换窗，三次拟合等权。左图以原生输出为起点，都允许不动，点值无新增区间。',fontproperties=ft,fontsize=10.3,color='#415562')
fig.text(.035,.059,'右图以校准输出为共同起点，横线为原有场景配对 95% 区间。两图分母含义不同。几何筛选需要先取得全部候选输出。',fontproperties=ft,fontsize=10.3,color='#415562')
print('Python',sys.version.split()[0],'Matplotlib',mpl.__version__)
with (p/'seven.png').open('xb') as f:fig.savefig(f,format='png',dpi=152)
