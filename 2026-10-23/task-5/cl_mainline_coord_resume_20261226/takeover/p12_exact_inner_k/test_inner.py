"""T5 PC-only in-memory comparison, all numerical cases invented locally."""
import os
for name in ('OPENBLAS_NUM_THREADS','OMP_NUM_THREADS','MKL_NUM_THREADS'):
    os.environ[name]='1'
import ast
import dataclasses as dc
from fractions import Fraction as Q
from pathlib import Path
from hashlib import sha256
import statistics
import time
import sys
import types
import difflib
import numpy as np

D=Path(__file__).resolve().parent
T=D.parents[2]
stage='cl436_womd_reader_implementation/s12/records/p12_29h/fit_h/29i/29j/AB_29J_STAGE.tsv'
pins=['cl1329_keyan11/primary_29a/plane_29d_r2/plane_29d.py','cl1329_keyan11/mechanism_common_r16_synth_1228/exact16.py','cl1329_keyan11/primary_29a/block_29g/reduce_29g.py','cl1329_keyan11/primary_29a/block_29g/blocks_29g.py','cl1329_keyan11/primary_29a/p12_29h/paired_h.py']
def eq(label,x,y):
    print(label,'observed',x,'expected',y,flush=True)
    if x!=y:
        raise AssertionError(label)
def reject(label,fn,kind,reason=None):
    try:
        fn()
    except Exception as e:
        eq(label, type(e).__name__,kind.__name__)
        if reason is not None: eq(label+'.reason',str(e),reason)
    else: raise AssertionError(label+' accepted')
sha=lambda b:sha256(b).hexdigest()
print(sys.version,np.__version__,'rng PCG64 29112673')
manifest=(T/stage).read_bytes()
eq('stage',sha(manifest),'3b2d530a3a4b5de812673d130f4851c4314c541a7681bf33423e7c2ccc84d776')
index=dict(row.split('\t') for row in manifest.decode().splitlines()[1:])
source={}
for p in pins:
    b=(T/p).read_bytes()
    eq(p,sha(b),index[p])
    source[Path(p).stem]=b.decode().replace('\r\n','\n')
candidate=(D/'plane_29d.py').read_bytes()
eq('candidate',sha(candidate),'9a614677395284455cf1055c61ae5ee19bb7f4311483b481740fbb0e2353bacb')
new=candidate.decode().replace('\r\n','\n')
old=source['plane_29d']
def stripped(s):
    t=ast.parse(s)
    t.body=[n for n in t.body if getattr(n,'name',None) not in ('_mean','_inner','_tree_mean')]
    b=next(n for n in t.body if getattr(n,'name',None)=='Block')
    b.body=[n for n in b.body if isinstance(n,ast.AnnAssign)]
    return ast.dump(t)
eq('all other code & Block fields',stripped(old)==stripped(new),True)
eq('mutation LIMIT',stripped(old)==stripped(new.replace('Q(1, 1000)','Q(1, 999)')),False)
with (D/'records/inner.diff').open('x',encoding='utf8',newline='\n') as out:
    out.writelines(difflib.unified_diff(old.splitlines(True),new.splitlines(True),'original/plane_29d.py','pc/plane_29d.py'))
def module(name,src):
    m=sys.modules[name]=types.ModuleType(name)
    exec(compile(src,name+'.py','exec'),m.__dict__)
    return m
def blocked(*a):
    raise AssertionError('axis rule outside synthetic exercise')
sys.modules['book16']=types.ModuleType('book16')
sys.modules['book16'].axis_rule=blocked
E=module('exact16',source['exact16'])
def implementation(src):
    P=module('plane_29d',src)
    B=module('blocks_29g',source['blocks_29g'])
    R=module('reduce_29g',source['reduce_29g'])
    return P,B,R
O,BO,RO=implementation(old)
K,BK,RK=implementation(new)
rng=np.random.Generator(np.random.PCG64(29112673))
def sample(n): return rng.standard_normal((n,30,2))
def draw(u,cols,c):
    return tuple(v.block(u,cols,c) for v in (O,K))
def sameproof(label,x,y):
    names=tuple(f.name for f in dc.fields(x))
    eq(label+'.schema',names,tuple(f.name for f in dc.fields(y)))
    eq(label+'.mismatch',tuple(n for n in names if getattr(x,n)!=getattr(y,n)),())
    eq(label+'.gap-over',x.gap>O.LIMIT,y.gap>K.LIMIT)
    eq(label+'.tamper',dc.replace(y,debit=y.debit+Q(1,2**300))==y,False)
a=sample(3)
u=sample(3)
zero=np.zeros_like(a)
col=lambda name,arr,free=True:(name,free,arr)
c=(2,0,1)
for name,cols,path in (
    ('empty',[col('x',a)],'empty'),
    ('none',[col('x',zero)],'zero-columns'),
    ('inverse',[col('x',a),col('W',sample(3),False)],'inverse'),
    ('orthogonal',[col('x',np.ones_like(a)),col('W',np.ones_like(a)*2,False)],'orthogonal')):
    target=u if name!='orthogonal' else np.tile(np.array([[[2.,-3.],[3.,1.],[0.,0.]]]),(3,10,1))
    x,y=draw(target,cols,c if name!='empty' else (0,0,0))
    w=(Q(0),)*len(cols)
    p,q=O.certify(x,w),K.certify(y,w)
    eq(name+'.path',q.path,path)
    sameproof(name,p,q)
    if name=='empty':
        for tag,b in [('old',x),('new',y)]:
            reject(tag+'.empty-inner',lambda:b.inner(b.y,b.y),ZeroDivisionError)
            reject(tag+'.empty-mean',lambda:b.mean(b.count),ZeroDivisionError)
    else:
        eq(name+'.zero-window-z',all(t==0 for t in q.z[60:120]),True)
        eq(name+'.gram',K.gram(y,range(len(y.x)))==O.gram(x,range(len(x.x))),True)
        eq(name+'.basis-suppressed',y.inner(y.y,y.y)==x.inner(x.y,x.y),True)

