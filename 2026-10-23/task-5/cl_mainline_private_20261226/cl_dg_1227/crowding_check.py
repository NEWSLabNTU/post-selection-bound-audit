
"""Bounds and heterogeneity from published aggregates only (tables B3-2, B3-3, H; no per-window data)."""
import re,sys,math
import numpy as np
L=open(sys.argv[1],encoding='utf-8').read().splitlines()
N={'NDPNet':[474,519,499,540,531,575,614,663,624,819],'AutoBot':[539,543,544,570,562,576,611,578,591,744]}
R={'NDPNet':[322,331,322,313,332,322,328,325,326,326],'AutoBot':[500,492,504,488,497,498,507,488,501,497]}
txt='\n'.join(L)
for k in N:
    assert f"| {k} | {','.join(map(str,N[k]))} | {','.join(map(str,R[k]))} |" in txt
low=1963;n=5858;B={}
for k in N:
    rest=low-sum(N[k][:3]); a=sum(R[k][:3]); lo=a+max(0,rest+R[k][3]-N[k][3]); hi=a+min(rest,R[k][3]); B[k]=(lo,hi,sum(R[k]))
    print(f'{k} replaceable {sum(R[k])} low-speed count {lo}-{hi} share {100*lo/sum(R[k]):.2f}%-{100*hi/sum(R[k]):.2f}%')
# nesting: AutoBot replaceable not in NDPNet-size tiers = 1725 = its smallest-menu tier; menu = 14 x outsiders
assert 'other=1725 ter0=1725 both=1725 same_set=yes' in txt and sum(R['AutoBot'])-sum(R['NDPNet'])==1725
print('menu sizes AutoBot /14:',14/14,238/14,252/14,'NDPNet /31:',31/31)
a,b=B['AutoBot'],B['NDPNet']
print(f'neighbours over 31  ({b[2]} windows) low-speed {100*b[0]/b[2]:.1f}%-{100*b[1]/b[2]:.1f}%')
print(f'neighbours 15 to 31 ({a[2]-b[2]} windows) low-speed {100*(a[0]-b[1])/(a[2]-b[2]):.1f}%-{100*(a[1]-b[0])/(a[2]-b[2]):.1f}%')
print(f'neighbours up to 14 ({n-a[2]} windows) low-speed {100*(low-a[1])/(n-a[2]):.1f}%-{100*(low-a[0])/(n-a[2]):.1f}%')
print(f'all {100*low/n:.1f}%')
# heterogeneity over layers, S minus CG, se = band width/3.92, layers are disjoint windows
cur=None;T={}
for s in L:
    if s.strip() in('**NDPNet**','**AutoBot**'): cur=s.strip('* ')
    if re.match(r'\| v\d \|',s) and cur:
        c=s.split('|')[1:-1]; T.setdefault(cur,[]).append([float(x) for x in re.findall(r'-?\d+\.\d+',c[9])])
def chi_sf(q,df,m=2000000,rng=np.random.default_rng(1)): return float((rng.chisquare(df,m)>=q).mean())
for k in T:
    A=np.array(T[k]);d=A[:,0];se=(A[:,2]-A[:,1])/3.92;w=np.array(N[k],float)
    for nm,s in(('layers 4-10',slice(3,10)),('layers 1-3',slice(0,3))):
        x,e=d[s],se[s];m=(x/e**2).sum()/(1/e**2).sum();q=(((x-m)/e)**2).sum();print(f'{k} {nm} Q={q:.2f} df={len(x)-1} p={chi_sf(q,len(x)-1):.4f} bands clear of zero {int(((A[s,1]>0)|(A[s,2]<0)).sum())}')
    def g(s): p=w[s]/w[s].sum();return (p*d[s]).sum(),math.sqrt(((p*se[s])**2).sum())
    for nm,s in(('low3',slice(0,3)),('mid4',slice(3,7)),('top3',slice(7,10)),('other7',slice(3,10))):
        x,e=g(s);print(f'{k} {nm} {x:.3f} approx95 [{x-1.96*e:.3f}, {x+1.96*e:.3f}]')
    # best contiguous 2-way split chosen after seeing: reference by simulation under a flat mean
    x,e,p=d[3:],se[3:],w[3:]
    def best(x):
        z=0
        for c in range(1,7):
            u=(p[:c]*x[:c]).sum()/p[:c].sum();v=(p[c:]*x[c:]).sum()/p[c:].sum();s_=math.sqrt(((p[:c]*e[:c])**2).sum()/p[:c].sum()**2+((p[c:]*e[c:])**2).sum()/p[c:].sum()**2);z=max(z,abs(u-v)/s_)
        return z
    r=np.random.default_rng(2);z0=best(x);print(f'{k} best split z={z0:.2f} p after allowing for choice={np.mean([best(r.normal(0,1,7)*e)>=z0 for _ in range(20000)]):.4f}')
# imitation score: floor on recovery when S fires in a share m of windows with one length, V=0, weight 1 allowed
for m in(.3,.35,.45,.5,.75): print(f'fires {m:.2f}: imitation drop 90% guarantees recovery only >= {100*(1-math.sqrt(.1/m)):.0f}%; for 90% recovery need drop {100*(1-.01*m):.2f}%')
e=1/math.sqrt(20);f=lambda w:(abs(1-w*(1+e))+abs(1-w*(1-e))+2*w*e)/4
ws=np.linspace(0,2,200001);v=[f(w) for w in ws];i=int(np.argmin(v));print('hand case',1-2*(e*e)*4/4*1/1*1,'best w',ws[i],1/(1+e),'recovery',1-v[i]/.5,(1-e)/(1+e))
