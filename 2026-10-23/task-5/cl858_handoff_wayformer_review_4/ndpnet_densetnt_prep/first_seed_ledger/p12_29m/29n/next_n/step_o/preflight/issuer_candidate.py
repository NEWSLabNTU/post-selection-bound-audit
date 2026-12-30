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
    paths=[str(name(g['files'][r]['path'])) for r in ROLES]
    ids=[tuple(g['files'][r]['id'][:2]) for r in ROLES]
    need(all(len(g['files'][r]['id'])==4 and all(type(x) is int for x in g['files'][r]['id']) for r in ROLES)
         and len(set(ids))==9 and len(set(paths+[str(name(g[k])) for k in
             ('reference','landing','observer')]))==12,'alias')
    for r in ROLES:
        proof=g['proofs'][r]
        need(proof['epoch']==epoch and proof['isolated_no_label'] is True and
             g['files'][r]['sha256']==proof['sha256'],'member')
        expected={'source','readback','receipt'} if r.startswith('manifest/') else set()
        need(set(proof['embedded'])==expected and all(v['isolated_no_label'] is True
             for v in proof['embedded'].values()),'nested')

class Issued:
    def __init__(self,g):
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
    def snapshot(self):
        # Atomic per-attempt external projection. Never derive external counts
        # from requests made in this object. Stale or incomplete evidence stops.
        need(self.active,'closed')
        with fd_open(self.g['observer']) as f:
            s=os.fstat(f.fileno())
            need(stat.S_ISREG(s.st_mode) and s.st_nlink==1 and s.st_size<=65536,'observer-file')
            if os.name=='posix':need(s.st_uid==os.getuid() and not s.st_mode&0o077,'observer-mode')
            ob=parse(f.read(65537))
        now=time.time_ns()
        need(ob['epoch']==self.epoch and ob['current'] is True and ob['includes_children'] is True
             and ob['request_sha']==REQUEST and ob['pid']==os.getpid()
             and type(ob['sequence']) is int and ob['sequence']>=self.seq
             and self.g['admitted_ns']<=ob['at_ns']<=now<ob['expires_ns']<=self.g['valid_until_ns']
             and now<self.g['admitted_ns']+86400*10**9,'observer')
        self.seq=ob['sequence']
        return ob
    @contextmanager
    def open_readonly(self,role,pin):
        need(self.active and role not in self.used and role in ROLES,'once')
        rec=self.g['files'][role]
        need(pin==rec['sha256']==self.proofs[role]['sha256'],'pin')
        self.used.add(role)
        with fd_open(rec['path']) as f:
            need(identity(f)==rec['id'],'identity')
            yield f
            need(identity(f)==rec['id'],'changed')
    def retain_in_domain(self,result):
        need(self.active and self.pending is None and self.used==set(ROLES)
             and tuple(result)==('AB','none','A','B'),'retain')
        self.pending=result

def release(held):
    held.clear()

@contextmanager
def lease(request):
    need(ONCE.acquire(False) and TRUST is not None,'unissued')
    path,pin,epoch=TRUST
    g=parse(admin(path,pin))
    authorize(g,request,epoch,time.time_ns())
    cap=Issued(g)
    try:
        yield cap
        need(cap.pending is not None,'retention')
        # Private memory only, until this worker exits. Never export a result.
        atexit.register(release,[cap.pending])
    finally:
        cap.active=False
        cap.pending=None
