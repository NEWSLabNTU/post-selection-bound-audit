"""New custody order only. Offline, in-memory synthetic channels and keys, no OS/worker launch."""
import csv,hashlib,io,json,sys,types,os
from pathlib import Path
from dataclasses import replace
from threading import Lock
import numpy as np
D=Path(__file__).resolve().parent
pins={"1800":["cl635_skills_release_active/DISPATCH_CHECK_DISCIPLINE_v4.md","32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd"],"6181":["wayformer_posttraining_ports/policy31/cl1206_7b/fit241/code/cl449/worker.py","15fae2748e3e7d8eca9c3548173cfa8780b8447680114ec9df48430373fe5c30"],"6185":["cl1330_keyan10/wf/WF241_RECEIPT_r2.md","612f6c8dcfa465b254dff36dfe5b93021344540810793d066f13be969196d9ce"],"6343":["cl1331_wf_nuplan_142/primary_29a/host_29h/edge_29h/29i/29n/ready_n/next_n/step_o/cg_single.py","7c33b337283449fda040972c7aa44bc34f882b60f4eaf7759802460784cc0ae6"],"6389":["cl_mainline_coord_resume_20261226/takeover/ASK_P09_CG_DEV_ONLY_29O_r3.md","b6b497b739a36c5590b3367bf5b02e11d7f61c362e175054b46e03121ef3d370"],"6391":["cl_mainline_coord_resume_20261226/takeover/records/owner_CG_real_29o.json","39c4ba35b2fdbea4eebca9f6c3c01a8ccd07cca00f8f484b446da900884b0760"],"6402":["wayformer_posttraining_ports/policy31/cl1206_7b/cl1330/cuda_review/REVIEW.tsv","3b06d5441f3112e182a81d92be3f8f06d164e9a53e352e8845a29f0e94f693b0"],"6411":["wayformer_posttraining_ports/policy31/cl1206_7b/pdiff_cuda_20261219/setB/cl449/realbind.py","4975fe41ac15c66761e4be6cf64dc85aceb9126fc5f4287f334b7968eb79bc48"],"6425":["cl1331_wf_nuplan_142/primary_29a/host_29h/edge_29h/29i/29n/ready_n/next_n/cg_ready_o/projection_ready.py","fee051490c9ec2d2f5fd190b4f039e9a72f46f77deca170643e7a1b9a4248e49"],"6426":["cl1331_wf_nuplan_142/primary_29a/host_29h/edge_29h/29i/29n/ready_n/next_n/cg_ready_o/reader_ready.py","504e2e98fbfd74314ac8bdc21422c184a58857ff966c95b240da140c9abf8571"],"6444":["cl1331_wf_nuplan_142/primary_29a/host_29h/edge_29h/29i/29n/ready_n/next_n/cg_ready_o/origin_ready.py","a5dc293c802ae266552aa62bbf9c5bdc384b84c07b833b522a3b98091a73717c"],"6470":["cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/29n/next_n/cg_ready_o/cg_supervisor_o.py","dcc37be53d382f88281427b37d72a8e2bce6462d5e7e572251a39f0f4b37c64d"],"6473":["cl1331_wf_nuplan_142/primary_29a/host_29h/edge_29h/29i/29n/ready_n/next_n/cg_ready_o/launch_ready.py","391a95bae8aeb1f44e6cd664db8fe697260d8298fc75eeec053f6d7a268f307e"],"6512":["wayformer_posttraining_ports/policy31/cl1206_7b/fit241/code/frozen/cl131/cl131/common.py","26b6cd53f62f0338f41668a4da7526b055c24b6fc907240e8dff84dce12211aa"],"6554":["cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/29n/next_n/cg_ready_o/joint_o/joint_o.py","05610f013af74f518b23c064309ba51ab123f14826b5964120e6e9cb240a48d5"],"6638":["cl_mainline_coord_resume_20261226/takeover/records/check_env_12849.txt","7b0bee5861fe50e06c6e1daa572f68e4fbe9b03863c803cce2281b4585fd7461"],"6644":["cl1331_wf_nuplan_142/primary_29a/host_29h/edge_29h/29i/29n/ready_n/next_n/cg_ready_o/joint_o/native_s0.py","a4e321441d83eb3bdaa1ad45d05885dd3095f6d8f005fe43a6b32df86e2b0094"],"6654":["cl1331_wf_nuplan_142/primary_29a/host_29h/edge_29h/29i/29n/ready_n/next_n/cg_ready_o/joint_o/access2/holder_o.py","a1a9b22ed961b8f53a3f356f794eff4b97eacd50ed66381e6283bb07aee56f6a"],"6818":["cl_mainline_coord_resume_20261226/takeover/CLAIMS_CG_DEV_SOURCE_ORDER_29O.txt","a874d62b8f46aa51a927f1c28e835ef7fbead9516950dc4ef74a5a918d256bf8"],"6819":["cl_mainline_coord_resume_20261226/takeover/CG_DEV_SOURCE_ORDER_29O.md","ba8a9efdb53f55c45d7f5d88a6fe45aad05c4d59e4b8a371c1ae79e207090988"],"6823":["cl1331_wf_nuplan_142/primary_29a/host_29h/edge_29h/29i/29n/ready_n/next_n/cg_ready_o/joint_o/origin2/source_batch.py","11d986dafe67467751b269399d5b97c3c1552a8f0fb0b4bede6773514e383a60"],"6824":["cl1331_wf_nuplan_142/primary_29a/host_29h/edge_29h/29i/29n/ready_n/next_n/cg_ready_o/joint_o/origin2/transfer_o.py","af1443ea3491bf287e35083db63f5e587ead0abea3b7b667eeff080347ac8019"],"6825":["cl1331_wf_nuplan_142/primary_29a/host_29h/edge_29h/29i/29n/ready_n/next_n/cg_ready_o/joint_o/origin2/child_o.py","3e716f2f3196689fe3bbf69330f983092a1f7746d1dfa6e2a940ecf756c5cd29"]}
def sha(b):return hashlib.sha256(b).hexdigest()
def tag(x):return sha(('fictional-'+str(x)).encode())
def eq(k,a,b):
    print(k,'observed',repr(a),'expected',repr(b),flush=True)
    if a!=b:raise AssertionError(k)
