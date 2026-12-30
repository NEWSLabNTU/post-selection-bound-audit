
import re,hashlib,glob,sys
import numpy as np
from math import comb
from itertools import product
T=glob.glob('/mnt/user-data/folders/*task-5')[0]+'/'
B2=T+'cl1329_keyan11/b2_1226/deliv/B2_BATCH2_K115_FSTAT_ITEM4A_20261226.md'
B3=T+'cl1329_keyan11/b2_1226/deliv3/B3_ITEM4B_SPEED_LAYERS_R2_20261226.md'
for p,s in((B2,'c1ca19d83f10a998'),(B3,'bab991fbcba31506')):
    d=hashlib.sha256(open(p,'rb').read()).hexdigest(); print('INPUT',p.split('/')[-1],d); assert d.startswith(s)
b2=open(B2,encoding='utf8').read(); b3=open(B3,encoding='utf8').read()
num=lambda c:float(re.match(r'\s*(-?[\d.]+)',c.replace(',','')).group(1))
def band(c): 
    a=re.search(r'\[(-?[\d.]+), (-?[\d.]+)\]',c); return float(a[1]),float(a[2])
sec=lambda t,a,b:t[t.index(a):t.index(b,t.index(a)+5)]
M=['NDPNet','AutoBot','Wayformer']
tB=sec(b2,'### 表 B','### 表 C'); tE=sec(b2,'### 表 E','### 表 F'); tH=b2[b2.index('### 表 H'):]
def rows(t,m): return [r.split('|')[1:-1] for r in t.splitlines() if r.startswith('| '+m+' |')]
print('\n[1] same number of draws, in mm and as a share of the native error E (own replaceable windows, ratio of means)')
E={};H={};Hm={}
for m in M:
    r=rows(tB,m)[1]; E[m]=num(r[3]); H[m]=num(r[5]); e=rows(tE,m)[1]; Hm[m]=[num(x) for x in e[2:6]]
    print(f'{m:10s} windows {r[2].strip():>6s} E {E[m]:8.3f}  mm m=1,3,7,15,full',*[f'{x:7.3f}' for x in Hm[m]+[H[m]]],' share',*[f'{x/E[m]:.4f}' for x in Hm[m]+[H[m]]])
for k,n in enumerate(['1','3','7','15','full']):
    v=[(Hm[m]+[H[m]])[k] for m in M]; s=[x/E[m] for x,m in zip(v,M)]
    print(f'  m={n:4s} max/min in mm {max(v)/min(v):.3f}   max/min as share {max(s)/min(s):.3f}')
print('\n[1b] AutoBot on the 3,247 common windows: E not printed anywhere in B2; which E would keep the order')
hc=90.482; lo15=40.314595
for m in ('NDPNet','Wayformer'):
    need=hc/(H[m]/E[m]); rest=(4972*E['AutoBot']-3247*need)/1725
    print(f'  full-menu share above {m} needs E_common < {need:.1f}, i.e. the 1,725 other windows average > {rest:.1f} mm')
out=(5858*246.494-3247*229.239)/(5858-3247); outw=(5858*270.185-3247*251.879)/(5858-3247)
print(f'  same-window hint: outside/inside common, E ratio NDPNet {out/229.239:.3f}, Wayformer {outw/251.879:.3f}')
for q in (1.0,out/229.239,outw/251.879,1.3):
    c=4972*E['AutoBot']/(3247+1725*q); print(f'  if AutoBot other/common E ratio = {q:.3f}: E_common {c:.1f}, full share {hc/c:.4f}')
print('\n[2] doubling the menu, NDPNet: H_m is concave in m')
h15,h=34.832,65.743
print('  smallest possible value at half the menu of 930 (chord)',round(h15+(h-h15)*(465-15)/(930-15),3),'largest last-doubling gain %',round(100*(h/(h15+(h-h15)*(450/915))-1),1))
for m in M:
    n={'NDPNet':922.8,'Wayformer':922.8,'AutoBot':471.5}[m]; d=np.log2(n/15); print(f'  {m}: mean gain per doubling between 15 and the mean menu {(H[m]-Hm[m][3])/d:.2f} mm = {100*(H[m]-Hm[m][3])/d/H[m]:.1f}% of H; steps 1-3,3-7,7-15 per doubling', *[f"{(Hm[m][i+1]-Hm[m][i])/np.log2([3,7/3,15/7][i]):.2f}" for i in range(3)])
