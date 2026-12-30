from pathlib import Path
import hashlib
D=Path(__file__).resolve().parent
T=D.parents[6]
R=D/'records'
def ck(k,x,y):
    print(k,'observed',x,'expected',y,flush=True)
    if x!=y: raise SystemExit(1)
def read(p,h):
    ck('present '+str(p.name),p.is_file(),True)
    b=p.read_bytes()
    ck(p.name,hashlib.sha256(b).hexdigest(),h)
    return b.decode('utf-8-sig').splitlines()
def pair(p,h,c):
    r=read(p.with_name('CLAIMS_'+p.stem+'.txt'),c)
    ck('tail',r[-1],'RESULT: PASS')
    ck('binding',r[1],'draft sha256 after fill: '+h)
    return read(p,h)
ref={
 "3233": [
  "cl1329_keyan11/primary_29a/block_29g/blocks_29g.py",
  "f9c50d792304a9665217227d8126ed67efd6071e0ba4f6acaa442eeed80395a4"
 ],
 "3248": [
  "cl1329_keyan11/mechanism_common_r16_synth_1228/book16.py",
  "6573389437ec286d316ce5df2e8a3ce49a51ce824061fd7fcd9a752bd3532b83"
 ],
 "3286": [
  "cl1329_keyan11/mechanism_common_r16_synth_1228/exact16.py",
  "377fa09904b547267adef780ed995b5c7f1f6d9255f0ad28c56a69139754d0fc"
 ],
 "3573": [
  "cl_mainline_coord_resume_20261226/takeover/p12_exact_band_k/band_k.py",
  "b0dfe0138f426ceeb6ad84956f5853c6997554f21cbcd0c4ddd83da630872659"
 ],
 "3578": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/efficiency_join/plane_29d.py",
  "686508b0dd134109879aadfaa65a8340c3c07321d6c885f622d3f36855464bd2"
 ],
 "3579": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/efficiency_join/reduce_29g.py",
  "b283eaf49b70d0a3200b73e97508e983181b5f8fad5af0b8c96e55ab1beea85f"
 ],
 "3580": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/efficiency_join/paired_h.py",
  "eadb285d49669a17c8a59525f114bc458cab9937674955bfce19b7a2f34423e2"
 ],
 "3611": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/efficiency_pool/plane_29d.py",
  "76d30b76a7593dbb38bc03bac84b554d1e018d870929d15250cad2ccfc352555"
 ],
 "3612": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/efficiency_pool/paired_pool.py",
  "bb97fbd8f32572d2bc785a7bc6027c6ce909dba6cc8e911c00e06c3a01523dd1"
 ],
 "3613": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/efficiency_pool/pool_parts.py",
  "f684b3a5b383d44fd2d9b5baa319b4e7adc4232f4d13b2f46ca0ced004f701e2"
 ]
}
def raw(i):
    p,h=ref[str(i)]
    return read(T/p,h)
from types import SimpleNamespace as NS
from dataclasses import replace
from fractions import Fraction as Q
import sys,os,importlib.util,time

def load(i,name):
    spec=importlib.util.spec_from_file_location(name,T/ref[str(i)][0])
    mod=importlib.util.module_from_spec(spec)
    sys.modules[name]=mod
    spec.loader.exec_module(mod)
    return mod

def initialize():
    for i in ref: raw(i)
    pins=[3248,3286,3233,3573,3579,3611,3612,3613]
    for i in pins:
        d=str((T/ref[str(i)][0]).parent)
        if d not in sys.path:sys.path.insert(0,d)
    import paired_pool as test, pool_parts as pp
    for i in pins:
        f=T/ref[str(i)][0]
        ck('actual module '+str(i),Path(sys.modules[f.stem].__file__).resolve(),f)
    saved={k:sys.modules[k] for k in ('plane_29d','blocks_29g','reduce_29g')}
    try:
        for k,i in zip(saved,(3578,3233,3579)):load(i,k)
        refpair=load(3580,'serial_join')
    finally:
        sys.modules.update(saved)
    ck('different implementations',refpair.plane is test.plane,False)
    ck('same numeric env',[os.environ.get(k) for k in pp.THREADS],['1']*len(pp.THREADS))
    return test,refpair,pp

def reject(k,fn,want):
    result='not rejected'
    try:fn()
    except ValueError as e:result=str(e)
    ck(k,result,want)

def rows(ph,n):
    def v(a,b=0):return ph.np.tile(ph.np.array([a,b],dtype=ph.np.float64),(30,1))
    def row(j,k):
        # Seed one has both a zero-mass off block and an on block on some draws.
        on=not(j==1 and k==0)
        p=v(1+j)
        z=v(0)
        return ph.blocks.Row(j,'toy'+str(k),k,1,on,on,1,1,1,1,p,z,1.,0,False,
             z,2*p if on else z,z,z,0.5,3*p,z,z,v(1+k,2-k%2))
    return tuple(row(j,k) for j in range(3) for k in range(n))

