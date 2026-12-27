"""In-memory arithmetic only. No candidate entry point, model, target, file or sealed input."""
from context8 import R,dev8,identify,sha,out
import sys,ast
import numpy as np
from types import SimpleNamespace as NS
sys.path[:0]=[str(R),str(R/'k31'),str(dev8)]
from womdr import draws
from readers import three,dual,joint
import basis1308
def require(ok,*a):
    if not ok:raise ValueError(a)
# Use only the arithmetic of the two existing readers.
src=ast.parse(identify('XR08').read_bytes())
ws=next(t for t in src.body if isinstance(t,ast.FunctionDef) and t.name=='ws')
env=dict(np=np,draws=draws,VIEWS=('F0-29','F0-36-weight6'),
         r=NS(cl253_core=NS(state=lambda *a:{'A':'jia','B':'yi','C':'bing','D':'ding','E':'wu'}[joint.state(*a)])))
exec(compile(ast.Module(body=[ws],type_ignores=[]),'<ws arithmetic>','exec'),env)
n=8
M=draws.build_matrix(n)
ids=tuple(range(n))
A=np.array([1.,-1.,2.,-2.,3.,-3.,4.,-4.])
masks=[(),(0,),(1,),(2,),(0,1),(0,2),(1,2),(0,1,2)]
def product(i):
    b=2*A+(i+1);t=np.full(n,11.+i)
    w4=A+i;w2=5.-w4;w1=w4+w2
    direct=NS(baseline=b,external=t,totals={'S|F0':b+w1,'N6|F0':b+w4})
    placebo={(m,p):np.ones(n) for m in ('native','swap')for p in ('true','sign','donor','rot')}
    return NS(fit=direct,W1=w1,W2=w2,W3=t,W4=w4,gate={'pass':True},placebo=(placebo,),
              independent=dict(C=b,W3=t,W4=w4,W1=w1,W2=w2))
def ref(a):
    return np.r_[np.mean(a),np.quantile(np.mean(a[M],axis=1),[.025,.975])]
def expected(i):
    z=product(i);b=z.fit.baseline
    return dict(B=b,W3=z.W3,W4=z.W4,W2=z.W2,W1=z.W1,S_S0=b+z.W1,N6_S0=b+z.W4,B_minus_W3=b-z.W3)
def check_table(tab,passers):
    for key in dual.COLUMNS:
        x=np.mean([expected(i)[key] for i in passers],axis=0)
        require(np.allclose(tab[key],ref(x),atol=1e-12,rtol=0),key,passers)
    require(tab['W1']==(5.,5.,5.))
def k31(i,ready=True):
    x=product(i)
    values=expected(i);w=values['W3']
    rows=[]
    for j in range(n):
        v=dict(C_eval=values['B'][j],N6=values['N6_S0'][j],S=values['S_S0'][j],
               W4=x.W4[j],W2=x.W2[j],W1=x.W1[j],W3=w[j] if ready else None,other_totals={})
        rows.append({'action_ade':[90.],env['VIEWS'][0]:v,env['VIEWS'][1]:dict(v,W3=None)})
    return dict(scenes=rows,seed=three.SEEDS[i],W3_status='available' if ready else 'pending')
for ix in masks:
    z={}; errors={}; orders={}
    for i,s in enumerate(three.SEEDS):
        v=product(i)
        v.gate['pass']=i in ix
        z[s]=three.compact(v,n,1e-10);errors[s]=np.full(n,90.);orders[s]=ids
    base=joint.summarize(z,orders,errors,M)
    r=dual.summarize(z,base,M,joint.band)
    require(tuple(r['per'])==tuple(three.SEEDS[i]for i in ix))
    require((r['joint'] is not None)==(len(ix)>1))
    require(set(base['endpoint'])==({'W1','W2','W3','W4'} if ix else set()))
    for i in ix:check_table(r['per'][three.SEEDS[i]],[i])
    if len(ix)>1:check_table(r['joint'],ix)
    orig=[k31(i) for i in ix]
    summary=dict(passing=[q['seed'] for q in orig],per_seed={str(q['seed']):env['ws']([q],M,False) for q in orig})
    if len(ix)>1:summary.update(env['ws'](orig,M,True))
    other=basis1308.combine(orig,summary,M,env['VIEWS'][0],draws)
    require((other['joint'] is not None)==(len(ix)>1))
    for a,b in [(other['per'][k],r['per'][k])for k in r['per']]+([(other['joint'],r['joint'])] if len(ix)>1 else []):
        for q in dual.COLUMNS:
            k={'B':'C_eval','B_minus_W3':'C_eval_minus_C_train','N6_S0':'N6','S_S0':'S'}.get(q,q)
            require(np.allclose([a[k]['point'],*a[k]['A95']],b[q],atol=1e-12,rtol=0))
q=[k31(0),k31(1,False)]
pending=basis1308.compute(q,env['ws'](q,M,True)['views'],M,env['VIEWS'][0],draws)
require(pending['W3'] is None and pending['C_eval_minus_C_train'] is None and pending['S'] is not None)
for flag in (0,1,2):
    v=product(0)
    if flag==0:v.fit.baseline=v.W3
    if flag==1:v.fit.totals['S|F0'][0]+=1
    if flag==2:v.independent['C']=v.independent['C'][::-1]
    try:dual.one(v,n,1e-10)
    except ValueError:continue
    raise AssertionError('conflict accepted')
out('readers/ARITHMETIC_ALL.txt','PASS. Algebra only, no production, real data or model access.\n'
    '8 constructed rows, original 20000 common draw indices. All eight pass masks covering 0/1/2/3.\n'
    'Both paths: direct paired bands agree on eight measures, W1 stays 5 when W4 and W2 cancel.\n'
    'K31 pending W3 preserves others and withholds B minus W3. Three invalid bindings rejected.\n'
    +'\n'.join(k+' '+sha(identify(k)) for k in ('XR00','XR01','XR04','XR08','XR09','XR10','XF09'))+'\n')
print('PASS')