def signed():
    eq('script',sha(Path(__file__).read_bytes()),sys.argv[1])
    eq('plan',sha((D/'PLAN_ORIGIN.tsv').read_bytes()),sys.argv[2])
def check(i):
    file,pin=pins[str(i)]
    raw=Path(file).read_bytes()
    eq('C'+str(i),sha(raw),pin)
    return raw
def load(i):
    file=pins[str(i)][0]
    m=types.ModuleType(Path(file).stem)
    m.__file__=file
    sys.modules[m.__name__]=m
    exec(compile(check(i),file,'exec'),vars(m))
    return m
signed()
for n in (6818,6819,1800,6638,6512,6181,6185,6391,6389):check(n)
lines=check(6818).decode('utf-8-sig').splitlines()
eq('dispatch receipt',[lines[1],lines[-2],lines[-1]],
   ['draft sha256 after fill: '+pins['6819'][1],'flags: 0','RESULT: PASS'])
O=load(6444)
P=load(6425)
R=load(6426)
N=load(6644)
H=load(6654)
S=load(6470)
L=load(6473)
J=load(6554)
G=load(6343)
T=load(6824)
B=load(6823)
C=load(6825)
seeds=O.SEEDS
wire=O.canon
eq('installed identities',(C.joint_o is J,J.sup is S,J.launch is L,J.DevelopmentCursor is R.DevelopmentCursor,
                           H.Snapshot is N.Snapshot,C.holder_o is H),(True,)*6)
eq('schema',(S.COMMON,S.SYSTEM),(G.COMMON,G.PER_SEED))
old,rev=check(6411),check(6402)
base=O.references(old,rev)
eq('administrative only',(tuple(base),len({O.basis(i,base[i]) for i in base})),(seeds,3))
eq('original model/epoch/batch',[(base[s]['model']['model'],base[s]['model']['epoch'],
                                base[s]['batch']) for s in seeds],[('Wayformer',150,128)]*3)
eq('no activation in candidate',all(L.candidate(i,original_code=old,review_bytes=rev)['issue']
                                    is None for i in seeds),True)
refusals=[]
def deny(name,fn,reason):
    try:fn()
    except O.Stop as e:eq('reject '+name,str(e),reason)
    else:raise AssertionError(name+' did not stop')
    refusals.append(name)
deny('ordinary byte',lambda:O.references(old+b'!',rev),'source identity')
del base,old,rev
class In:
    def __init__(self,items):
        self.frames=list(items)
        self.closed=False
    def recv_bytes(self):
        if self.closed:raise AssertionError('after close')
        if not self.frames:raise EOFError()
        return self.frames.pop(0)
    def close(self):self.closed=True
