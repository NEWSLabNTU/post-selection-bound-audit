from pathlib import Path
import sys,hashlib,json,re
src=Path(__file__).resolve()
home=src.parent.parent
root=home.parents[3]
mt=home.parent
rec=home/'records'
rec.mkdir(exist_ok=True)
out=(rec/(src.stem+'.txt')).open('x',encoding='utf8')
def say(*x):print(*x,file=out,flush=True)
def sha(x):return hashlib.sha256(x).hexdigest()
def ck(name,a,b):
    say(name,'observed',a,'expected',b)
    if a!=b:raise SystemExit(2)
ck('script',sha(src.read_bytes()),sys.argv[1])

from dataclasses import replace
from types import ModuleType
import inspect,io
import numpy as np
from zipfile import ZipFile, ZIP_DEFLATED, ZIP_STORED

path=home/'speed27.py'
pin_code='40d4044f6ed4c6001d7718afef8bfa6860f496820e91ad359cbb3c7c5e4eafb0'
prog=path.read_bytes()
ck('candidate',sha(prog),pin_code)
s=ModuleType('speed27_candidate')
s.__file__=str(path)
exec(compile(prog,str(path),'exec'),s.__dict__)
post=s.post_module()
ck('post path',post.__file__,str(mt/'postjoint_pc_1227'/'post27.py'))
ck('post bytes',sha(Path(post.__file__).read_bytes()),s.POST_SHA)
ck('grouping inputs',tuple(inspect.signature(post.partition).parameters),('roster',))
def refuse(tag,fn,expect):
    observed='UNEXPECTED SUCCESS'
    try:fn()
    except s.Halt as e:observed=str(e)
    ck('negative '+tag,observed,expect)
def wire(x):
    return json.dumps(x,ensure_ascii=False,separators=(',',':')).encode('utf8')
def token(x):
    return sha(str(x).encode('utf8'))
def wfold(w):
    return int.from_bytes(hashlib.sha256(b'womd-fold-v1|'+w.encode('utf8')).digest(),'big')%5
def new_trip(x,y=0.,valid=True,style=0,dtype='<f4',junk=15.):
    a=np.full((32,21,39),junk,dtype=dtype)
    a[0,19,:2]=(0,0)
    a[0,20,:2]=(1,0)
    a[0,20,35:37]=[x,y]
    v=np.zeros((32,21),bool)
    v[0,19:21]=[True,valid]
    stream=io.BytesIO()
    with ZipFile(stream,'w',compression=ZIP_DEFLATED if style%2 else ZIP_STORED) as z:
        for field,arr in ((s.TRAJ,a),(s.MASK,v)):
            pack=io.BytesIO()
            np.save(pack,np.asfortranarray(arr) if style>=2 else arr,allow_pickle=False)
            with z.open(field,'w',force_zip64=True) as f:f.write(pack.getvalue())
        z.writestr('unused.npy',b'never a NumPy array')
    return stream.getvalue()
def one(raw):
    return s.history(('test','fixed',sha(raw)),('fixed',raw))
# 55 explicitly fabricated windows, eleven per outer fold in interleaved, unsorted order.
bins=[[] for _ in range(5)]
i=0
while min(map(len,bins))<11:
    i+=1
    w='例-'+str(i)
    g=bins[wfold(w)]
    if len(g)<11:g.append(w)
keys=tuple(bins[a][j] for j in range(11) for a in [3,1,4,0,2])
n=len(keys)
values=(0.,0.,1/32,1/32,1/16,1/8,1/4,1/2,1.,2.,5.)
speed=np.repeat(values,5).astype(np.float64)
eligible=np.repeat(np.arange(11)<10,5)
items=[]
packets=[]
for j,(k,x) in enumerate(zip(keys,speed)):
    path0='w/'+token(k)[:24]+'.npz'
    b=new_trip(3.,4.,style=j%4,junk=j) if x==5 else new_trip(x,style=j%4,junk=j)
    items.append(dict(sha256=sha(b),meta=dict(skip=['{],',None],window_id=k),file=path0))
    packets.append((path0,b))
