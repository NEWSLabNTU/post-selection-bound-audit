
"""Published aggregates only (tables B, E, H of the 2026-12-26 delivery) plus two hand calculations."""
import re,sys,math
import numpy as np
txt=open(sys.argv[1],encoding='utf-8').read(); L=txt.splitlines()
num=lambda s:[float(x.replace(',','')) for x in re.findall(r'-?[\d,]+\.\d+|-?\d[\d,]*',s)]
H={}
for s in L:
    p=[x.strip() for x in s.split('|')]
    if len(p)>9 and p[1] in('NDPNet','AutoBot','Wayformer') and (p[2].startswith('三分') or p[2].startswith('与另两') or p[2].startswith('其余')): H[p[1],p[2]]=dict(n=num(p[3])[0],H=num(p[5]),W2=num(p[7]))
def menu(m,w):
    for s in L:
        p=[x.strip() for x in s.split('|')]
        if len(p)>9 and p[1]==m and p[2]==w and p[3].replace(',','').isdigit() and '[' in p[7]: return num(p[6])[0],num(p[7])[0]
hn,mn=menu('NDPNet','本格可替换窗');hw,mw=menu('Wayformer','本格可替换窗');ha,ma=menu('AutoBot','本格可替换窗')
N=31+mn/31; mc=14*(N-14); rest=(ma*4972-mc*3247)/1725
print(f'common 3,247 windows: mean objects {N:.2f}; mean menu 31 slots {mn:.1f}, 14 slots {mc:.1f} (same pool assumed); implied AutoBot menu on its other 1,725 windows {rest:.1f}, allowed 14 to 238')
hc=H['AutoBot','与另两格共同的窗']['H'][0]
print(f'common windows H: AutoBot {hc} NDPNet {hn} Wayformer {hw}; AutoBot menu is {100*(1-mc/mn):.0f}% smaller, H is {100*(hc/hn-1):.0f}% higher; Wayformer same count as NDPNet, H {100*(hw/hn-1):.0f}% higher')
print('largest and smallest menus give the same object count:',7409/31+31,3584/14+14,31/31+31,252/14+14)
E={}
for s in L:
    p=[x.strip() for x in s.split('|')]
    if len(p)>10 and p[1] in('NDPNet','AutoBot','Wayformer') and p[2]=='本格可替换窗' and '（0.' in p[3] and '（0.' in p[6]: E[p[1]]=[float(re.search(r'（([\d.]+)）',p[i]).group(1)) for i in(3,4,5,6)]
for k,m in(('NDPNet',mn),('AutoBot',ma),('Wayformer',mw)):
    f=E[k];b=math.log(1/f[3])/math.log(m/15)
    print(f'{k} shares of H at 1,3,7,15 random swaps {f}; power beyond 15: {b:.3f}; doubling the menu lifts H about {100*(2**b-1):.0f}%; 1.41 times lifts {100*((mn/mc)**b-1):.0f}%')
se=lambda v:(v[2]-v[1])/3.92
for k in('NDPNet','AutoBot','Wayformer'):
    a,b,c_=[H[k,f'三分第 {i} 层'] for i in(1,2,3)]
    d=c_['W2'][0]-a['W2'][0];s=math.hypot(se(c_['W2']),se(a['W2']))
    print(f"{k} H by menu tier {a['H'][0]} {b['H'][0]} {c_['H'][0]}; S minus N6 {a['W2'][0]} {b['W2'][0]} {c_['W2'][0]} top tier band {c_['W2'][1:]}; top minus bottom {d:.3f} approx95 [{d-1.96*s:.3f}, {d+1.96*s:.3f}]")
r=np.random.default_rng(1).chisquare(6,2000000)
for x in(1,1.1,1.25,1.6): print(f'AutoBot Q with errors x{x}: {19.127/x**2:.2f} p={(r>=19.127/x**2).mean():.4f}')
h,l=1+math.sqrt(.1),1-math.sqrt(.1)
def best(v): 
    ws=[1/x for x in v];return min(ws,key=lambda w:sum(abs(1-w*x) for x in v))
f=[h,h,l,l,l];w=[best(f[:i]+f[i+1:]) for i in range(5)];U=np.mean([abs(1-w[i]*f[i]) for i in range(5)])
bound=np.mean([abs(w[i])*math.sqrt(.1)+abs(1-w[i]) for i in range(5)])
print(f'five-fold case weights {[round(x,4) for x in w]} recovery {100*(1-U):.2f}% ; floor using each fold weight {100*(1-bound):.2f}%')
g=np.random.default_rng(3);z=g.standard_normal((400000,36));ww=g.standard_normal((400,36))
mis=[np.mean(np.sign(z[:20000]@v)!=np.sign(z[:20000,:29]@v[:29])) for v in ww]
print(f'side set by 36 columns, seen through 29: wrong side in {100*np.mean(mis):.1f}% of windows (400 weight draws, 5-95%: {100*np.quantile(mis,.05):.1f}-{100*np.quantile(mis,.95):.1f}%), columns taken as unrelated')