class Out:
    def __init__(self):self.frames=[];self.closed=False
    def send_bytes(self,data):
        if self.closed or type(data) is not bytes:raise AssertionError('channel')
        self.frames.append(data)
    def close(self):self.closed=True
def fixture(size):
    # Build only the native fields consumed at capture. No group file, target labels or unlock.
    by={}
    for i in range(size):
        key=dict(recording_id='fake-rec'+str(i%40),anchor_us=i,center_id='fake')
        by[sha(wire(key)[:-1])]=key
    keys=tuple(sorted(by))
    days=tuple('fake-day'+str(i%40) for i in range(size))
    cached=[];roster=[]
    ev=io.StringIO()
    writer=csv.writer(ev,lineterminator='\n')
    writer.writerow('window_id vehicle_day city_stratum recording_id fold ego_speed_t0_mps N_w L_w replaceable'.split())
    for i,k in enumerate(keys):
        info=by[k]
        cached.append(dict(key=info,window_id=k,vehicle_day=days[i],slot_ids=['ego']+[None]*31,
                           candidate_ids=[],shard_sha256=tag('c'+k)))
        writer.writerow((k,days[i],'x',info['recording_id'],i%5,1,0,0,0))
        roster.append([k,days[i],'x',info['recording_id'],i%5,1.,0,[]])
    store=tag('unused store')
    history=wire(dict(schema='cl787-history-v1',K=31,slots=32,windows=cached,
                      bindings=dict(h5_sha256=store,window_manifest_sha256=tag('wm'),
                                    projection_sha256=tag('p'),source_sha256=tag('s'))))
    xx=io.BytesIO()
    np.save(xx,np.empty((0,43),dtype='<f4'),allow_pickle=False)
    common_docs={k:('fake-'+k).encode() for k in O.FILES}
    common_docs.update({'x_o.npy':xx.getvalue(),'eval_windows.csv':ev.getvalue().encode(),
                        'windows_index.csv':b'window_id,widx\n'})
    mem={k:sha(v) for k,v in common_docs.items()}
    common_docs.update(manifest=wire({k:dict(sha256=v) for k,v in mem.items()}),
                       folds=b'fake-folds',cache_index=history)
    common=dict(features=sha(common_docs['manifest']),folds=sha(common_docs['folds']),
                cache_index=sha(history),eval_list=mem['eval_windows.csv'],
                dev_store=store,group_map=tag('not opened'))
    action=dict(kind='S0',slot=-1,candidate=-1,object_id=None,candidate_id=None)
    src={};docs={};shards={};expected={}
    for i,s in enumerate(seeds):
        model=dict(checkpoint_sha256=tag(('ck',s)),model='Wayformer',epoch=150)
        head=wire(dict(schema='cl787-ledger-v1',K=31,slots=32,store='full',packing='formal',
                       batch_size=128,model=model,cache_sha256=sha(history)))
        f=io.BytesIO()
        xy=np.full((1,6,60,5),i+1,dtype='<f4')
        prob=np.array([[1,0,0,0,0,0]],dtype='<f4')
        np.savez(f,trajectory=xy,probability=prob,top1=np.zeros(1,dtype='<i2'))
        shards[s]=f.getvalue()
        sid=sha(shards[s])
        items=[dict(r,actions=[action],batches=[[0,1]],input_sha256=[tag('fake-S0')],shard_sha256=sid)
               for r in cached]
        idx=wire(dict(header_sha256=sha(head),windows=items))
        docs[s]=dict(common_docs,ledger_header=head,ledger_index=idx)
        src[s]=dict(shared=dict(common=common,members=mem,fold_counts=[]),model=model,
                    batch=128,historical_index=tag(('old',s)),system=dict(
                    checkpoint=model['checkpoint_sha256'],ledger_header=sha(head),ledger_index=sha(idx)))
        z=hashlib.sha256()
        chunk=np.zeros(18,dtype='<f8').tobytes()+xy[0,:,:30,:2].astype('<f8').tobytes()+prob[0].astype('<f8').tobytes()
        for k in keys:z.update(wire([k,0])+chunk)
        expected[s]=dict(columns=sha(wire(G.COLUMNS)),roster=sha(wire(roster)),projection=z.hexdigest())
    return keys,days,src,docs,shards,expected