print('\n[3] S minus N6 by the ten speed layers, per replaceable window')
c=[r.split('|')[1:-1] for r in sec(b3,'### 表 B3-2','### 表 B3-3').splitlines() if r.startswith('| NDPNet |') or r.startswith('| AutoBot |')]
nw={r[0].strip():[int(x) for x in r[1].split(',')] for r in c[:2]}; ne={r[0].strip():[int(x) for x in r[2].split(',')] for r in c[:2]}
b33=sec(b3,'### 表 B3-3','### 表 B3-4'); parts={'NDPNet':b33[:b33.index('**AutoBot**')],'AutoBot':b33[b33.index('**AutoBot**'):]}
mu={}
for m in parts:
    r=[x.split('|')[1:-1] for x in parts[m].splitlines() if re.match(r'\| v\d ',x)]; w=np.array([num(x[1]) for x in r]); assert list(w)==nw[m]
    d=np.array([num(x[8])-num(x[6]) for x in r]); mu[m]=d*w/np.array(ne[m]); 
    n=np.array(ne[m]); 
    print(m,'layers',np.round(mu[m],2),' mean',round((mu[m]*n).sum()/n.sum(),3))
    print('   lowest three',round((mu[m]*n)[:3].sum()/n[:3].sum(),3),' v3-v6',round((mu[m]*n)[3:7].sum()/n[3:7].sum(),3),' v3-v5',round((mu[m]*n)[3:6].sum()/n[3:6].sum(),3),' v7-v9',round((mu[m]*n)[7:].sum()/n[7:].sum(),3),' other seven',round((mu[m]*n)[3:].sum()/n[3:].sum(),3))
print('\n[3b] what speed mix alone could give for largest minus smallest tier, no interaction, margins fixed (greedy = LP optimum for two disjoint fills)')
tiers={'NDPNet':(1133,1043,.830),'AutoBot':(1725,1647,3.915)}
def fill(mu,n,k,best):
    o=np.argsort(-mu if best else mu); t=0;left=k
    for i in o:
        u=min(left,n[i]); t+=u*mu[i]; left-=u
    return t/k
for m,(a,b,obs) in tiers.items():
    n=np.array(ne[m]); print(f'  {m}: observed {obs}; speed mix alone could reach {fill(mu[m],n,b,True)-fill(mu[m],n,a,False):.2f} at the extreme')
    lo=(mu[m]*n)[:3].sum()/n[:3].sum(); hi=(mu[m]*n)[3:].sum()/n[3:].sum()
    print('     moving 10 points of windows from the other seven layers into the lowest three changes the mean by',round(.1*(lo-hi),3),'mm; share needed to give the observed gap (points)',round(100*obs/(lo-hi),0))
    print('     moving 10 points from v3-v6 to v7-v9 changes it by',round(.1*((mu[m]*n)[7:].sum()/n[7:].sum()-(mu[m]*n)[3:7].sum()/n[3:7].sum()),3))
print("  Codex's three speed means in the counter-example: 1.395, -4.881, 4.297; published groups for NDPNet are above")
print('\n[4] three models together: largest minus smallest tier, half band as 1.96 SE')
g={'NDPNet':((.831,-.297,1.941),(1.661,.175,3.097)),'AutoBot':((-.271,-4.360,3.850),(3.644,.215,7.201)),'Wayformer':((1.414,-.260,3.211),(3.576,1.433,5.716))}
d=[];se=[]
for m in M:
    a,b=g[m]; s=np.hypot((a[2]-a[1]),(b[2]-b[1]))/3.92; d.append(b[0]-a[0]); se.append(s); print(' ',m,round(b[0]-a[0],3),'SE',round(s,3),'z',round((b[0]-a[0])/s,2))
d=np.array(d);se=np.array(se); w=np.ones(3)/3
for wt,name in ((np.ones(3)/3,'equal weights'),((1/se)/(1/se).sum(),'weights 1/SE'),((1/se**2)/(1/se**2).sum(),'weights 1/SE^2')):
    for r in (0,.3,.6):
        C=np.outer(se,se)*(r+(1-r)*np.eye(3)); s=np.sqrt(wt@C@wt); e=wt@d; print(f'  {name:14s} corr {r}: {e:.2f} [{e-1.96*s:.2f}, {e+1.96*s:.2f}] z {e/s:.2f}')
print('\n[5] Codex count ranges rebuilt from B3-2 margins')
nf=(977+max(0,350+328-614),977+min(350,328)); ns=(975+max(0,471+313-540),975+min(471,313)); print('  NDPNet replaceable: fast',nf,'slow',ns,'middle',(3247-nf[1]-ns[1],3247-nf[0]-ns[0]))
w=nw['AutoBot'];e=ne['AutoBot']; f7=2456-sum(w[7:]); s3=1963-sum(w[:3]); print('  AutoBot fast',(sum(e[7:])+max(0,f7+e[6]-w[6]),sum(e[7:])+min(f7,e[6])),'v5/v6 split check',f7,w[6],' slow',(sum(e[:3])+max(0,s3+e[3]-w[3]),sum(e[:3])+min(s3,e[3])))
print('  AutoBot lower bound at 15 draws',(4972*55.7275-1725*84.7395)/3247)
print('  arccos',np.arccos(np.sqrt(29/36))/np.pi)