one=np.zeros((3,30,2));one[0,0,:]=[3.,4.];one[1,:,:]=[2.**500,-3.];one[2,1,0]=2.**-600
x,y=draw(one,[],c)
manual=(Q(2*25)+Q(1,2**1200))/90
eq('manual-mass',x.inner(x.y,x.y)==y.inner(y.y,y.y)==manual,True)
eq('mutated-axis',y.inner(y.y,tuple(Q(0) if i==1 else v for i,v in enumerate(y.y)))==manual,False)
eq('mutated-mass',dc.replace(y,count=(1,)*90).inner(y.y,y.y)==manual,False)
eq('mass-fallback',y.mean(tuple(range(90))),x.mean(tuple(range(90))))
eq('empty-inner-list',y.inner([],[]),x.inner([],[]))
for v in O,K:
    reject('negative-mass',lambda:v.block(a,[],(2,-1,1)),ValueError,'mass')
    reject('cone-sign',lambda:v.certify(v.block(a,[col('W',a,False)],c),(-1,)),ValueError,'weights')
    reject('nonfinite',lambda:v.block(np.full_like(a,np.nan),[],c),ValueError,'frames')
    reject('schema',lambda:v.block(u,[col('x',u),col('x',a)],c),ValueError,'schema')
    reject('wrong-support',lambda:v.require_same_problem(v.block(u,[],c),v.block(u,[],(1,1,1))),ValueError,'wrong-column')

# Full proposal, second start, W and acceptance paths. Repeat 3 pattern frames, not training.
t=np.tile(np.array([[[1.,2.],[2.,-1.],[1.,7.]]]),(3,10,1))
s=np.tile(np.array([[[3.,2.],[1.,-3.],[3.,1.]]]),(3,10,1))
x,y=draw(t,[col('W',s,False)],c)
f,g=O.fit(x,initial=(Q(100),)),K.fit(y,initial=(Q(100),))
eq('restart',len(g.attempts),2)
eq('fit-status-gap',(g.status,g.gap)==(f.status,f.gap),True)
for j in range(2): sameproof('fit.'+str(j),f.attempts[j],g.attempts[j])
for third in (False,True):
    r=RO.execute(x,third);z=RK.execute(y,third)
    eq('execute.'+str(third), (r.weights,r.point,r.orthogonal,r.restarted)==(z.weights,z.point,z.orthogonal,z.restarted), True)
    sameproof('recheck.'+str(third),r.proof,z.proof)
    eq('accepted.'+str(third),RO.accept(x,r)==RK.accept(y,z),True)
    for R,b,e in ((RO,x,r),(RK,y,z)):
        reject('tampered.point',lambda:R.accept(b,dc.replace(e,point=e.point+1)),ValueError,'point')
        reject('tampered.proof',lambda:R.accept(b,dc.replace(e,proof=dc.replace(e.proof,debit=e.proof.debit+Q(1,2**300)))),ValueError,'certificate')
        eq('missing.accept',R.accept(b,dc.replace(e,proof=None)),Q(0))

def measure(label,f,g):
    timings=[[],[]]
    for i in range(3):
        values=[None,None]
        for j in ([0,1] if i%2==0 else [1,0]):
            O.root.cache_clear();K.root.cache_clear();E.inverse.cache_clear()
            t=time.perf_counter_ns()
            values[j]=(f,g)[j]()
            timings[j].append(time.perf_counter_ns()-t)
        if isinstance(values[0],Q):
            eq(label+'.numeric.'+str(i),values[0]==values[1],True)
            if not i: print('bits',label,values[0].denominator.bit_length())
        elif not i: sameproof(label,values[0],values[1])
        else: eq(label+'.numeric.'+str(i),dc.astuple(values[0])==dc.astuple(values[1]),True)
    a,b=map(statistics.median,timings)
    print('TIMING',label,'ns',timings,'median',a,b,'ratio',a/b,flush=True)
def make(n):
    arr=sample(n); mass=tuple((1,2,0,1)[i%4] for i in range(n))
    x,y=draw(arr,[col('x',sample(n)),col('W',sample(n),False)],mass)
    length=O.norms(x.y)
    z=tuple(v/length[i//2][1] if mass[i//60] else Q(0) for i,v in enumerate(x.y))
    return x,y,z
x,y,z=make(24)
measure('binary24',lambda:x.inner(x.y,x.x[0]),lambda:y.inner(y.y,y.x[0]))
measure('direction24',lambda:x.inner(x.x[0],z),lambda:y.inner(y.x[0],z))
x,y,z=make(4)
w=(Q(-1,8),Q(1,2))
measure('certificate4',lambda:O.certify(x,w),lambda:K.certify(y,w))
print('END PC ONLY. No timing threshold. Retain all signed proof fields. Original paired_h read only. No real axis or ledger.')