# Two rows first. Exercise the real byte path with a known in-memory stand-in, no source.
small,_,src2,docs2,shards2,expected2=fixture(2)
s=seeds[0]
snap=N.Snapshot(s,O.basis(s,src2[s]),tag('tiny'),docs2[s],small,
      {k:(sha(shards2[s]),np.ones((6,30,2),dtype='<f4'),
          np.array([1,0,0,0,0,0],dtype='<f4'),0) for k in small},expected2[s])
tiny,frames=T.encode(snap,src2[s])
back=T.decode(In(frames),tiny,src2[s],s)
eq('small first',(len(frames),back.keys==small,back.projected[small[0]][1].flags.writeable),(14,True,False))
deny('missing frame',lambda:T.decode(In(frames[:-1]),tiny,src2[s],s),'short transfer')
deny('extra frame',lambda:T.decode(In(frames+(b'!',)),tiny,src2[s],s),'extra frame')
deny('wrong head',lambda:T.decode(In((frames[0]+b'!',*frames[1:])),tiny,src2[s],s),'manifest')
deny('wrong document',lambda:T.decode(In((frames[0],b'!',*frames[2:])),tiny,src2[s],s),'document transfer')
deny('wrong payload',lambda:T.decode(In((*frames[:-1],frames[-1]+b'!')),tiny,src2[s],s),'S0 transfer')
deny('wrong seed',lambda:T.decode(In(frames),tiny,src2[seeds[1]],seeds[1]),'commitment origin')
deny('extra field',lambda:T.encode(replace(snap,docs=dict(snap.docs,groups=b'forbidden')),src2[s]),'snapshot documents')

# Test-only ordinary reference provider, replacing external facts in fresh isolated test modules only.
keys,days,src,docs,shards,expected=fixture(2915)
code=b'invented administrative code'
review=b'invented administrative record'
def refs(x,y):
    if x is not code or y is not review:raise AssertionError('fixture mismatch')
    return src
N.references=B.references=C.references=H.references=refs
runtime=tag('fictional runtime')
batch='fictional-batch'
rows=tuple((s,'fictional-'+str(s),wire(['auth',s]),wire(['lease',s])) for s in seeds)
class Service:
    def __init__(self):
        self.rows=rows
        self.calls=[]
        self.documents=set()
        self.shardrefs=set()
        self.seen=[]
    def reserve_batch(self,context):
        self.calls.append('reserve')
        return self.rows
    def reserve_public_inputs(self,s,basis):
        if s!=seeds[len(self.seen)] or basis!=O.basis(s,src[s]):raise AssertionError('sequence')
        self.seen.append(s)
        self.calls.append('claim-'+str(s))
        self.s=s
        return tag(('generation',s))
    def document(self,g,name):
        k=(self.s if name.startswith('ledger_') else None,name)
        if k in self.documents or name not in docs[self.s]:raise AssertionError('extra document')
        self.documents.add(k)
        return docs[self.s][name]
    def shard(self,g,k,v):
        if (self.s,k) in self.shardrefs:raise AssertionError('second shard')
        self.shardrefs.add((self.s,k))
        return shards[self.s]
    def verified(self,g,k,v):return (self.s,k) in self.shardrefs and sha(shards[self.s])==v
    def attest(self,g,s,b,p,k):return g==tag(('generation',s)) and p==wire(expected[s]) and k==sha(wire(keys))
class Witness:
    def __init__(self,m):
        self.m=m;self.fail=None;self.meta={};self.events=[];self.ok=[];self.sent={}
    def preflight(self,c):
        self.m.calls.append('preflight')
        return self.fail!='preflight' and set(json.loads(c))==set('batch owner scope page program registration policy runtime sources'.split())
    def reservations(self,c,raw):
        self.m.calls.append('reservations')
        return raw==rows and self.fail!='reservations'
    def input_scope(self,c,claim,g):return g==tag(('generation',claim[0])) and self.fail!='generation'
    def same_document(self,claim,g,name,pin):return pin==sha(docs[claim[0]][name])
    def captured(self,c,claim,summary):
        self.m.calls.append('witness-'+str(claim[0]))
        x=json.loads(summary)
        self.meta[claim[0]]=summary
        return self.fail!='captured' and x['pins']==expected[claim[0]] and x['keys_sha256']==sha(wire(keys))
    def projections(self,c,entries):
        self.m.calls.append('all')
        return len(self.meta)==3 and tuple(v for _,v in entries)==tuple(self.meta.values()) and self.fail!='all'
    def bindings(self,c,entries,bindings,plan):
        self.m.calls.append('tickets')
        return self.fail!='tickets' and len(bindings)==3 and tuple(self.meta)==seeds
    def previous(self,address,prev):
        s=json.loads(address)['seed']
        return self.fail!='previous' and tuple(self.ok)==seeds[:seeds.index(s)]==tuple(k for k,p in prev)
    def release(self,address,summary,endpoint):
        s=json.loads(address)['seed']
        if self.fail=='release' or summary!=self.meta[s]:return False
        self.sent[address]=summary
        return True
