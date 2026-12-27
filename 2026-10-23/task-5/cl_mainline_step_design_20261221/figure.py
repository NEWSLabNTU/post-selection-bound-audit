"""From T5: python -I -B -X utf8 cl_mainline_step_design_20261221/figure.py"""
from pathlib import Path
import io, runpy, contextlib,hashlib
import matplotlib as mpl
mpl.use('Agg')
import matplotlib.pyplot as plt
import numpy as np
root=Path(__file__).resolve().parent
assert hashlib.sha256((root/'design.py').read_bytes()).hexdigest()=='b7d1bca379239b157a7c474adf6f9e565233aa446ec7dd8acd79c1a396b0c60e'
with contextlib.redirect_stdout(io.StringIO()) as s:d=runpy.run_path(str(root/'design.py'))
assert s.getvalue().splitlines()==(root/'DESIGN.txt').read_text('utf8').splitlines()
print(mpl.__version__,np.__version__)
navy='#162f46';teal='#08776c';red='#b64515';grey='#466277';line='#d9e2e8'
plt.rcParams.update({'font.family':'Microsoft YaHei','font.size':10,'text.color':navy,'axes.labelcolor':grey,
'axes.spines.top':False,'axes.spines.right':False,'axes.edgecolor':'#b5c6cf','ytick.color':grey,'xtick.color':grey,'axes.unicode_minus':False})
fig,(a,b)=plt.subplots(1,2,figsize=(12.6,5.8),dpi=145)
fig.subplots_adjust(left=.065,right=.968,top=.72,bottom=.245,wspace=.22)
fig.text(.025,.907,'单点与整条曲线，能回答到哪一步？',fontsize=18,weight='bold')
fig.text(.026,.838,'固定原门、校准与方向。两图均为合成例子，只有左图的全步端点和追平目标来自 AutoBot nuPlan 06。',fontsize=11,color=grey)
x=np.linspace(0,1,4001)
for ax in [a,b]:
    ax.set_xlim(-.02,1.02);ax.set_xticks([0,.25,.5,.75,1],['0','0.25','0.5','0.75','1'])
    ax.set_xlabel('原 N6 步长的比例',labelpad=4)
    ax.tick_params(length=0,pad=6)
    ax.grid(axis='y',color=line,lw=.9);ax.set_axisbelow(True)
    ax.set_ylabel('相对校准的收益（mm）')
a.set_title('A    必要线升高，仍可能失去排除力',weight='bold',loc='left',pad=12,fontsize=12)
s,w=d['rows'][0][:2]
v=np.where(x<=.62,4*x/.62,w+(1-x)*(4-w)/.38)
n=np.minimum(x*s,(1-x)*s+x*w)
a.plot(x,n,color=teal,lw=2.5,ls='--',label='追平所需的必要线')
a.plot(x,v,color=red,lw=2.5,label='一条可行的合成收益曲线')
a.set_ylim(0,5.28);a.set_yticks([0,1,2,3,4,5])
for r,loc,txt in [(.5,(.03,4.23),'半步  3.226 < 3.294\n可排除追平'),(.62,(.678,4.22),'0.62 步  4.000 > 3.488\n单看此点未定')]:
    u=d['tent'](r,.62,4.,w);lim=d['need'](r,s,w)
    a.vlines(r,0,max(u,lim),color=grey,ls=':',lw=1.25)
    a.scatter([r,r],[lim,u],s=[46,40],c=[teal,red],edgecolors='white',linewidths=.85,zorder=6)
    a.annotate(txt,(r,u),xytext=loc,color=navy,fontsize=9.3,arrowprops=dict(arrowstyle='-',color=grey,lw=.9,shrinkB=6))
a.plot(1,w,marker='o',markersize=5,color=navy)
a.text(.98,1.11,'全步 1.587',ha='right',size=9,color=grey)
a.legend(loc='lower left',bbox_to_anchor=(-.02,-.394),frameon=False,ncol=2,handlelength=2,columnspacing=1.15,fontsize=9.4)
b.set_title('B    三个读数相同，区间内峰值可以不同',weight='bold',loc='left',pad=12,fontsize=12)
b.set_ylim(0,1.75);b.set_yticks([0,.5,1,1.25,1.5])
b.axhline(1.25,color=grey,linewidth=1.25,ls=':')
b.text(.995,1.295,'示例目标 1.25',size=9.3,color=grey,ha='right')
b.plot(x,np.minimum(6*x,2*(1-x)),lw=2.8,color=red,label='曲线甲，峰值 1.5')
b.plot(x,np.minimum(2*x,2*(1-x)),color=teal,lw=2.6,ls='--',label='曲线乙，峰值 1.0')
b.scatter([0,.5,1],[0,1,0],s=67,color=navy,edgecolors='white',lw=1.35,zorder=8,clip_on=False,label='已测点')
b.scatter([.25],[1.5],s=50,color=red,edgecolors='white',lw=1.15,zorder=8)
b.text(.285,1.51,'超过目标',color=red,size=10)
b.text(.547,1.02,'两条曲线重合',color=grey,size=9.7)
b.legend(loc='lower left',bbox_to_anchor=(-.028,-.394),frameon=False,ncol=3,handlelength=2,columnspacing=1.15,fontsize=9.4)
fig.text(.025,.025,'读图提示　左图追平目标为 6.588 mm。右图纵轴独立，折线由绝对误差构成，未使用任何新留出评分。',size=9.4,color=grey)
with (root/'design.png').open('xb') as f:fig.savefig(f,format='png',facecolor='white',dpi=135)
