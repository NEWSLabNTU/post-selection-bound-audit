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
print(sys.version,np.__version__,'rng PCG64 29123149')
manifest=(T/stage).read_bytes()
eq('stage',sha(manifest),'3b2d530a3a4b5de812673d130f4851c4314c541a7681bf33423e7c2ccc84d776')
index=dict(row.split('\t') for row in manifest.decode().splitlines()[1:])
source={}
for p in pins:
    b=(T/p).read_bytes()
    eq(p,sha(b),index[p])
    source[Path(p).stem]=b.decode().replace('\r\n','\n')
raw=(D/'plane_29d.py').read_bytes()
eq('candidate',sha(raw),'a8791fe865c4a3e27586d922af867e190723dbda6f94809a855957a72baf4c24')
a=(D.parent/'p12_exact_inner_k/plane_29d.py').read_bytes()
eq('inner',sha(a),'9a614677395284455cf1055c61ae5ee19bb7f4311483b481740fbb0e2353bacb')
old,inner,new=source['plane_29d'],a.decode().replace('\r\n','\n'),raw.decode().replace('\r\n','\n')
with (D/'records/projection.diff').open('x',encoding='utf8',newline='\n') as out:
    out.writelines(difflib.unified_diff(inner.splitlines(True),new.splitlines(True),'inner/plane_29d.py','projection/plane_29d.py'))
def samecode(text):
    return {n.name:ast.dump(n) for n in ast.parse(text).body if isinstance(n,ast.FunctionDef) and n.name not in ('project','_project','_unit','_witness_inner','certify')}
eq('nonproject functions',samecode(inner)==samecode(new),True)
eq('mutation root',samecode(inner)==samecode(new.replace('112 +','110 +')),False)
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
J,BJ,RJ=implementation(inner)
K,BK,RK=implementation(new)
kernels=(O,J,K)
reducers=(RO,RJ,RK)
rng=np.random.Generator(np.random.PCG64(29123149))
eq('threshold',K.LIMIT==J.LIMIT==O.LIMIT,True)

def triple(u,cols,m):
    return tuple(P.block(u,cols,m) for P in kernels)
def expanded(label,p,q):
    ns=tuple(f.name for f in dc.fields(p))
    eq(label+'.names',ns,tuple(f.name for f in dc.fields(q)))
    ze=tuple(q.z)
    eq(label+'.fields',tuple(n for n in ns if getattr(p,n)!=(ze if n=='z' else getattr(q,n))),())
    eq(label+'.z_bad',tuple(i for i,(a,b) in enumerate(zip(p.z,ze)) if a!=b),())
    eq(label+'.size',len(ze),len(p.z))
    eq(label+'.limit',q.gap>K.LIMIT,p.gap>O.LIMIT)
    eq(label+'.product_count',len(q.products),len(p.products))
    return ze
