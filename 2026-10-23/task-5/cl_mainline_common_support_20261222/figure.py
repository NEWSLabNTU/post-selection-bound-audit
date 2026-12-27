"""Plot of logical intervals and synthetic cases. Read three checked text summaries only."""
import hashlib
from pathlib import Path
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.font_manager import FontProperties
here=Path(__file__).resolve().parent
def read(f,h):
    b=(here/f).read_bytes()
    assert hashlib.sha256(b).hexdigest()==h
    return b.decode('utf8').splitlines()
pr=read('PROOF.txt','5bb3e1529fb02b47a9d6e8618bbe05620d86437578fbc09d7f4624390cfd9a07')
sl=read('SLICE.txt','045643ede40ec8cc509f346c4cadb3b0ade1573ac6ec06baf570692d315ecc7a')
fi=read('FIXED.txt','dff4b63e8fe55b6f035dc34a63e01c2d5f3be270710e674e5d51b9ad10e63dc1')
p,c,k,j0,da,d,half=map(float,pr[3].split()[2:9])
g,m,lo,hi=map(float,fi[1].split()[-4:])
a,b=[float(sl[n-1].split()[-4]) for n in (17,18)]
font=FontProperties(fname='C:/Windows/Fonts/msyh.ttc')
bold=FontProperties(fname='C:/Windows/Fonts/msyhbd.ttc')
ink='#152E46';sub='#445B70';light='#DDE5EC';col='#096F69';red='#AC432B';vio='#735192'
fig=plt.figure(figsize=(12,6.8),facecolor='white')
def title(x,y,s,sz=11,color=ink,heavy=False):
    fig.text(x,y,s,fontproperties=bold if heavy else font,fontsize=sz,color=color)
title(.048,.915,'07 共同出手窗的两类差额，在哪一点相等？',19,heavy=True)
title(.049,.859,'AutoBot  /  nuPlan      横轴为 S 单独出手的净贡献（mm），沿用全体日权。后两行和下图取合成配置。',11,sub)
t=fig.add_axes([.202,.626,.736,.19])
ax=fig.add_axes([.202,.167,.736,.414])
for u in (t,ax):
    u.set_xlim(-5.5,7.8)
    for e in ('right','top','left'):u.spines[e].set_visible(False)
    u.tick_params(length=0,pad=8,colors=sub)
    u.set_xticks([-5,-4,-3,-2,-1,0,1,2,3,4,5,6,7])
    u.grid(axis='x',color='#EDF0F3',lw=.8,zorder=0)
t.spines['bottom'].set_visible(False)
t.set_ylim(0,3)
t.tick_params(labelbottom=False)
t.set_yticks([])
for y,l,r,s,cc in [(2.45,-c,p,'已知金额外界',sub),(1.5,lo,hi,'固定两项合成总量',vio),(.55,a,b,'再固定原例逐位置条件',col)]:
    t.text(-5.82,y,s,fontproperties=font,color=ink,size=11,ha='right',va='center',clip_on=False)
    t.plot([l,r],[y,y],color=cc,lw=6,solid_capstyle='round')
    t.text((r+l)/2,y,'  % .4f   至   % .4f  '%(l,r),fontproperties=bold,size=10,color=cc,ha='center',va='center',bbox=dict(facecolor='white',edgecolor='none',pad=1))
ax.spines['bottom'].set_color(light)
ax.set_ylim(0,7.5)
ax.set_yticks([0,2,4,6])
ax.grid(axis='y',color=light,lw=.8)
ax.axvspan(a,b,color='#EDFAF6',zorder=-2)
ax.text(-6.03,6.84,'差额（mm）',fontproperties=font,ha='right',color=sub,size=10)
for x,cc in ((half,sub),(k,vio),(da,sub)):
    ax.axvline(x,linestyle=(0,(3,3)),lw=1.1,color=cc)
def i(x):return p-(g+x)/2
def j(x):return c-(g-x)/2
for f,cc,s,y in [(i,col,'i   胜过两者',6.2),(j,red,'j   劣于两者',4.75)]:
    ax.plot([lo,hi],[f(lo),f(hi)],color=cc,lw=2.6)
    ax.scatter([lo,hi],[f(lo),f(hi)],color=cc,s=29,zorder=4,clip_on=False)
    ax.text(-6.03,y,s,fontproperties=bold,color=cc,size=11,ha='right',va='top')
ax.scatter([k],[i(k)],s=80,edgecolor='white',color=vio,zorder=6)
for x,y,s,cc,hs in [(half-.1,6.78,'净贡献过半线  1.536',sub,'right'),(da+.1,6.78,'净贡献归零线  3.808',sub,'left'),(k,5.65,'i = j   分界  2.313',vio,'center')]:
    ax.text(x,y,s,ha=hs,fontproperties=bold if cc==vio else font,color=cc,size=10,bbox=dict(facecolor='white',alpha=.92,edgecolor='none',pad=2))
ax.text(k,.4,'原例固定条件',ha='center',size=10,fontproperties=font,color=col)
ax.text(lo+.06,.37,'j = 0',color=red,size=10,ha='left')
title(.05,.049,'绿色底纹标出原合成例中只改变 S 收益的可行区间。两线交点的 i 和 j 均为 3.395 mm。各段均不表示置信区间。',10,sub)
fig.savefig(here/'boundaries.png',dpi=144)