def create():
    provider=Service()
    witness=Witness(provider)
    return B.Batch(original_code=code,review_bytes=review,batch=batch,runtime=runtime,
                   keeper=provider,witness=witness),provider,witness
for label,error in [('preflight','capabilities'),('reservations','prior evidence'),('generation','source occupation')]:
    candidate,keeper,witness=create()
    witness.fail=label
    deny(label,candidate.prepare,error)
    eq(label+' no documents',(len(keeper.documents),len(keeper.shardrefs)),(0,0))
    deny(label+' no restart',candidate.prepare,'custody stage')
for label,change,error in [('missing receipt',rows[:2],'batch occupation'),
        ('order',rows[::-1],'ordered new issues'),
        ('reuse',(*rows[:2],(rows[2][0],rows[2][1],rows[0][2],rows[2][3])),'prior uniqueness'),
        ('authority as reservation',((*rows[0][:3],rows[0][2]),*rows[1:]),'prior uniqueness'),
        ('altered raw',((*rows[0][:3],rows[0][3]+b'!'),*rows[1:]),'prior evidence')]:
    candidate,keeper,witness=create()
    keeper.rows=change
    deny(label,candidate.prepare,error)
    eq(label+' no source',keeper.seen,[])

owner,keeper,witness=create()
original_build=B.binding
def checked_binding(*args):
    if 'all' not in keeper.calls:raise AssertionError('binding before review')
    keeper.calls.append('binding')
    return original_build(*args)
B.binding=checked_binding
output=owner.prepare()
eq('real capture fixture order',keeper.calls,['preflight','reserve','reservations',
    'claim-20261006','witness-20261006','claim-20261007','witness-20261007',
    'claim-20261008','witness-20261008','all','binding','binding','binding'])
eq('logical synthetic source work',(len(keeper.documents),len(keeper.shardrefs),len(keys)),(16,8745,2915))
eq('per-seed shard count',[sum(i==s for i,k in keeper.shardrefs) for s in seeds],[2915]*3)
for ((s,issue,raw),(_,_,auth,slot)) in zip(output,rows):
    v=G._validate_binding(raw,s,dict(keys=keys,day=days,**expected[s]),
                          dict(profile='BOUND_DEV',program=O.ENGINE,runtime=runtime))
    eq('member original layout '+str(s),(len(v['common']),len(v['system']),v['system']['authorization']==sha(auth),
       v['system']['reservation']==sha(slot),S.wire(v)==raw),(12,6,True,True,True))
# The following fault fixtures use the already checked fictional frames, never a second capture.
B.binding=original_build
real_capture=N.capture
def simulated_held(*,seed,keeper,**kw):
    keeper.reserve_public_inputs(seed,O.basis(seed,src[seed]))
    commitment,frames=owner._queue[seed]
    return T.decode(In(frames),commitment,src[seed],seed)
N.capture=simulated_held
for failure,reason in [('all','all projections'),('captured','projection evidence')]:
    copy,service,w=create()
    w.fail=failure
    deny('no proof '+failure,copy.prepare,reason)
    eq('no binding '+failure,(hasattr(copy,'_bindings'),len(service.shardrefs)),(False,0))
N.capture=real_capture
def plan():
    return S.Plan(batch,'BOUND_DEV',runtime,tuple(S.Ticket(s,i,sha(b)) for s,i,b in output),
                  S.Root(H.ADMIN,7,11),S.Root(H.PRIVATE,7,12))
q=plan()
# Each further rejection uses a fresh *state fixture*, not a retry or source re-acquisition.
def prior(state='PENDING'):
    copy,service,w=create()
    w.meta=witness.meta.copy()
    copy._queue=owner._queue.copy()
    copy._state=state
    copy._bindings=output
    copy.entries=owner.entries
    copy._plan=q
    copy._plan_raw=T.plan_bytes(q)
    return copy,w
for label,wrong in [('mixed batch',replace(q,batch='not same batch')),
                    ('ticket hash',replace(q,tickets=(replace(q.tickets[0],expected_sha256=tag('other')),*q.tickets[1:])))]:
    p,w=prior()
    deny(label,lambda:p.accept(wrong),'final tickets')
