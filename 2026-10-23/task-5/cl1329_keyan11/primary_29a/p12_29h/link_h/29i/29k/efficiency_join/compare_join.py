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
 "3232": [
  "cl1329_keyan11/primary_29a/p12_29h/paired_h.py",
  "27934c8bd26314aae4f876be5b8cdbdbdd798f7c6da30302f20cf6a6e1c4369b"
 ],
 "3233": [
  "cl1329_keyan11/primary_29a/block_29g/blocks_29g.py",
  "f9c50d792304a9665217227d8126ed67efd6071e0ba4f6acaa442eeed80395a4"
 ],
 "3239": [
  "cl1329_keyan11/primary_29a/block_29g/reduce_29g.py",
  "596d5b1865fd1fd83c5e35a414ae0537bba3387e96b1903b413c7aa65f2ad7fa"
 ],
 "3248": [
  "cl1329_keyan11/mechanism_common_r16_synth_1228/book16.py",
  "6573389437ec286d316ce5df2e8a3ce49a51ce824061fd7fcd9a752bd3532b83"
 ],
 "3286": [
  "cl1329_keyan11/mechanism_common_r16_synth_1228/exact16.py",
  "377fa09904b547267adef780ed995b5c7f1f6d9255f0ad28c56a69139754d0fc"
 ],
 "3288": [
  "cl1329_keyan11/primary_29a/plane_29d_r2/plane_29d.py",
  "2f4f76959970cb597d562ed1bbd81d7cc24264a9b41786f14723a1235fc28b71"
 ],
 "3552": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/efficiency/one_block.py",
  "384bdf89c4306c8112ba58ff793ce78d7781b8244c3a18d76a80c2368855a472"
 ],
 "3558": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/efficiency/records/cost_2.txt",
  "abd2ceb9a9f61a1cba06ed00dcc752e4e88c2c32cd4197b61e95bbec4aff91a3"
 ],
 "3559": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/efficiency/records/cost_4.txt",
  "08a0832fb4f4ee44aa6b6385cd847d33bc90f7e5bc2f909385783b7454eae0d3"
 ],
 "3560": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/efficiency/records/cost_8.txt",
  "bb6873c7647115513363ab731a70f359e3053fea09c3a563f9634f344eb36831"
 ],
 "3572": [
  "cl_mainline_coord_resume_20261226/takeover/p12_exact_inner_k/plane_29d.py",
  "9a614677395284455cf1055c61ae5ee19bb7f4311483b481740fbb0e2353bacb"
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
 ]
}
def raw(i):
    p,h=ref[str(i)]
    return read(T/p,h)
import sys,time,importlib.util,json,os
from types import SimpleNamespace as NS
from fractions import Fraction as Q
def module(i,name):
    spec=importlib.util.spec_from_file_location(name,T/ref[str(i)][0])
    mod=importlib.util.module_from_spec(spec)
    sys.modules[name]=mod
    spec.loader.exec_module(mod)
    return mod
mode=sys.argv[1]
prior=mode=='base'
for i in ref:raw(i)
pinned=[3233,3248,3286]+([3232,3239,3288] if prior else [3573,3578,3579,3580])
for i in pinned:
    p=str((T/ref[str(i)][0]).parent)
    if p not in sys.path:sys.path.insert(0,p)
import paired_h as ph
import numpy as np
for i in pinned:
    p=T/ref[str(i)][0]
    ck('actual '+str(i),Path(sys.modules[p.stem].__file__).resolve(),p)
o=module(3552,'one_block')
def exact(x):
    if isinstance(x,Q):return ['q',hex(x.numerator),hex(x.denominator)]
    if isinstance(x,(tuple,list)):return [type(x).__name__]+[exact(z) for z in x]
    if isinstance(x,dict):return ['d']+[[str(k),exact(v)] for k,v in x.items()]
    if hasattr(x,'__dataclass_fields__'):return [type(x).__name__,exact(vars(x))]
    if isinstance(x,np.generic):return exact(x.item())
    if isinstance(x,float):return ['f',x.hex()]
    if x is None or isinstance(x,(int,bool,str)):return x
    raise ValueError(type(x))
def digest(x):
    return hashlib.sha256(json.dumps(exact(x),separators=(',',':')).encode()).hexdigest()
def oldcase(n):
    rows=raw({2:3558,4:3559,8:3560}[n])
    def fields(tag):return [json.loads(s.split(' ',1)[1]) for s in rows if s.startswith(tag+' ')]
    return fields('setup')[0],fields('case'),fields('key_only')[0]
