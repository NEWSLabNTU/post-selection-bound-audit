"""Exact empirical ceilings from released aggregates with the same hierarchy of weights.
No assumption about independence, asymptotic normality, or retraining."""
import json,hashlib,math,itertools
from pathlib import Path
from collections import Counter
root=Path(__file__).resolve().parents[1]
def read(path):
    b=(root/path).read_bytes()
    print('IN',path,hashlib.sha256(b).hexdigest())
    return json.loads(b.decode('utf-8-sig').splitlines()[0] if path.endswith('.txt') else b)
def show(k,*a):
    print(k,*[f'{v:.10f}' for v in a])
def near(x,y):
    assert abs(x-y)<1e-8,(x,y)
def cap(mean,v,n,ks):
    # sup -E[d 1(group selected)] over all groups of eligible sizes
    return max(math.sqrt((k/n)*(1-k/n)*v)-(k/n)*mean for k in ks)
u=read('cl999_heldout_protected_build_prep/exec_glue/cl999h/summaries/registered/contrasts_theta.json.indexed')
q=read('cl131_post_seed2_tools/phase_b/ssh_log/10200_10.4.42.241/stdout.txt')['supplement']
assert len(u['bundles'])==1
cc=list(Counter(city for city,_ in u['bundles'][0]['signature']).values())
n=sum(cc)
assert n==243 and min(cc)==19
possible={sum(c) for k in range(len(cc)+1) for c in itertools.combinations(cc,k)}
print('n, strata count, smallest, number of possible sizes',n,len(cc),min(cc),len(possible))
dat=[]
for i,j in enumerate(['20261006','20261007','20261008','average']):
    t=u['tables']['S-N6'][j]
    assert t['day']['index_sha256']==u['bundles'][0]['sha256'] and t['day']['n_days']==n
    w=t['point']
    if i<3:
        g=q['gain21_tables']['gain_appendix_mm'][i]
        assert g[:3]==['Q6',[int(j)],'mm']
        pos=g[5]+g[6]
        neg=g[7]+g[8]
        near(pos-neg,w)
        near(q['contribution_mm'][j]['D_A']+q['contribution_mm'][j]['off_signed'],w)
    else:
        pos,neg=[sum(d[k] for d in dat)/3 for k in [1,2]]
        near(pos-neg,w)
    # global day population variance = (n-1) * component for identity clusters
    v=(n-1)*t['cluster']['components'][2]
    f=n*t['day']['se']**2
    max_between=v-f*(1-1/min(cc))
    assert max_between>=0
    capday=cap(w,v,n,range(n+1))
    capcity=cap(w,max_between,n,possible)
    sday=(math.sqrt(w*w+v)-w)/2
    scity=(math.sqrt(w*w+max_between)-w)/2
    assert 0<=capday<=sday+1.e-10 and 0<=capcity<=scity+1.e-10
    dat.append((w,pos,neg,v,max_between,capday,capcity,sday,scity))
    show(j+' W P Nminus v-day vmax-stratum Uday(discrete) Ustrat(discrete) Uday(simple) Ustrat(simple)',*dat[-1])
    if i<3:
        show(j+' min within day lost mm / fraction, same using simple',neg-capday,1-capday/neg,neg-sday,1-sday/neg)
w,pos,neg,v,max_between,capday,capcity,sday,scity=dat[-1]
for k in [5,6,7,8]:
    for which,ceiling in [('perseed',sum(v[k] for v in dat[:3])/3),('shared',dat[-1][k])]:
        show(str(k)+' '+which+' max rescue over fixed S, min amount lost, min fraction lost, max total over N6',ceiling,neg-ceiling,1-ceiling/neg,w+ceiling)
# Validate continuous and finite-size algebra on synthetic hierarchies, independent of above inputs.
import numpy as np
gen=np.random.default_rng(832)
for _ in range(500):
    x=gen.normal(size=(n,3))*gen.uniform(0,30)+gen.uniform(-5,8,size=(1,3))
    for a in [*x.T,x.mean(axis=1)]:
        blocks=np.split(a,np.cumsum(cc)[:-1])
        mu=np.mean(a)
        variance=np.var(a)
        c3=np.sum(((a-mu)/n)**2)*n/(n-1)
        near(variance,c3*(n-1))
        f0=sum(len(y)*np.var(y,ddof=1)/n for y in blocks)
        vb=sum(len(y)*(np.mean(y)-mu)**2/n for y in blocks)
        vm=variance-f0*(1-1/min(cc))
        assert vb<=vm+1.e-9
        actual0=sum(len(y)*max(0,-np.mean(y))/n for y in blocks)
        actual1=np.maximum(-a,0).mean()
        assert actual0<=cap(mu,vm,n,possible)+1.e-9
        assert actual1<=cap(mu,variance,n,range(n+1))+1.e-9
print('OK 2000 independent algebra checks, synthetic only')