blob=wire(dict(unused=['escape\\',None,{'discard':True}],windows=items))
base=s.Parent(sha(blob),sha(wire(keys)),token('bound-index'),token('approved-root'),n)
rows=s.manifest(base,blob,post)
ck('original all member names and pinned ordered IDs',tuple((t[0],t[1]) for t in rows)==tuple(zip(keys,(x[0] for x in packets))),True)
ck('all decoded float64 speeds in given order',np.array_equal([s.history(a,b) for a,b in zip(rows,packets)],speed),True)
refuse('manifest changed',lambda:s.manifest(base,blob+b' ',post),'manifest-sha')
refuse('manifest bytes fail before JSON',lambda:s.manifest(base,b'broken',post),'manifest-sha')
new=wire(dict(windows=items[::-1]))
refuse('valid different manifest, same order witness',lambda:s.manifest(replace(base,manifest=sha(new)),new,post),'key-order')
refuse('window order',lambda:s.history(rows[0],packets[1]),'source-order')
refuse('identically shaped member exchange',lambda:s.history(rows[0],(packets[0][0],packets[5][1])),'member-sha')
refuse('wrong digest before ZIP',lambda:s.history(rows[0],(packets[0][0],b'broken')),'member-sha')
refuse('mutable bytes',lambda:s.history(rows[0],(packets[0][0],bytearray(packets[0][1]))),'member-sha')
for a in range(4):
    ck('C/F stored/deflate '+str(a),one(new_trip(3.,-4.,style=a)),5.)
ck('binary32 to binary64 before hypot',one(new_trip(.1,.2)),float(np.hypot(float(np.float32(.1)),float(np.float32(.2)))))
ck('arbitrary non-selected history',one(new_trip(3.,4.,junk=float('nan'))),5.)
refuse('current invalid, previous valid',lambda:one(new_trip(3.,4.,False)),'current-invalid')
refuse('non-finite component',lambda:one(new_trip(float('nan'))),'current-nonfinite')
refuse('foreign dtype',lambda:one(new_trip(3.,dtype='<f8')),'npy-layout')
# Independent non-history receipt buffers, authored here. No old data or old test.
def make_case(k):
    role=s.CASES[k]
    seed_list=s.SEEDS[:1] if k<2 else s.SEEDS
    records={}
    entries=[]
    for seed in seed_list:
        label=role+'_'+str(seed)
        origin=token('source '+label)
        name='F_acted_2' if k==1 else 'F_acted'
        h=dict(source=origin,gate={'pass':True},seed=seed,arm=name,index=base.index,version=1,
               order_sha256=base.order,arrays=[['replaceable',[n]]])
        data=wire(h)+b'\n'+eligible.astype('<f8').tobytes()
        entry=s.Entry(seed,0,0,'gate passed','F ACCEPTED, C accepted',0,'none',0,token('exit '+label),origin,name,sha(data))
        records[seed]=data
        entries.append(entry)
    projection=s.Case(role,s.ROOTS[k],token('release '+role) if k<2 else s.RUN1,
        base,token('admin '+role),s.MADE_CODE if k<2 else token('programs'),token('design '+role),(0,0,0),0,tuple(entries))
    return projection,records
cases,acts=zip(*(make_case(k) for k in range(3)))
reference=tuple(s.fingerprint(x) for x in cases)
def fresh():
    return s.Flow(base,reference)
def independent(z):
    f=np.array([wfold(w) for w in keys])
    cuts=[]
    for k in range(5):
        u=sorted(z[eligible&(f!=k)])
        def cut(q):
            i,r=divmod((len(u)-1)*q,10)
            return (u[i]*(10-r)+u[min(i+1,len(u)-1)]*r)/10
        cuts.append(tuple(cut(q) for q in range(1,10)))
    return f,cuts,np.array([sum(t>=c for c in cuts[k]) for t,k in zip(z,f)])
visits=[]
def pull():
    visits.append('manifest')
    def seq():
        for item in packets:
            visits.append('packet')
            yield item
    return blob,seq()