def compare(label,bs,w,path):
    ps=tuple(P.certify(b,w) for P,b in zip(kernels,bs))
    p,j,k=ps
    eq(label+'.path',k.path,path)
    expanded(label+'.inner',p,j)
    z=expanded(label+'.new',p,k)
    if path=='orthogonal':
        eq(label+'.expression',type(k.z) is K._Projected,True)
        eq(label+'.iter',k.z==p.z and p.z==k.z and k.z[-1]==p.z[-1] and k.z[::-3]==p.z[::-3],True)
        eq(label+'.unit_expanded',all(x*x+y*y<=1 for x,y in zip(z[::2],z[1::2])),True)
        changed=(z[0]+Q(1,2**200),)+z[1:]
        eq(label+'.z_mutation',k==dc.replace(k,z=changed),False)
        eq(label+'.products',k.products==tuple(bs[2].inner(c,z) for c in bs[2].columns),True)
        eq(label+'.target',K._witness_inner(bs[2],bs[2].y,k.z)==bs[2].inner(bs[2].y,z),True)
        d=tuple(x-y*(1+k.correction) for x,y in zip(k.z.raw,z))
        sq=bs[2].inner(d,d)*sum(bs[2].count)
        eq(label+'.correction',k.correction==O.root(sq)[1],True)
        eq(label+'.zero_mask',all(z[i]==0 and d[i]==0 for i in range(len(z)) if not bs[2].count[i//2]),True)
    return ps

def constant(x,y):
    return np.tile(np.array([x,y],float),(3,30,1))
X,Y=constant(1,0),constant(0,1)
A=constant(3,4)
mass=(2,0,1)
W=constant(0,0)
W[1]=[1.,2.]
cols=(('x',True,X),('2x',True,X*2),('W',False,Y),('D',False,-Y),
      ('duplicate',False,Y),('empty',False,X*0),('off',True,W))
bs=triple(A,cols,mass)
p,j,k=compare('mixed',bs,(0,)*len(cols),'orthogonal')
# kept free x,2x,off precede W,D. W should activate in round two.
eq('active',k.active,(0,1,2,3))
eq('length',k.correction,O.root(Q(90))[1])
eq('correction.z',all(v==0 for v in k.z),True)
eq('dependent.basis',len(k.z.co),2)
eq('weight.tamper',K._unit(bs[2],dc.replace(k.z,co=tuple(100*t for t in k.z.co))),False)
eq('raw.tamper',K._unit(bs[2],dc.replace(k.z,raw=(Q(100),)+k.z.raw[1:])),False)
eq('correction.tamper',k==dc.replace(k,correction=k.correction+Q(1,2**200)),False)
for P,b in zip(kernels,bs):
    flags=tuple(b.free[i] for i in b.keep)
    z,c,a=P.project(b,k.z.raw,flags)
    eq('project direct',(tuple(z),c,a)==(p.z,p.correction,p.active),True)
    reject('negative cone',lambda:P.certify(b,(0,0,-1,0,0,0,0)),ValueError,'weights')

neg=triple(-A,(('x',False,X),('x2',False,2*X),('dup',False,X)),mass)
p,j,k=compare('no_active',neg,(0,0,0),'orthogonal')
eq('no_active.active',k.active,())
eq('no_active.sign',k.products,(Q(-3,5),Q(-6,5),Q(-3,5)))
for P,b in zip(kernels,neg):
    # Flip only the previously duplicate column, keeping the frozen active design.
    bad=dc.replace(b,columns=b.columns[:-1]+(tuple(-x for x in b.columns[-1]),))
    reject('omitted-column',lambda:P.certify(bad,(0,0,0)),ValueError,'original-columns')
    reject('mass',lambda:P.block(A,cols,(1,0,-1)),ValueError,'mass')
compare('empty',triple(A,cols,(0,0,0)),(0,)*len(cols),'empty')
compare('inverse',triple(A,cols[:1],mass),(0,),'inverse')
compare('zeros',triple(A,(('z',True,X*0),),mass),(0,),'zero-columns')
compare('suppressed',triple(A,(('x',True,X),('w',True,W)),mass),(1,-1),'orthogonal')
compare('residual_zero',triple(A,cols,mass),(3,0,4,0,0,0,0),'orthogonal')
var=np.tile(np.array([[[3.,4.],[-4.,1.],[1.,-2.]]]),(3,10,1))
small=triple(var,(('x',True,X),('W',False,2*X)),mass)
fits=tuple(P.fit(b,initial=(Q(10),Q(0))) for P,b in zip(kernels,small))
eq('restart',tuple(len(g.attempts) for g in fits),(2,2,2))
for j in range(2): expanded('restart.'+str(j),fits[0].attempts[j],fits[2].attempts[j])
for third in (False,True):
    e=tuple(R.execute(b,third) for R,b in zip(reducers,small))
    eq('execute.'+str(third),len(set((x.point,x.weights,x.orthogonal,x.restarted) for x in e)),1)
    expanded('proof.'+str(third),e[0].proof,e[2].proof)
    out=tuple(R.accept(b,r) for R,b,r in zip(reducers,small,e))
    eq('accept',out[0]==out[1]==out[2],True)
    for R,b,r in zip(reducers,small,e):
        q=r.proof
        ze=tuple(q.z)
        changed=(ze[0]+Q(1,2**200),)+ze[1:]
        reject('tamper witness',lambda:R.accept(b,dc.replace(r,proof=dc.replace(q,z=changed))),ValueError,'certificate')
        reject('tamper products',lambda:R.accept(b,dc.replace(r,proof=dc.replace(q,products=q.products[:-1]))),ValueError,'certificate')
        eq('missing',R.accept(b,dc.replace(r,proof=None)),Q(0))

def timed(n):
    shape=(n,30,2)
    a,u=rng.standard_normal(shape),rng.standard_normal(shape)
    count=tuple(1+i%2 for i in range(n))
    blocks=triple(u,(('x',True,a),('other',True,2*a),('W',False,u)),count)
    timings=[[],[],[],[]]
    answers=[None]*3
    for rep in range(3):
        for pos in range(3):
            ix=(rep+pos)%3
            E.inverse.cache_clear()
            P=kernels[ix];P.root.cache_clear()
            start=time.perf_counter_ns()
            answers[ix]=P.certify(blocks[ix],(Q(-1,8),Q(1,16),Q(0)))
            timings[ix].append(time.perf_counter_ns()-start)
        start=time.perf_counter_ns()
        unfolded=tuple(answers[2].z)
        timings[3].append(time.perf_counter_ns()-start)
        eq('timed.'+str(n)+'.'+str(rep)+'.orthogonal',answers[2].path,'orthogonal')
        eq('timed.'+str(n)+'.'+str(rep)+'.equal',dc.astuple(answers[0])==dc.astuple(answers[1])==dc.astuple(dc.replace(answers[2],z=unfolded)),True)
    print('TIMING',n,'windows ns old inner projection expand',timings,'medians',list(map(statistics.median,timings)),flush=True)
    print('co_denominator_bits',max(t.denominator.bit_length() for t in answers[2].z.co))
timed(1)
timed(2)
print('END only synthetic values. No band, axis import, station execution, installed changes, or extrapolation.')
