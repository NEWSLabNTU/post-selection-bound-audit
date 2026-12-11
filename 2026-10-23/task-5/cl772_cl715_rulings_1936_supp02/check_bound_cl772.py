"""CL772 reviewer check: a rigorous range for the two ends of a stat_inference f102a34b band (theta_hat +- q*se, B=1)
when every day value may move by at most beta_d. Synthetic data only, no stored result is read.
Test 1: one heavy day (beta 0.5-6) among small ones; 25 perturbations within +-beta per trial; recomputed ends must fall in range.
Test 2: homogeneous beta ~0.003: ratio of the largest possible end movement to b.
usage: python3 -B check_bound_cl772.py <path to stat_inference.py>"""
import sys, math, numpy as np
import importlib.util, hashlib
p=sys.argv[1]
print('stat_inference sha256', hashlib.sha256(open(p,'rb').read()).hexdigest())
spec=importlib.util.spec_from_file_location('si',p); SI=importlib.util.module_from_spec(spec); sys.modules['si']=SI; spec.loader.exec_module(SI)
rng=np.random.default_rng(2)
cities=list(SI.EXPECTED_CITIES)
K=math.ceil(SI.BONFERRONI_TAIL_QUANTILE*10000)-1
def rows_of(y,city): return [{'city':city[i],'vehicle_day':'d%02d'%i,'B':1.0,'D':float(y[i])} for i in range(len(y))]
def bounds(y,beta,city):
    e=SI.analyze_effect(rows_of(y,city),expected_cities=cities)
    groups={}
    for i in sorted(range(len(y)),key=lambda i:(SI.utf8_key(city[i]),SI.utf8_key('d%02d'%i))): groups.setdefault(city[i],[]).append(i)
    N=len(y); sizes={c:len(v) for c,v in groups.items()}; w={c:sizes[c]/N for c in groups}
    Bth=sum(w[c]*np.mean(beta[groups[c]]) for c in groups)
    S=math.sqrt(sum(w[c]**2*np.sum(beta[groups[c]]**2)/(sizes[c]*(sizes[c]-1)) for c in groups))
    bundle=SI.make_index_bundle(sizes); th=e['theta_hat']; se=e['se']
    R=10000; th_star=np.zeros(R); bst=np.zeros(R); s2=np.zeros(R); var=np.zeros(R); sel={}
    for c in bundle.cities:
        idx=bundle.indices[c]; yy=y[groups[c]][idx]; bb=beta[groups[c]][idx]
        th_star+=w[c]*yy.mean(1); bst+=w[c]*bb.mean(1); s2+=w[c]**2*(bb**2).sum(1)/(sizes[c]*(sizes[c]-1)); sel[c]=yy
    for c in bundle.cities: var+=w[c]**2*np.var(sel[c]-th_star[:,None],axis=1,ddof=1)/sizes[c]
    se_s=np.sqrt(var); t=np.abs((th_star-th)/se_s); Ss=np.sqrt(s2)
    with np.errstate(divide='ignore'):
        D=np.where(se_s>Ss,(bst+Bth+t*Ss)/(se_s-Ss),np.inf)
    q_hi=np.sort(t+D)[K]; q_lo=np.sort(np.maximum(t-D,0))[K]
    assert abs(np.sort(t)[K]-e['q'])<1e-12
    hi_rng=(th-Bth+q_lo*max(se-S,0), th+Bth+q_hi*(se+S))   # range of ci_high
    lo_rng=(th-Bth-q_hi*(se+S), th+Bth-q_lo*max(se-S,0))   # range of ci_low
    return e,lo_rng,hi_rng,Bth

viol=0; n=0
print('== test 1: one heavy day')
for trial in range(12):
    nd=40; city=[cities[i%5] for i in range(nd)]
    y=rng.normal(0,2,nd)+rng.normal(0,1)
    beta=np.abs(rng.exponential(0.003,nd)); beta[rng.integers(nd)]=rng.uniform(0.5,6)
    e,lo_r,hi_r,Bth=bounds(y,beta,city)
    for k in range(25):
        delta=beta*(rng.choice([-1,1],nd) if k<5 else rng.uniform(-1,1,nd))
        e2=SI.analyze_effect(rows_of(y+delta,city),expected_cities=cities)
        ok=lo_r[0]-1e-12<=e2['ci_low']<=lo_r[1]+1e-12 and hi_r[0]-1e-12<=e2['ci_high']<=hi_r[1]+1e-12
        viol+=not ok; n+=1
    wid=max(e['ci_low']-lo_r[0],lo_r[1]-e['ci_low'],e['ci_high']-hi_r[0],hi_r[1]-e['ci_high'])
    print(trial,'b=%.4f se=%.3f largest end movement=%.4f ratio=%.1f'%(Bth,e['se'],wid,wid/Bth))
print('perturbations',n,'outside the range:',viol)
print('== test 2: homogeneous beta')
for s in (0.4,1.0,2.0):
    for trial in range(3):
        nd=40; city=[cities[i%5] for i in range(nd)]
        y=rng.normal(0,s*np.sqrt(40)/2.8,nd); beta=0.003*rng.uniform(0.5,1.5,nd)
        e,lo_r,hi_r,Bth=bounds(y,beta,city)
        wid=max(e['ci_low']-lo_r[0],lo_r[1]-e['ci_low'],e['ci_high']-hi_r[0],hi_r[1]-e['ci_high'])
        print('se=%.3f b=%.4f largest end movement=%.4f ratio=%.2f'%(e['se'],Bth,wid,wid/Bth))