def measure(n):
    prev,cases,peak=oldcase(n)
    layout,rows,data=o.build(ph,n)
    ck('identical synthetic prefix',hashlib.sha256(data.tobytes()).hexdigest(),prev['array_sha'])
    ids=ph.schedule(n)
    ph.schedule_ok(ids,n)
    sample=tuple(int(x) for x in np.bincount(ids[0],minlength=n))
    ck('same first draw',list(sample),prev['first'])
    full=(1,)*n
    state=dict(layout=layout,full=full,w0=[None]*len(layout.blocks))
    solve=state['solve']=o.nested(ph.paired,'solve',1,state)
    consumed=o.nested(ph.paired,'consumed',256,state)
    submitted=[]
    method=ph.plane.certify
    def remember(b,w,**kwargs):
        result=method(b,w,**kwargs)
        if kwargs.get('local') is not None:submitted.append((len(b.names),result.w))
        return result
    ph.plane.certify=remember
    for k in ['propose','certify','gram','eigen_floor','project','norms']:o.mark(ph.plane,k)
    for k in ['execute','donor_start','accept','consume']:o.mark(ph.reduce,k)
    clock=time.perf_counter_ns
    replay=[]
    for step,c,obs in zip(('point','first'),(full,sample),cases):
        ck('order',step,obs['step'])
        hot=step=='first' and c==full
        ck('saved coincidence',hot,obs['cached'])
        submitted.clear();o.calls.clear();o.ns.clear();o.own.clear()
        before=o.mem()
        s=clock()
        if not hot:two,three=solve(0,c)
        mid=clock()
        part,paths=consumed(0,c)
        end=clock()
        after=o.mem()
        ck('no retained solver proofs',solve.cache_info().currsize,0)
        ck('fresh floor computations',o.calls['eigen_floor'],0 if hot else 4)
        ck('two independent accepts',o.calls['accept'],0 if hot else 2)
        ck('same mass',part.mass,n)
        ck('stored overs retained',list(part.gap_over),obs['gap_over'])
        ck('carried widths',o.bits([part.own,part.inherited,part.third,part.v]),obs['carried'])
        if not hot:
            for k,e in [('two',two),('three',three)]:
                ck(k+' all stored witness fields',o.witness(e)==obs[k],True)
                ck(k+' directions',all(x*x+y*y<=1 for x,y in zip(e.proof.z[::2],e.proof.z[1::2])),True)
                replay.append((e.problem,tuple(w for count,w in submitted if count==len(e.weights)),e.weights,e.point,
                               digest(e.proof),e.restarted,e.orthogonal,part.gap_over))
        o.event('measurement',n=n,step=step,cached=hot,solve_ns=None if hot else mid-s,
                consume_ns=end-mid,original_ns=obs['solve_ns']+obs['consume_ns'],
                before=before,after=after,original_after=obs['after'],original_process_peak=peak['peak_wset'],
                counts=dict(o.calls),inclusive_ns=dict(o.ns),gap_over=part.gap_over,paths=paths)
        if not hot:del two,three
    layout.unchanged(rows)
    # Timing has ended. Only missing equality evidence: replay submitted vectors on the old exact formula.
    # No old cost run, fitting, proposal sampling or upper-endpoint calculation here.
    old=module(3288,'original_plane')
    for idx,(problem,submitted_w,selected,point,h,restarted,orthogonal,over) in enumerate(replay):
        old_b=old.Block(**vars(problem))
        third=len(problem.names)==10
        ck('attempt count',len(submitted_w),1+int(restarted)+2*int(third))
        proofs=[old.certify(old_b,w) for w in submitted_w]
        ck('initial restart',proofs[0].gap>old.LIMIT,restarted)
        best=min(proofs,key=lambda a:a.point_hi)
        witness=max(proofs,key=lambda a:a.lower)
        ck('weights + upper',(selected==best.w,point==best.point_hi),(True,True))
        ck('all original proof fields '+str(idx),digest(witness),h)
        ck('original orthogonal route',any(q.path=='orthogonal' for q in proofs),orthogonal)
        ck('over by step',point-witness.lower>old.LIMIT,(3 if third else 2) in over)
        if not idx:
            ck('single field changed lower',digest(ph.replace(witness,lower=witness.lower+1))==h,False)
        del proofs,best,witness
    o.event('exact_case',n=n,compared=len(replay),saved_count=len(cases),reference='old certify on submitted vectors')
def compact():
    # Independent tiny integration fixture, no sampled inputs outside this function.
    xy=lambda a,b: np.tile(np.array([a,b],dtype=np.float64),(30,1))
    z=xy(0,0)
    def row(j,i):
        on=bool(i)
        v=xy(1,0)
        return ph.blocks.Row(j,('a','b')[i],i,7 if on else 1,on,False,1,1,1,1,
                v,v,1.,0,True,xy(0,1),z,z,z,0.5,v,v,v,xy(2+j,1+i))
    rows=tuple(row(j,i) for j in range(3) for i in range(2))
    calls=[]
    if not prior:
        original=ph.make_band
        def tracked(freqs,fn):
            calls.append(len(freqs))
            return original(freqs,fn)
        ph.make_band=tracked
    for defined in (True,False):
        keys=('a','b') if defined else ('a','b','unused')
        c=NS(keys=keys,live=(0,1))
        ids=ph.schedule(len(keys))
        ids.setflags(write=False)
        result=ph.paired(c,rows,ids)
        point,pv,draws,left,stats,bands=result
        ck('draws and left',(len(draws),len(left)),(2000,2000))
        ck('support',(bands is not None,stats['undefined']>0),(defined,not defined))
        if not prior:ck('make band after early return',calls,[2000])
        if defined:
            ck('seven',tuple(bands),ph.METRICS)
            ck('ordering',all(l<=u and len(idx)==60 and m==61 for l,u,n,idx,m in bands.values()),True)
        o.event('equiv',defined=defined,ids=hashlib.sha256(ids.tobytes()).hexdigest(),
                point=digest((point,pv)),draws=digest(draws),left=digest(left),stats=digest(stats),
                bands=None if not defined else {k:digest(v) for k,v in bands.items()},undefined=stats['undefined'])
        del result,draws,left
if mode in ('2','4','8'):measure(int(mode))
elif mode in ('base','joined'):compact()
else:raise ValueError('mode')
for i in ref:raw(i)
print('RESULT: PASS')
