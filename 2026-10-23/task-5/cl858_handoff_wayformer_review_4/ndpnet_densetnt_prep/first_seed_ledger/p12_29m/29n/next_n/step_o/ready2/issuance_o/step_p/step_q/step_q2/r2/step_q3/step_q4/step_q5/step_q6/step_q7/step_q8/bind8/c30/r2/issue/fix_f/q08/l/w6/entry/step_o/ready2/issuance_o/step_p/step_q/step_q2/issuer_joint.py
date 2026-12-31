"""Private controller projection only. No signer, model access at import, or CLI.
Authenticated, independent allocation and observer remain outside this worker."""
from contextlib import contextmanager
from hashlib import sha256
from pathlib import Path
import os,json,time,stat,atexit
from threading import Lock
REQUEST='3db4d3e369672f315718adff067c7be4e26fe4baeef24a0e9a051656d395b494'
TRUST=None
ONCE=Lock()
ROLES=('native','cache','features')+tuple(r+'/'+s for s in
        ('20261006','20261007','20261008') for r in ('manifest','stream'))
def need(v,e):
    if not v:raise ValueError(e)
def h(b):return sha256(b).hexdigest()
def unique(pairs):
    d=dict(pairs)
    need(len(d)==len(pairs),'duplicate')
    return d
def parse(b):return json.loads(b.decode('utf8'),object_pairs_hook=unique)
def name(n):
    p=Path(n)
    need(p.is_absolute() and str(p)==n and '..' not in p.parts,'path')
    return p
def fd_open(n):
    p=name(n)
    need(p.resolve()==p,'alias')
    fl=os.O_RDONLY|getattr(os,'O_BINARY',0)|getattr(os,'O_NOFOLLOW',0)|getattr(os,'O_NONBLOCK',0)
    return os.fdopen(os.open(p,fl),'rb')
def identity(fd):
    s=os.fstat(fd.fileno())
    need(stat.S_ISREG(s.st_mode),'regular')
    return [s.st_dev,s.st_ino,s.st_size,s.st_mtime_ns]
def admin(n,pin):
    with fd_open(n) as f:
        before=identity(f)
        raw=f.read()
        need(identity(f)==before and h(raw)==pin,'admin')
        return raw
def authorize(g,request,epoch,now):
    need(g['request_sha']==request==REQUEST and g['purpose']=='P12-NDPNet-F0-29'
         and g['epoch']==epoch and type(epoch) is str and epoch,'scope')
    need(g['confirmed_row'][:3]==['NDPNet',86400,34359738368] and len(g['confirmed_row'])==5,'budget')
    start,end=g['confirmed_row'][3:]
    used=g['admitted_ns']
    need(all(type(x) is int for x in (start,end,used,now,g['valid_from_ns'],g['valid_until_ns']))
         and g['valid_from_ns']<=used and start<=used<end and used<=now
         and used+86400*10**9<=g['valid_until_ns'] and now<min(g['valid_until_ns'],used+86400*10**9),'time')
    need(set(g['files'])==set(g['proofs'])==set(ROLES),'roles')
    need(set(g)==set(FIELDS) and name(g['reference'])!=name(g['landing']),'view')
    for r in ROLES:
        proof=g['proofs'][r]
        need(set(proof)=={'epoch','sha256','isolated_no_label','embedded'}
             and proof['epoch']==epoch and proof['isolated_no_label'] is True and
             g['files'][r]=={'sha256':proof['sha256']},'member')
        expected={'source','readback','receipt'} if r.startswith('manifest/') else set()
        need(set(proof['embedded'])==expected and all(set(v)=={'sha256','isolated_no_label'}
             and v['isolated_no_label'] is True for v in proof['embedded'].values()),'nested')

FIELDS=('epoch','request_sha','purpose','confirmed_row','valid_from_ns','valid_until_ns',
        'admitted_ns','reference','reference_sha','landing','landing_sha','files','proofs')
CLIENT=None

def from_parent(epoch,request):
    # No import path, parent-supplied source, or extra file slot.
    import sys,types
    raw,pin=CLIENT
    need(type(raw) is bytes and h(raw)==pin and 'client_q' not in sys.modules,'client-pin')
    mod=types.ModuleType('client_q')
    sys.modules['client_q']=mod
    exec(compile(raw,'client_q.py','exec'),mod.__dict__)
    return mod.Client.from_parent(epoch,request)

class Issued:
    def __init__(self,g,client):
        self.client=client
        self.final=False
        self.g=g
        self.request_sha=g['request_sha']
        self.epoch=g['epoch']
        self.proofs=g['proofs']
        self.used=set()
        self.pending=None
        self.seq=-1
        self.active=True
        obs=self.snapshot()
        need(obs['members']==obs['closed']=={} and all(type(obs[k]) is int and obs[k]==0 for k in
             ('unlisted','label_calls','reservations','usage_delta')),'initial-audit')
        self.reference_bytes=admin(g['reference'],g['reference_sha'])
        self.landing_bytes=admin(g['landing'],g['landing_sha'])
    def fail(self,role,stage):
        # Poison local custody even if an outer call catches an exception.
        # Worker failure and pipe loss also require independent parent rejection.
        self.active=False
    def snapshot(self,last=False):
        try:
            need(self.active and not self.final and type(last) is bool,'phase')
            if last:need(self.pending is not None and self.used==set(ROLES),'last')
            ob=self.client.snapshot(last=last)
            self.check(ob)
            self.final=last
            return ob
        except BaseException:
            self.fail('','snapshot')
            raise
    def check(self,ob):
        need(type(ob) is dict and type(ob['pid']) is int,'snapshot')
        now=time.time_ns()
        need(ob['epoch']==self.epoch and ob['current'] is True and ob['includes_children'] is True
             and ob['request_sha']==REQUEST and ob['pid']==os.getpid()
             and type(ob['sequence']) is int and ob['sequence']>self.seq
             and self.g['admitted_ns']<=ob['at_ns']<=now<ob['expires_ns']<=self.g['valid_until_ns']
             and now<self.g['admitted_ns']+86400*10**9,'observer')
        self.seq=ob['sequence']
        return ob
    @contextmanager
    def open_readonly(self,role,pin):
        stage='take'
        try:
            need(self.active and not self.final and type(role) is str
                 and role in ROLES and role not in self.used,'once')
            need(pin==self.g['files'][role]['sha256']==self.proofs[role]['sha256'],'pin')
            self.used.add(role)
            stage='open'
            with self.client.open_readonly(role,pin) as f:
                stage='body'
                yield f
                stage='close'
            need(stage=='close' and f.closed,'unclosed')
        except BaseException:
            self.fail(role,stage)
            raise
    def retain_in_domain(self,result):
        need(self.active and self.pending is None and self.used==set(ROLES)
             and tuple(result)==('AB','none','A','B'),'retain')
        self.pending=result

def release(held):
    held.clear()

@contextmanager
def session(client):
    try:
        yield client
    finally:
        client.stop()

@contextmanager
def lease(request):
    need(ONCE.acquire(False) and TRUST is not None,'unissued')
    path,pin,epoch=TRUST
    g=parse(admin(path,pin))
    authorize(g,request,epoch,time.time_ns())
    with session(from_parent(epoch,request)) as client:
        cap=Issued(g,client)
        try:
            yield cap
            need(cap.active and cap.final and cap.pending is not None,'retention')
            # Private memory only, until this worker exits. Never export a result.
            atexit.register(release,[cap.pending])
        finally:
            cap.active=False
            cap.pending=None
