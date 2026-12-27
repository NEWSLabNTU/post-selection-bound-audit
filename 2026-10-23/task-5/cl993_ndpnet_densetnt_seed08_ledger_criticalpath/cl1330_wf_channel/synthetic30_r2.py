"""Local WSL only, no network or real grant. Both simulated endpoints use tmpfs.
Original pc22/run01 synthetic history and synthetic probe ledgers. No new forward.
"""
import hashlib, io, json, os, resource, sys, tempfile, threading, time, types
from pathlib import Path
from copy import deepcopy
assert __debug__ and sys.flags.isolated and sys.dont_write_bytecode
resource.setrlimit(resource.RLIMIT_CORE,(0,0))
os.environ.update(CUDA_VISIBLE_DEVICES='',OPENBLAS_NUM_THREADS='1',OMP_NUM_THREADS='1')
D=Path(__file__).resolve().parent
Q=D.parents[1]/'wayformer_posttraining_ports/policy31/cl1206_7b/cl1330'
PC=Q/'split/pc22'
A=PC/'sources/site241'
B=Q/'mig142_pc_r1/site142_r2'
R=PC/'run01'
M=R/'modules'
def H(b):
    return hashlib.sha256(b).hexdigest()
def check(p,h):
    b=p.read_bytes()
    assert H(b)==h,p.name
    return b
def log(*x):
    print(*x,flush=True)
def digest(x):
    return H(x.encode())

pins={
    D/'channel30.py':'e518337a519d60bf74a26d4899869eae9ea76bcba1f99ff636f50b7f32b538a8',
    D/'relay30.py':'59c01fe848eea63cc17f7cb8e002cf8316e0019a8a2e84a98131c71ebb2d11f1',
    A/'attach241.py':'f111a1cb17a03967637c5481a561c12854a5258bf2d80a3720dea26a43cfa527',
    B/'attach142.py':'7faead7c1ee838394f67381e432df84890876c876c39bc14d44964ab24908549',
    B/'port30_142.py':'3faec580ab6496691a31374b6bdc52795ce50e1e616887c85a2dc87b2bcb2af5',
    B/'endpoint142.py':'9de46c6512681c5d91de620d12bc5e4b4abb2e13520026bac397777dd62bfbb9',
    A/'link30c/bind241_r4.py':'c38d711f5d775dafbabe69bf4f2e966e807ae2de2002b06b976508723f685f2f',
    A.parent/'port241.py':'7411a9f0467dcf92ea7fc7315f9eebea783060161dd67adca83b0b912c911419',
    A.parent/'reference241.py':'b8e96f57db5dd40f6acb5bb91b0cf5bea4da774eb887ae2eacc7b35c53c70b98',
    PC/'keys241.py':'af3ed499bc1367abe868ebb37b9287c1bc59c5818c27c83fc5f9871dd8ce34cd',
    PC/'receive.py':'e219a97b2543d74b7c6a04a8ae257966948a8179862ab3ee3ec905a36f28bd54',
    PC/'return_bridge.py':'1f371df1a8d78c3786f05bfd3818572882dc9ef96403023168613aeee932b1ee',
    PC.parent/'split.py':'7f2121a5217c4adacd0ff6788b01dd2a6c918db0da06f6feaa38a25b0a9552f3',
    R/'modules.json':'cb8a5f35eb19711a2938b87f95694fa7d51fc868ce22e8b514573687c6b13223',
    PC/'check01/summary.json':'b002838be257fac53da0da35197e896892ab0a6cb9960b29e3c3296ea03ec521',
    R/'project.json':'85e10768a780ff7894901816683f2ec0977f73b16d7db828208dd3c831c254f3',
    R/'s20261006.json':'78b887ddac0e9f7a5b0370ff46b0366af05535e183cd04ab6d018d24145409ca',
    R/'s20261007.json':'84b170a5670dc74ad61aa457fe652ec0adbc825815f25aedfa7374cf9254ee25',
    R/'s20261008.json':'2b209832e968423e8777ddf8a24b3dbd16777a537b0b49acfa84053352f75a4e'}
for f,h in pins.items(): check(f,h)
def load(p):return json.loads(check(p,pins[p]))
mods=load(R/'modules.json')
for name,h in mods.items():check(M/name,h)
sys.path[:0]=list(map(str,(D,A,A/'link30c',B,A.parent,PC,PC.parent,M)))
# No torch is installed in local WSL. Fail on ANY use; only the unused adapter import needs a name.
sys.modules['torch']=types.ModuleType('torch')
import relay30 as r, channel30 as c, split as s, receive as rx
import attach241,attach142,forward142,control04,bind241_r4,endpoint142
from wfledger import history
from wfledger.preflight import verify_cache_against_ledger
from cryptography.exceptions import InvalidTag, InvalidSignature