def perform(k,x,group,m,seeds,binding):
    f,own,layer,cuts,splits=x.partition(group)
    f0,cs,ls=independent(speed)
    ck('folds '+str(k),np.array_equal(f,f0),True)
    ck('replaceable, not all '+str(k),np.array_equal(own,eligible),True)
    ck('cut grid independently sorted '+str(k),np.allclose(cuts,cs,rtol=0,atol=1e-14),True)
    ck('third cut each fold '+str(k),[c[2] for c in cuts],[1/32]*5)
    ck('all layers right '+str(k),np.array_equal(layer,ls),True)
    ck('P10 low and fixed low '+str(k),(int(splits['P10'].sum()),int(splits['near_stationary'].sum())),(10,20))
    ck('tied third cut right '+str(k),set(layer[speed==1/32].tolist()),{3})
    ck('immutable vectors '+str(k),[a.flags.writeable for a in (group.v0,group.folds,group.own)],[False]*3)
    if k==0:
        # Supplied independently from the hand-set positions (1 - 0) / 0.1.
        alternative=np.full(n,10.,dtype=np.float64)
        other=x.partition(replace(group,v0=alternative))
        ck('last-two position definition changes layers',np.any(layer!=other[2]),True)
        ck('last-two speed changes both groupings',tuple(int(v.sum()) for v in other[-1].values()),(0,0))
        shifted=group.v0.copy()
        shifted[f==2]+=20
        ck('altering held fold cannot train it',x.partition(replace(group,v0=shifted))[3][2],cuts[2])
        ck('including nonreplaceable changes cuts',np.array_equal(x.partition(replace(group,own=np.ones(n,bool)))[3],cuts),False)
    ck('phase metadata '+str(k),(m,seeds,binding),('pre06' if k<2 else 'three',s.SEEDS[:1] if k<2 else s.SEEDS,reference[k]))
    visits.append('review '+str(k))
    return s.Checkpoint(s.CASES[k],binding,token('independent review '+str(k)),m,seeds,'passed')
def feed(flow,k,case=None,source=None,affirm=True,db=None):
    def act(e):
        visits.append('acted '+str(k))
        return (acts[k] if db is None else db)[e.seed]
    def review(*arg):return perform(k,*arg)
    def accept(z):
        visits.append('confirm '+str(k))
        return affirm and z.review_pin==token('independent review '+str(k))
    return flow.stage(cases[k] if case is None else case,source if source is not None else (pull if k==0 else None),act,review,accept)
flow=fresh()
for k in range(3):
    ck('single staged route '+str(k),feed(flow,k),'accepted')
ck('approved per-stage usage',visits,['acted 0','manifest']+['packet']*55+['review 0','confirm 0','acted 1','review 1','confirm 1']+['acted 2']*3+['review 2','confirm 2'])
ck('final release of speed references',flow.shared,None)
refuse('no replay',lambda:feed(flow,2),'retired')
visits.clear()
refuse('no prior rehearsal',lambda:feed(fresh(),2),'case')
refuse('wrong rehearsal',lambda:feed(fresh(),1),'case')
refuse('independent pin changed',lambda:feed(fresh(),0,replace(cases[0],administrative=token('other'))),'case-pin')
refuse('root switched',lambda:feed(fresh(),0,replace(cases[0],root=s.ROOTS[1])),'case')
bad=replace(cases[0],entries=(replace(cases[0].entries[0],exit_rc=1),))
refuse('authentic nonzero exit',lambda:feed(s.Flow(base,(s.fingerprint(bad),*reference[1:])),0,bad),'case-exit')
bad2=replace(cases[0],entries=cases[2].entries)
refuse('pretend extra 07 and 08',lambda:feed(s.Flow(base,(s.fingerprint(bad2),*reference[1:])),0,bad2),'seed-list')
ck('no member access on failed identity',visits,[])
refuse('other same-shape support buffer',lambda:feed(fresh(),0,db=acts[1]),'acted-sha')
short=fresh()
feed(short,0)
refuse('missing blank',lambda:feed(short,2),'case')
repeat=fresh()
feed(repeat,0)
refuse('extra history pass',lambda:feed(repeat,1,source=pull),'source-repeat')
missing=fresh()
feed(missing,0)
refuse('no independent acknowledgement',lambda:feed(missing,1,affirm=False),'unconfirmed')
refuse('no formal route after missing acknowledgement',lambda:feed(missing,2),'retired')
ck('no formal getter in negative tests',visits.count('acted 2'),0)
ck('candidate after',sha(path.read_bytes()),pin_code)
ck('post after',sha(Path(post.__file__).read_bytes()),s.POST_SHA)
ck('after',sha(src.read_bytes()),sys.argv[1])
say('LIMIT synthetic history and administrative projections only. No opening authority, no previous test run, no station, no data.')
say('RESULT: PASS')
