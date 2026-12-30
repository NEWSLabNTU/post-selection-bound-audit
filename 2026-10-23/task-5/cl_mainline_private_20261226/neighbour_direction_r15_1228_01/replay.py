"""Synthetic r15 check. No model, remote, score or label files. python -B replay.py"""
import numpy as np,sys
from hashlib import sha256
from pathlib import Path
from importlib import util
source=Path(r'cl_mainline_private_20261226\cl_dg_1227\fit_bound.py')
assert sha256(source.read_bytes()).hexdigest()=='a226beca5f15ea33b2a8857cbbde2d0fbd0f69eb752d160c3c493d9a94100e81'
spec=util.spec_from_file_location('made_up_cases_only',source)
orig=util.module_from_spec(spec)
spec.loader.exec_module(orig)
print('python',sys.version,'numpy',np.__version__,'original cases RNG=20261228; groups=40 seed 0. Own independent count-table computation.')
N=3247
group=np.random.default_rng(0).integers(0,40,N)
rows=N-np.bincount(group,minlength=40)
def est(x,e,k):
    # all residuals in these four cases lie on second axis.
    idx=group*k+x
    def sums(v=None):
        v=np.bincount(idx,weights=v,minlength=40*k).reshape(40,k)
        return np.r_[v.sum(0,keepdims=True),v.sum(0,keepdims=True)-v]
    c,b,s=sums(),sums(e),sums(e**2)
    v=np.where(c>1,(b*b-s)/np.maximum(c-1,1),s).sum(1)/np.r_[N,rows]
    jack=39**.5*v[1:].std()
    return np.array([v[0],v[0]+1.96*jack])
v=orig.codex256()
for k,truth,make,reference in [(4,1,orig.codex4(True),'1.000'),(4,0,orig.codex4(False),'0.046'),(256,1,orig.states(256,True,v),'0.287'),(256,0,orig.states(256,False,v),'0.039')]:
    uppers=[];errors=0;diff=0;misses=0
    for i in range(400):
        u,S,f,x,t=make()
        e=S[:,1]-f[:,1]
        s=est(x,e,k)
        if i<5: diff=max(diff,np.abs(s-orig.miss(S-f,x)).max())
        hi=np.sqrt(max(0,s[-1]))
        uppers.append(hi)
        lo=np.abs(e).mean()-1.96*np.abs(e).std()/N**.5
        errors+=int((lo>hi)==bool(truth))
        misses+=int(hi<t-1e-12)
    val=f'{np.mean(uppers):.3f}'
    print('support',k,'deterministic',truth,'observed mean upper',val,'reported',reference,'wrong classification count',errors,'undercoverage count B',misses,'independent-vs-user moments max error',diff,'expect <1e-10')
    assert diff<1e-10
# Calibrate the reported upper as a confidence bound, a separate question from classifying two endpoints.
# Exact-X, signal fully predictable in conditional mean, U constant. Effective group counts deterministic.
rng=np.random.default_rng(12280171)
sizes=np.bincount(group,minlength=40)
for m in [.01,.02,.04,.08]:
    K=20000
    sums=2*rng.binomial(sizes,(1+m)/2,(K,40))-sizes
    S=sums.sum(1)
    point=(S*S-N)/(N*(N-1))
    j=((S[:,None]-sums)**2-rows)/(rows*(rows-1))
    up=np.sqrt(np.maximum(0,point+1.96*np.sqrt(39)*j.std(1)))
    lo=S/N-1.96*np.sqrt((1-(S/N)**2)/N)
    print('one full prior state, signs + with p=(1+m)/2; deterministic target +. seed 12280171','m=B=Gamma',m,'trials',K,'undercoverage of B',np.sum(up<m),np.mean(up<m),'nominal benchmark if calibrated .025; events lower of Gamma > upper',np.sum(lo>up),'(distinct endpoints)')
# Show average of squared positive threshold insufficient for mean threshold
a=np.array([0.,.09]);b=np.repeat(np.sqrt((a*a).mean()),2)
print('same mean square, different mean threshold',np.mean(a*a),np.mean(b*b),np.mean(a),np.mean(b),'expected equality then inequality')
assert np.allclose(np.mean(a*a),np.mean(b*b)) and a.mean()<b.mean()
print('RESULT: PASS')