base=load(R/'project.json')
real=load(PC/'check01/summary.json')
assert real['authority'] is False and real['scope']=='PC_SYNTH_ONLY'
pp=base['project']
inv=base['inventory']
assert s.canonical_hash(mods)==inv
stages=r.STAGES
assert stages==s.PHASES[2:6]
expected={x['stage']:x for x in [real['project']]+real['receipts']}
samples={k:load(R/(k+'.json')) for k in stages[1:]}
assert all(t['remote']['model']['model']=='PC_SYNTHETIC_PROBE' and
           s.canonical_hash(t['remote'])==t['done'] for t in samples.values())
cache=history.load_cache_index(R/'a/cache',pp['cache_sha256'])
manifest=s.cache_members(cache,pp['cache_sha256'])
assert s.project_pin(base['a'],cache)==pp and pp['windows']==101
log('PASS pinned PC fixtures',len(pins),'and',len(mods),'modules. No real SSH, release, torch, or GPU.')

class Context:
    def __init__(self,root):
        self.root=root
    def save(self,k,data):
        assert '/' not in k
        p=self.root/(k+'.json')
        rx.write_once(p,rx.encode(data))
        return rx.ref(p)
    def read(self,pin):
        p=Path(pin['path'])
        assert p.resolve().parent==self.root
        return rx.checked(p,pin['sha256'])
    def bound(self,p):
        assert self.root in p.parents and p.resolve(strict=True)==p
        return rx.ref(p)
    def file(self,pin):
        p=Path(pin['path'])
        assert self.bound(p)['sha256']==pin['sha256']
        return p
    def output(self,p):
        assert p.resolve().parent==self.root
        return json.loads(p.read_bytes())
    @staticmethod
    def digest(p):return H(p.read_bytes())

def endpoint_fixture(ctx,prior):
    # No conversion, held-out build, or protected projection. Only pinned mock history.
    p=prior['project']
    assert s.project_pin(p,history.load_cache_index(ctx.root/'cache',p['cache_sha256']))==pp
    return p

def seed_fixture(ctx,seed,p,result):
    # Replace physical model and GPU identity with the exact previously approved PC probe.
    info=samples['s'+str(seed)]
    assert result['model']==info['remote']['model'] and result['gpu']=='SYNTH_CPU_ONLY'
    tag='s'+str(seed)
    actual=dict(rx.ref(ctx.root/(tag+'.controls.json')),input_preflight=p['preflight'])
    assert actual['sha256']==result['controls']['sha256']
    ledger=control04.recheck04(ctx.root/tag,info['pins']['INDEX'],'formal',ctx.root/'cache',
                             pp['cache_sha256'],actual,expected_model=result['model'],tool=inv)
    if ctx.root.name=='241':
        counts=verify_cache_against_ledger(ctx.root/'cache',ctx.root/tag,info['pins']['INDEX'])
        assert len(counts)==101 and sum(counts.values())==10952
        for row in ledger.windows:
            assert len(ledger.read_predictions(row)[0])==counts[row['window_id']]
    return ledger

forward142.recheck_projection=endpoint_fixture
forward142.recheck_seed=seed_fixture
forward142.PIN142=dict(host='SYNTH_HOST',mig_uuid='SYNTH_CPU_ONLY')

def setup(home):
    assert home.parent==Path('/dev/shm')
    contexts={}
    for host in r.HOSTS:
        root=home/str(host)
        root.mkdir(mode=0o700)
        contexts[host]=Context(root)
    a,b=contexts.values()
    a.config=dict(sources=mods,peer=dict(host='arm-a100',mig_uuid='SYNTH_CPU_ONLY',sources=mods,
                  models={k[1:]:v['remote']['model'] for k,v in samples.items()}))
    b.config=dict(forward142.PIN142,sources=mods)
    def copy(origin,target,name,h):
        out=target/name
        out.parent.mkdir(exist_ok=True)
        rx.write_once(out,check(origin/name,h))
    for name,h in manifest.items():copy(R/'a',a.root,name,h)
    proj=deepcopy(base['a'])
    for k,n in [('common','common_windows'),('comparison','comparison'),('preflight','inputs')]:
        name=n+'.json'
        copy(R/'a',a.root,name,proj[k]['sha256'])
        proj[k]=rx.ref(a.root/name)
    pre=a.read(proj['preflight'])
    for name,h in [('SPEED_WINDOWS.json',pre['speed_sha256']),('B10_ORDERS.json',pre['orders_sha256'])]:
        copy(R/'a',a.root,name,h)
    for tag,info in samples.items():
        members=rx.ledger_map(R/'b',int(tag[1:]),cache,pp['cache_sha256'],info['pins'])
        assert s.canonical_hash(members)==expected[tag]['manifest']==info['members']
        for name,h in members.items():copy(R/'b',b.root,name,h)
    return contexts,proj

