"""Post-hoc constraints on switching schedules within recording; zero label reads."""
from pathlib import Path
import json, math, statistics, sys
import hashlib
here=Path(__file__).resolve().parent
g=here.parent/'cl999_heldout_protected_build_prep/exec_glue/cl999h/summaries/registered'
raw=(g/'contrasts_theta.json.indexed').read_bytes()
assert hashlib.sha256(raw).hexdigest()=='bfbb88ccc73c875710ef6eec1da6f3c554b1417180c54793c687f67f1f77b6ce'
u=json.loads(raw); t=u['tables']
n=len(set(map(tuple,u['bundles'][0]['signature'])));assert n==243
out=[f'Python {sys.version.split()[0]}. Empirical exact on the released aggregate moments apart from binary64 rounding.']
def show(*a):out.append(' '.join(f'{v:.12f}' if type(v)==float else str(v) for v in a))
separate=[]
for s in ['20261006','20261007','20261008','average']:
    def row(j):
        v=t[j][s];assert v['day']['n_days']==n and v['day']['index_sha256']==u['bundles'][0]['sha256']
        return v
    def mu(j):return row(j)['point']
    show('---',s)
    total=mu('S-N6')
    for p,sign in [('S',1),('N6',-1)]:
        a,b=mu(p+'-W-'+p+'-recording'),mu(p+'-W-'+p+'-system')
        alloc=p+'-allocation';v=(n-1)*row(alloc)['cluster']['components'][2]
        assert abs(b-a-mu(alloc))<1e-10
        rms=math.sqrt(v+(b-a)**2)
        cap=max(math.sqrt(v*q*(1-q))-q*abs(b-a) for q in (k/n for k in range(n+1)))
        worst=mu(p+'-C-med')-(a+b)/2-sign*rms/2
        ref=mu(p+'-C-med')-(max(a,b) if sign>0 else min(a,b))-sign*cap
        assert sign*(ref-worst)>-1e-10
        show(p,'rec sys rel C',mu(p+'-C-med')-a,mu(p+'-C-med')-b,'var',v,'rms',rms,'unfavorable bound',worst,'integer days',ref)
        if p=='S':v_s=worst;j_s=ref
        else:v_n=worst;j_n=ref
        total-=sign*(a+b)/2+rms/2
    assert abs(total-(v_s-v_n))<1e-11
    show('paired lead at least',total,'with whole day counts at least',j_s-j_n)
    if s=='average':
        assert 1.45428<total<1.45429
        show('if seed specific weaker guarantee',statistics.mean(separate))
    else:separate.append(total)
speed=json.loads((g/'speed.json').read_bytes())['bands']
for s in ['20261006','20261007','20261008']:
    c=[v[s] for v in speed.values()]
    def ct(x,p):
        y=x['counts']['windows']*x[p+'_rate']['raw']
        assert abs(y-round(y))<1e-8
        return round(y)
    delta=[ct(x,'S')-ct(x,'N6') for x in c]
    missS=sum(max(d,0) for d in delta);missN=sum(max(-d,0) for d in delta)
    show('speed',s,'S only at least',missS,'N only at least',missN,'different actions flags at least',missS+missN,'fraction of total',sum(map(abs,delta))/4817)
(here/'DAILY.txt').write_text('\n'.join(out)+'\n',encoding='utf8')
print(*out[-8:],sep='\n')