p,w=prior()
w.fail='tickets'
deny('missing approval',lambda:p.accept(q),'independent ticket check')
deny('failed acceptance spent',lambda:p.accept(q),'custody stage')
s=seeds[0]
pid=os.getpid()+10000
for label,fault,n,who,error in [('order',None,seeds[1],pid,'isolated target'),
         ('parent',None,s,os.getpid(),'isolated target'),('previous','previous',s,pid,'predecessors'),
         ('release','release',s,pid,'child release')]:
    p,w=prior('READY')
    w.fail=fault
    out=Out()
    deny('dispatch '+label,lambda:p.deliver(n,who,out),error)
    eq(label+' no bytes',(len(out.frames),out.closed),(0,True))
    deny('spent '+label,lambda:p.deliver(s,pid,Out()),'custody stage')
p,w=prior('READY')
p._delivered=[(seeds[0],pid)]
deny('pid reused',lambda:p.deliver(seeds[1],pid,Out()),'isolated target')
p,w=prior('READY')
p._delivered=[(seeds[0],pid)]
deny('previous not closed',lambda:p.deliver(seeds[1],pid+1,Out()),'predecessors')
p,w=prior()
deny('before plan',lambda:p.deliver(s,pid,Out()),'custody stage')
eq('accepted by independent fixture',owner.accept(q),True)
class Attestor:
    def __init__(self,grants):
        self.grants=grants
        self.spent=False
    def consume(self,address,receiver):
        if self.spent:return None
        self.spent=True
        self.address=address
        return self.grants.get(address)
    def received(self,address,summary):return address==self.address and self.grants[address]==summary
calls=[]
def boundary(plan,seed,**kw):
    port=kw['port']
    eq('same Port '+str(seed),(type(port) is H.Port,port.seed,kw['audit_source'].__self__ is port,
             port.stream is None,port.reader is None,port.snap.pins==expected[seed],port.snap.keys==keys,
             port.snap.docs==docs[seed]),(True,seed,True,True,True,True,True,True))
    eq('only this member '+str(seed),float(port.snap.projected[keys[0]][1][0,0,0]),float(seeds.index(seed)+1))
    calls.append(seed)

for n,(s,issue,raw) in enumerate(output):
    who=pid+n
    C.os=types.SimpleNamespace(getpid=lambda:who)
    out=Out()
    eq('deliver '+str(s),owner.deliver(s,who,out),True)
    eq('one endpoint '+str(s),(out.closed,len(out.frames),s in owner._queue),(True,14,False))
    address=T.target(q,s,who,raw)
    grants={address:witness.sent[address]}
    opts=dict(original_code=code,review_bytes=review,binding_bytes=raw)
    if n==0:
        deny('no child grant',lambda:C.receive_one(q,s,receiver=In(out.frames),attestor=Attestor({}),**opts),'child grant')
        alt=dict(json.loads(grants[address]),generation=tag('different'))
        deny('wrong generation',lambda:C.receive_one(q,s,receiver=In(out.frames),
             attestor=Attestor({address:wire(alt)}),**opts),'member origin')
        deny('cross binding',lambda:C.receive_one(q,s,receiver=In(out.frames),attestor=Attestor(grants),
             **dict(opts,binding_bytes=output[1][2])),'member binding')
    recv=In(out.frames)
    gate=Attestor(grants)
    held=C.receive_one(q,s,receiver=recv,attestor=gate,**opts)
    bound=H.bind(snapshot=held,expected_sha256=q.tickets[n].expected_sha256,
                 authority=object(),dev=object(),proof=object(),**opts)
    boundary(q,s,port=bound,audit_source=bound.audit_source)
    eq('drained and closed '+str(s),(recv.closed,len(recv.frames)),(True,0))
    deny('no second grant '+str(s),lambda:C.receive_one(q,s,receiver=In(out.frames),attestor=gate,**opts),
         'child grant')
    witness.ok.append(s)
eq('boundary reached only',calls,list(seeds))
deny('spent batch',lambda:owner.deliver(seeds[-1],pid+3,Out()),'custody stage')
eq('no source reread',(len(keeper.documents),len(keeper.shardrefs)),(16,8745))
print('Refusals',len(refusals),refusals)
for i in pins:check(i)
signed()
print('PASS synthetic custody order to bound Port only. No deployment, true credential, real input, IPC, fit, scoring, seal or site.')