def rows(prev):
    return [(k,s.PHASE_HOST[k],inv,prev[k]) for k in s.PHASES if k in prev]

def make(stage,label):
    return r.spec(stage,pair=digest('SYNTH-ONLY-'+label+stage),item13_sha256=base['tag'],
                  inventory_sha256=inv,link=expected[stage]['link'],files=expected[stage]['files'],
                  limit_bytes=expected[stage]['bytes'],expires_ns=time.time_ns()+300*10**9)

def pipe():
    rd,wr=os.pipe()
    return os.fdopen(rd,'rb',buffering=0),os.fdopen(wr,'wb',buffering=0)

class Job:
    def __init__(self,h,fn):
        self.stdout,self.writer=pipe()
        self.reader,self.stdin=pipe()
        self.stderr=io.BytesIO()
        self.exc=None
        def run():
            try:
                with self.reader,self.writer:
                    fn(h,self.reader,self.writer)
            except BaseException as exc:
                self.exc=exc
        self.task=threading.Thread(target=run,daemon=True)
        self.task.start()
    def wait(self,timeout):
        self.task.join(timeout)
        assert not self.task.is_alive()
        return int(self.exc is not None)

def execute(contexts,proj,stage,prior,links):
    spec=make(stage,'ok')
    seals={}
    ppins={str(h):digest('SYNTH-'+stage+str(h)) for h in r.HOSTS}
    def prepare(h):
        ctx=contexts[h]
        vals={'build':{},'compare':{'comparison':proj['comparison']},'project':proj}
        if h==142 and stage!='project':
            vals['project']=ctx.output(ctx.root/'project142.json')
        for k in prior:
            if k in samples:vals[k]=samples[k]['remote']
        phase=('send_' if h==spec['sender'] else 'receive_')+('history' if stage=='project' else stage)
        a=ctx.permit=dict(scope='Wayformer-nuPlan-7b',phase=phase,attempt=1,truth_join=False,
          accepted_comparison=pp['comparison_sha256'],prior=prior,item13_sha256=base['tag'],inventory_sha256=inv,
          transfer_limit_bytes={stage:spec['limit_bytes']},transfer_links=dict(links,**{stage:spec['link']}),
          transfer_acks={k:rx.ref(ctx.root/(k+'.ack')) for k in links})
        return vals
    vals={h:prepare(h) for h in r.HOSTS}
    owner=types.SimpleNamespace()
    station=bind241_r4.Station241(owner,spec)
    # pc22 has only a synthetic prior hash, no actual project.done or registrar.
    bind241_r4.pin241=lambda ctx:s.project_pin(proj,history.load_cache_index(ctx.root/'cache',pp['cache_sha256']))
    offer142=endpoint142.prepare(contexts[142],stage,pair=spec['pair'],files=spec['files'],expires_ns=spec['expires_ns'])
    pubs=[station.public,offer142.public]
    session=r.pair_sha(spec,*pubs)
    def endpoint(h,rd,wr):
        ctx=contexts[h]
        phase=ctx.permit['phase']
        prefix=rows({k:v for k,v in prior.items() if k!=stage})
        def commit_private(name,ack,v):
            assert name==stage and ack==expected[stage] and v['ack_sha256']==H(rx.encode(ack))
            assert h not in seals
            assert ctx.read(ctx.save('private_ack_'+stage,ack))==ack
            receipt=ctx.save('receipt_'+stage,v)
            seals[h]=ctx.read(receipt)
            assert seals[h]==v
            return ack
        if h==142:
            ack=endpoint142.complete(ctx,vals[h],offer142,public241=pubs[0],approved_pair_sha=session,
                rx=rd,tx=wr,authenticated_rows=prefix,project_pin=pp,commit_private=commit_private)
        else:
            grant=types.SimpleNamespace(phase=phase,peer_public=pubs[1],pair_sha256=session,
                inventory=inv,permit=ppins['241'],permit_pins=ppins,authenticated_rows=prefix,rx=rd,tx=wr)
            owner.verified_transfer_for_this_process=lambda:grant
            assert station.verified_transfer_for_this_process() is grant
            with station.verified_channel(ctx,inv,ppins['241']) as ch:
                ack=attach241.exchange(ctx,vals[h],ch,stage)
                assert ch.finish(ack)==ch.receipt
            seals[h]=ctx.output(ctx.root/(phase+'.transport.json'))
            assert ctx.output(ctx.root/(phase+'.ack.json'))==ack
        assert rd.closed and wr.closed and ack==expected[stage]
        if h==spec['sender']:
            rx.write_once(ctx.root/(stage+'.ack'),rx.encode(ack))
        else:
            rx.accepted(ctx.root,stage,ack)
    jobs=[Job(h,endpoint) for h in r.HOSTS]
    pipes={h:r.Pipe(j.stdout,j.stdin,spec['expires_ns']) for j,h in zip(jobs,r.HOSTS)}
    try:
        pc=r._pump(spec,session,jobs,pipes)
    except BaseException:
        for job in jobs:
            job.stdin.close()
            job.stdout.close()
        for job in jobs:
            job.task.join(3)
            if job.exc and not isinstance(job.exc,BrokenPipeError):
                import traceback
                traceback.print_exception(type(job.exc),job.exc,job.exc.__traceback__)
        raise
    for job in jobs:job.stdout.close()
    src,dst=seals[spec['sender']],seals[spec['receiver']]
    assert r.reconcile(spec,*pubs,session,pc,src,dst)
    assert src['ack_sha256']==H(rx.encode(expected[stage]))
    n=(src['bytes']+8*src['files']+r.BLOCK-1)//r.BLOCK
    assert src['frames']==[n+3,n+4] and sum(pc['wire_bytes'])<=r.bound(spec)
    log('PASS',stage,'bytes',src['bytes'],'files',src['files'],'data_chunks',n,
        'wire',sum(pc['wire_bytes']),'both rc=0 EOF ACK',src['ack_sha256'])
    def reconcile(a,b,cc):
        return r.reconcile(spec,*pubs,session,a,b,cc)
    reject('missing PC EOF',lambda:reconcile(dict(pc,eof=False),src,dst))
    reject('nonzero remote',lambda:reconcile(dict(pc,exit_codes=[0,1]),src,dst))
    reject('mismatched origin',lambda:reconcile(pc,src,dict(dst,bytes=dst['bytes']+1)))
    reject('wrong wire',lambda:reconcile(dict(pc,frames=[1,1]),src,dst))

