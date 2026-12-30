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
 ]
}
def raw(i):
    p,h=ref[str(i)]
    return read(T/p,h)
import sys,os,time,platform,json,types,functools
from fractions import Fraction as Q
from collections import defaultdict,OrderedDict
import psutil
clock=time.perf_counter_ns
def event(tag,**x):print(tag,json.dumps(x,sort_keys=True),flush=True)
proc=psutil.Process()
def mem():
    m=proc.memory_info()
    return dict(rss=m.rss,peak_wset=getattr(m,'peak_wset',None))
def loadmods():
    for i,(p,h) in ref.items():
        read(T/p,h)
        parent=str((T/p).parent)
        if parent not in sys.path:sys.path.insert(0,parent)
    import paired_h as ph
    for i,(p,h) in ref.items():
        mod=sys.modules[Path(p).stem]
        ck('origin '+Path(p).name,Path(mod.__file__).resolve(),T/p)
    return ph
# Reuse the actual loaded code objects and globals, no replacement solver or arithmetic.
def cell(v):return (lambda:v).__closure__[0]
def nested(parent,name,size,env):
    code,=[x for x in parent.__code__.co_consts if isinstance(x,types.CodeType) and x.co_name==name]
    fn=types.FunctionType(code,parent.__globals__,name,None,tuple(cell(env[k]) for k in code.co_freevars))
    ck('original '+name,fn.__code__ is code,True)
    event('nested',name=name,line=code.co_firstlineno,free=code.co_freevars,cache=size)
    return functools.lru_cache(maxsize=size)(fn)
# Only in this disposable child: count boundaries, never inspect or alter solver values mid-call.
calls=defaultdict(int); ns=defaultdict(int); own=defaultdict(int); stack=[]
def mark(mod,key):
    orig=getattr(mod,key)
    @functools.wraps(orig)
    def wrap(*args,**kwargs):
        stack.append(0)
        start=clock()
        try:return orig(*args,**kwargs)
        finally:
            delta=clock()-start
            child=stack.pop()
            if stack:stack[-1]+=delta
            calls[key]+=1
            ns[key]+=delta
            own[key]+=delta-child
    setattr(mod,key,wrap)
def bits(xs):
    xs=tuple(xs)
    return [len(xs),max((abs(x.numerator).bit_length() for x in xs),default=0),
            max((x.denominator.bit_length() for x in xs),default=0)]
def witness(e):
    p=e.proof
    return dict(path=p.path,restart=e.restarted,columns=len(e.problem.x),weight=bits(e.weights),
                direction=bits(p.z),products=bits(p.products),lower=bits([p.lower]),
                eigen=bits([p.eigen]),gap=bits([p.gap]),point=bits([e.point]))
def panel(np,n):
    # One deterministic non-collinear floating-point stress panel, no data inputs.
    gen=np.random.Generator(np.random.PCG64(291205))
    raw=gen.standard_normal((32,10,30,2),dtype=np.float64)
    return raw[:n]
def build(ph,n):
    raw=panel(ph.np,n)
    # Explicit independent nonzero columns exercise the wide, fired schema.
    def row(j,i):
        pg,ps,n6,base,direct,W,D,Td,s,u=raw[i]
        return ph.blocks.Row(j,'pc'+str(i),i%5,2,True,True,0,1,1,3,pg,ps,
                        1.,0,True,s,n6,base,direct,0.5,W,D,Td,u)
    allrows=tuple(row(j,i) for j in range(3) for i in range(n))
    whole=ph.blocks.prepare(allrows)
    f=whole.blocks[0]
    ck('chosen block',(f.key,len(f.b2.x),len(f.b3.x),len(f.positions)),((0,'low','on'),5,10,n))
    return whole,allrows,raw
def run(n):
    ph=loadmods()
    np=ph.np
    t=clock()
    whole,rows,data=build(ph,n)
    prep=clock()-t
    counts=ph.schedule(n)
    ph.schedule_ok(counts,n)
    sample=tuple(int(x) for x in np.bincount(counts[0],minlength=n))
    full=(1,)*n
    ph.blocks.validate(whole,full)
    ph.blocks.validate(whole,sample)
    state=dict(layout=whole,full=full,w0=[])
    solve=state['solve']=nested(ph.paired,'solve',128,state)
    consumed=nested(ph.paired,'consumed',256,state)
    for key in ['propose','certify','gram','eigen_floor','project','norms']:mark(ph.plane,key)
    for key in ['execute','donor_start','accept','consume']:mark(ph.reduce,key)
    event('setup',n=n,array_sha=hashlib.sha256(data.tobytes()).hexdigest(),python=platform.python_version(),
          numpy=np.__version__,psutil=psutil.__version__,os=platform.system(),prepare_ns=prep,
          first=sample,**mem())
    for step,c in [('point',full),('first',sample)]:
        calls.clear();ns.clear();own.clear()
        hits=ph.plane.root.cache_info()
        before=mem()
        st=clock()
        a,b=solve(0,c)
        mid=clock()
        if step=='point':state['w0'].append((a.weights,b.weights))
        start_consume=clock()
        part,paths=consumed(0,c)
        end=clock()
        m=mem()
        cached=step=='first' and c==full
        ck(step+' solve and consume counts',(calls['execute'],calls['consume'],calls['accept']),
           (0,0,0) if cached else (2,1,2))
        ck(step+' mass + ordered support',(part.mass,part.key,part.missing),(n,(0,'low','on'),()))
        ck(step+' original paths',paths,(a.proof.path,b.proof.path))
        rh=ph.plane.root.cache_info()
        event('case',n=n,step=step,cached=cached,solve_ns=mid-st,consume_ns=end-start_consume,
              before=before,after=m,counts=dict(calls),inclusive_ns=dict(ns),exclusive_ns=dict(own),
              solve_cache=list(solve.cache_info()),consume_cache=list(consumed.cache_info()),
              root_hit_miss=[rh.hits-hits.hits,rh.misses-hits.misses],gap_over=part.gap_over,
              two=witness(a),three=witness(b),carried=bits([part.own,part.inherited,part.third,part.v]))
    # Only key accounting on the original deterministic schedule. No further solve or band work.
    freq=[tuple(int(x) for x in np.bincount(row,minlength=n)) for row in counts]
    def misses(k):
        lru=OrderedDict();m=0
        for c in [full]+freq:
            if c not in lru:
                m+=1
                if len(lru)==k:lru.popitem(last=False)
            lru[c]=0;lru.move_to_end(c)
        return m
    event('key_only',distinct=len(set(freq+[full])),draws=len(freq),
          isolated128=misses(128),isolated256=misses(256),**mem())
    whole.unchanged(rows)
    for p,h in ref.values():read(T/p,h)
    print('RESULT: PASS',flush=True)
if __name__=='__main__':
    n=int(sys.argv[1])
    ck('prefix',n in (2,4,8,16,32),True)
    run(n)