def hand(ph,base,pp):
    m=ph.plane
    a=ph.blocks.prepare(rows(ph,3))
    b=base.blocks.prepare(rows(base,3))
    f,g=a.blocks[0],b.blocks[0]
    counts=(2,1,0)
    x,y,_=f.draw(counts)
    ox,oy,_=g.draw(counts)
    ck('counts and immutable columns',(y.count,y.columns)==(oy.count,oy.columns),True)
    first=(Q(0),)*len(y.names)
    memo=m.LocalFloor(y)
    runs=m.fit(y,initial=first,local=memo)
    old=base.plane.fit(oy,initial=first)
    ck('restart',(len(runs.attempts),len(old.attempts)),(2,2))
    attempts=runs.attempts+ph.reduce.donor_start(y,memo)
    prev=old.attempts+base.reduce.donor_start(oy)
    ck('restarts and donor starts',(len(attempts),len(prev)),(4,4))
    ck('nonzero correction on zero proposal',attempts[0].correction>0,True)
    for i,(c,d) in enumerate(zip(attempts,prev)):
        z=tuple(c.z)
        ck('orthogonal '+str(i),c.path,'orthogonal')
        ck('all 13 proof fields '+str(i),(len(vars(c)),dict(vars(c),z=z)==vars(d)),(13,True))
        ck('every frame '+str(i),(len(z),all(u*u+v*v<=1 for u,v in zip(z[::2],z[1::2]))),(180,True))
        ck('zero count masked '+str(i),all(v==0 for v in z[-60:]),True)
        prod=tuple(y.inner(t,z) for t in y.columns)
        ck('all source products '+str(i),prod==c.products and all(q==0 if free else q<=0
            for q,free in zip(prod,y.free)),True)
        expr=c.z
        loss=tuple(m.dot(expr.co,tuple(t[j] for t in expr.cols)) if y.count[j//2] else Q(0)
                   for j in range(len(z)))
        norm=m.root(y.inner(loss,loss)*sum(y.count))[1]
        ck('weighted correction '+str(i),norm==c.correction==expr.length,True)
        ck('raw direction expansion '+str(i),tuple((r-t)/(1+norm) for r,t in zip(expr.raw,loss))==z,True)
        ck('recomputed floor '+str(i),max(Q(0),y.inner(y.y,z)-c.debit)==d.lower,True)
    ck('unchanged proposal and min max',(runs.point.w,runs.bound.lower)==(old.point.w,old.bound.lower),True)
    reject('new counts same columns',lambda:memo.get(replace(y,count=(1,)*90)),'floor-problem')
    for j,(p,q) in enumerate(((x,ox),(y,oy))):
        e=ph.reduce.execute(p,bool(j))
        r=base.reduce.execute(q,bool(j))
        ck('feasible choice and flags '+str(j),
            (e.point,e.weights,e.restarted,e.orthogonal)==(r.point,r.weights,r.restarted,r.orthogonal),True)
        ck('independent proof '+str(j),ph.reduce.accept(p,e)==base.reduce.accept(q,r)==r.proof.lower,True)
        ck('matching selected proof '+str(j),dict(vars(e.proof),z=tuple(e.proof.z))==vars(r.proof),True)
        ck('no evidence wire '+str(j),[pp._small(t) for t in (e,e.proof,e.proof.z)],[False]*3)
        bad=replace(e,proof=replace(e.proof,correction=e.proof.correction+1))
        reject('changed correction '+str(j),lambda:ph.reduce.accept(p,bad),'certificate')
        z=tuple(e.proof.z)
        bad=replace(e,proof=replace(e.proof,z=(z[0]+1,)+z[1:]))
        reject('changed direction '+str(j),lambda:ph.reduce.accept(p,bad),'certificate')
    # Synthetic channel, exercise failure branch without dispatching an extra computation.
    class Wire:
        def __init__(self): self.data=[]; self.closed=False
        def recv(self):return (0,(-1,1,1)),None
        def send(self,v):self.data.append(v)
        def close(self):self.closed=True
    ch=Wire()
    code=None
    try:pp._worker(ch,a)
    except SystemExit as err:code=err.code
    ck('worker failure isolated',(code,ch.closed,ch.data),(2,True,[None]))
    key=(0,counts)
    reject('failed worker',lambda:pp._receive(a,key,ch.data[0],{}),'worker-failed')
    # A dummy Part tests the envelope independently of the numerical hand case.
    dummy=ph.reduce.Part(f.key,3,Q(0),Q(0),Q(0),Q(0),(),(),True,None,Q(0),((),()))
    item=(key,dummy,('orthogonal','orthogonal'))
    out={}
    pp._receive(a,key,item,out)
    pp._complete(out,{key})
    ck('valid envelope',list(out),[key])
    reject('duplicate key',lambda:pp._receive(a,key,item,out),'reply-key')
    reject('permuted counts',lambda:pp._receive(a,(0,(1,2,0)),item,{}),'reply-key')
    reject('wrong seed',lambda:pp._receive(a,(1,counts),item,{}),'reply-key')
    reject('missing key',lambda:pp._complete({}, {key}),'incomplete')
    reject('wrong mass',lambda:pp._receive(a,key,(key,replace(dummy,mass=4),item[2]),{}),'reply-part')

def same(a,b):
    if hasattr(a,'__dataclass_fields__'):
        return type(a).__name__==type(b).__name__ and same(vars(a),vars(b))
    if type(a) is not type(b):return False
    if type(a) is dict:return tuple(a)==tuple(b) and all(same(a[k],b[k]) for k in a)
    if type(a) in (list,tuple):return len(a)==len(b) and all(same(x,y) for x,y in zip(a,b))
    return a==b

def full(ph,base,pp,empty):
    keys=('toy0','toy1')+(('unused',) if empty else ())
    cell=NS(keys=keys,live=(0,1))
    ids=base.schedule(len(keys))
    ids.setflags(write=False)
    ck('identical unmodified schedule',ph.np.array_equal(ids,ph.schedule(len(keys))),True)
    data=rows(ph,2)
    layout=ph.blocks.prepare(data)
    unique=set()
    def record(c):
        for i,f in enumerate(layout.blocks):
            unique.add((i,tuple(c[j] for j in f.positions)))
    record((1,1))
    for row in ids:
        record(tuple(list(row).count(k) for k in cell.live))
    ck('different count permutations covered',all((0,k) in unique for k in ((2,0),(0,2))),True)
    def ns():return time.perf_counter_ns()
    meter={}
    start=ns()
    joined=ph.paired(cell,data,ids,meter=meter)
    end=ns()
    print('parallel_ns',end-start,'meter',meter,flush=True)
    ck('both exited',meter['exitcodes'],(0,0))
    ck('two active workers',(len(meter['workers']),all(t>0 for t in meter['workers'].values())),(2,True))
    ck('exact number of unique jobs',(meter['unique'],sum(meter['workers'].values())),(len(unique),len(unique)))
    ck('point before draws',(meter['point_keys'],meter['requests']),(len(layout.blocks),2001*len(layout.blocks)))
    ck('reuse covered',meter['requests']>meter['unique'],True)
    start=ns()
    serial=base.paired(cell,data,ids)
    end=ns()
    print('serial_ns',end-start,flush=True)
    ck('tuple arity',(len(joined),len(serial)),(6,6))
    ck('draw and lower counts',tuple((len(z[2]),len(z[3])) for z in (joined,serial)),((2000,2000),)*2)
    for k,x,y in zip(('point','point bounds','draws in original order','left in original order','stats','seven'),joined,serial):
        ck('same '+k,same(x,y),True)
    stats=joined[4]
    ck('orthogonal path covered',stats['route2_draw']>0,True)
    ck('zero mass uses point weights',all(part.point_weights==joined[0].parts[i].point_weights
         for d in joined[2] for i,part in enumerate(d.parts) if not part.mass),True)
    ck('empty blocks present',stats['empty']>0,True)
    ck('undefined count from raw indices',stats['undefined'],int(ph.np.all(ids>=2,axis=1).sum()))
    print('empty draws',stats['undefined'],'draws with over',stats['over_draw'],'route2 draws',stats['route2_draw'])
    ck('early return',(stats['undefined']>0,joined[5] is None),(empty,empty))
    if not empty:
        ck('all seven names',tuple(joined[5]),ph.METRICS)
        for j,k in enumerate(ph.METRICS):
            lo,hi,pos,idx,num=joined[5][k]
            z=[row[j] for row in joined[3]]
            ck(k+' stable ranks and bounds',(idx==tuple(sorted(range(2000),key=lambda i:(z[i],i))[:60]),
                lo==base.q025(z),lo<=hi,pos==sum(x>0 for x in z),num,len(set(z))<len(z)),(True,True,True,True,61,True))
        changed=dict(joined[5])
        a=changed['B1']
        changed['B1']=(a[0],a[1]+1)+a[2:]
        ck('changed upper',same(changed,serial[5]),False)
    ck('truncated draw',same(joined[2][:-1],serial[2]),False)
    ck('same schedule on return',ph.np.array_equal(ids,base.schedule(len(keys))),True)
    layout.unchanged(data)

if __name__=='__main__':
    mode=sys.argv[1]
    ck('case',mode in ('proof','defined','empty'),True)
    ph,base,pp=initialize()
    if mode=='proof':hand(ph,base,pp)
    else:full(ph,base,pp,mode=='empty')
    for i in ref:raw(i)
    print('RESULT: PASS')