def reject(label,fn):
    try:fn()
    except (ValueError,InvalidTag,InvalidSignature):log('REJECT',label)
    else:raise AssertionError(label)

def negatives():
    # Actual authenticated records over isolated byte buffers. No network.
    s0=make('project','fault')
    a,b=[c.Offer(h,s0) for h in r.HOSTS]
    tag=r.pair_sha(s0,a.public,b.public)
    opts=dict(prior=base['prefix'],prior_links=[],project_pin=pp,authenticated_rows=rows(
        {k:v for k,v in base['prefix'].items() if k!='project'}))
    reject('wrong pair',lambda:r.pair_sha(dict(s0,pair=digest('wrong')),a.public,b.public))
    reject('expired',lambda:r.validate(dict(s0,expires_ns=1)))
    reject('wrong direction',lambda:r.validate(dict(s0,sender=142)))
    other=c.Offer(241,s0)
    other_tag=r.pair_sha(s0,other.public,b.public)
    reject('wrong prefix',lambda:other.open_once(b.public,other_tag,None,None,**dict(opts,authenticated_rows=[])))
    fwd,rev=io.BytesIO(),io.BytesIO()
    left=a.open_once(b.public,tag,rev,fwd,**opts)
    right=b.open_once(a.public,tag,fwd,rev,**opts)
    reject('spent opening',lambda:a.open_once(b.public,tag,rev,fwd,**opts))
    reject('wrong peer signature',lambda:right._verify(r.READY,bytes(64)))
    left._put(r.DATA,b'PRIVATE-SYNTHETIC-ONLY')
    packet=fwd.getvalue()
    assert b'PRIVATE-SYNTHETIC-ONLY' not in packet
    def bad(raw):
        right.pipe.rx=io.BytesIO(raw)
        right._get((r.DATA,))
    reject('truncated frame',lambda:bad(packet[:-1]))
    reject('ciphertext damage',lambda:bad(packet[:-1]+bytes([packet[-1]^1])))
    right.pipe.rx=io.BytesIO(packet)
    assert right._get((r.DATA,))[1]==b'PRIVATE-SYNTHETIC-ONLY'
    reject('frame replay',lambda:bad(packet))
    reject('missing chunk ACK',lambda:left._send_chunk(r.DATA,b'no-confirm'))
    reject('wrong close state',lambda:left.finish({}))
    reject('unlisted member',lambda:rx.layout('project',dict(manifest,extra=digest('extra'))))
    assert right.state!='closed' and left.state!='closed'

if __name__=='__main__':
    negatives()
    assert Path('/dev/shm').is_mount()
    with tempfile.TemporaryDirectory(dir='/dev/shm',prefix='wf-synthetic-') as work:
        contexts,proj=setup(Path(work))
        prior=dict(base['prefix'])
        links={}
        for stage in stages:
            if stage!='project':prior[stage]=samples[stage]['done']
            execute(contexts,proj,stage,dict(prior),dict(links))
            links[stage]=expected[stage]['link']
    log('PASS four independent synthetic phases; no signed authority, model, confirmation, application, host or timed trial')
