"""PC candidate. Only authenticated original Linux parents construct this object.
No CLI. Parent binds this file, custody, source13, connected_blocks and process
identity by digest, prevents logging/cores and exclusively owns the durable
per-role journal FD and private sink. Never use an applicant-provided service.
"""
import hashlib, os, re, stat, time
from types import SimpleNamespace

INDEX='383a1e872d3d0aa5c5cb60f206d934bd9754723b835e3414ca52342dab294af4'
SCOPE='88e509952bba3e27503b99f4d3c5f9fc42e341959842b1d62c3df86d42dac031'
TRAIN='ce7d2a1fb5bc6c0a4f7a74d00ef5b7517b9f21d29268b4a678edc533c30f387b'
PATH='/mnt/disk1/thsxw/cl417_exposure/p1/work/train_pool_v2_recordings.csv'
EXPOSURE='9d2ff9bd7b8f09fb79576e3ed1960c003c0a9d2987a2c5c9ab927908cb1f3ec6'
def need(x):
    if not x: raise ValueError('A13 HOLD')
def sha(b):
    need(type(b) is bytes)
    return hashlib.sha256(b).hexdigest()
def pin(x):
    need(type(x) is str and re.fullmatch('[a-f0-9]{64}',x) and int(x,16))
    return x

def _identity(g):
    import pwd
    need(os.uname().sysname=='Linux' and os.uname().nodename==g.hostname)
    need(os.getuid()==os.geteuid()==g.uid!=0 and pwd.getpwuid(g.uid).pw_name=='thsxw')
    need(g.pid==os.getpid() and g.not_before_ns<=time.time_ns()<g.expiry_ns)

def _spend(directory,host,receipt):
    st=os.fstat(directory)
    need(stat.S_ISDIR(st.st_mode) and st.st_uid==os.geteuid() and stat.S_IMODE(st.st_mode)==0o700)
    fd=os.open('WF7B-A13-%d.spent'%host,os.O_WRONLY|os.O_CREAT|os.O_EXCL|os.O_NOFOLLOW|os.O_CLOEXEC,
               0o600,dir_fd=directory)
    try:
        need(os.write(fd,receipt.encode('ascii'))==64)
        os.fsync(fd)
    finally:os.close(fd)
    os.fsync(directory)

def _registry():
    # Only the literal work file. Every intermediate open is directory-only.
    flags=os.O_DIRECTORY|os.O_NOFOLLOW|os.O_CLOEXEC|os.O_RDONLY
    parent=os.open('/',flags)
    try:
        names=PATH.split('/')[1:]
        for name in names[:-1]:
            child=os.open(name,flags,dir_fd=parent)
            os.close(parent)
            parent=child
        fd=os.open(names[-1],os.O_RDONLY|os.O_NOFOLLOW|os.O_CLOEXEC|os.O_NONBLOCK,dir_fd=parent)
        try:
            s=os.fstat(fd)
            need(stat.S_ISREG(s.st_mode) and s.st_uid==os.geteuid() and s.st_size>0)
            with os.fdopen(fd,'rb',closefd=False) as f: raw=f.read(s.st_size+1)
            def key(x):return x.st_dev,x.st_ino,x.st_size,x.st_mtime_ns,x.st_ctime_ns,x.st_uid,x.st_mode
            need(key(s)==key(os.fstat(fd))==key(os.stat(names[-1],dir_fd=parent,follow_symlinks=False)))
            need(len(raw)==s.st_size and sha(raw)==TRAIN)
            return raw
        finally:os.close(fd)
    finally:os.close(parent)

class _Service:
    def __init__(self,host,authority,channel,verifier):
        self.host,self.a,self.c,self.v=host,authority,channel,verifier
        self.phase='new'
    def step(self,phase,next_phase):
        need(self.phase==phase)
        self.phase=next_phase
    def verified_grant_for_this_process(self):
        self.step('new','checking')
        g=self.a.verified_grant_for_this_process()
        _identity(g)
        need(g.host==self.host and g.sender==243 and g.receiver==241 and g.truth_join is False)
        need(g.source_path==PATH and g.source_sha256==TRAIN and g.item13_sha256==INDEX and g.scope_sha256==SCOPE)
        need(g.phase=='A13-dates' and type(g.attempt) is int and g.attempt==1)
        self.link=dict(item13_sha256=INDEX,scope_sha256=SCOPE,phase=g.phase,attempt=1,
            sender=243,receiver=241,source_sha256=TRAIN,transaction=pin(g.transaction),truth_join=False)
        # Distinct process permits share one authenticated hardware-to-hardware transaction.
        claim=dict(self.link,host=self.host,pid=g.pid,permit=pin(g.permit),hostname=g.hostname,
                   source_path=PATH,uid=g.uid)
        if self.host==241:
            need(self.v is not self.c and self.v is not self.a and self.v is not None)
            claim.update(roster_sha256=pin(g.roster_sha256),exposure_sha256=EXPOSURE)
        result=self.a.verify_and_consume(**claim)
        need(result.consumed_for==claim)
        self.receipt=pin(result.durable_receipt_sha256)
        _spend(result.journal_fd,self.host,self.receipt)
        self.g=g
        self.step('checking','admitted')
        return g
    def take_registry_once(self,g):
        need(g is self.g and self.host==243)
        self.step('admitted','reading')
        _identity(g)
        data=_registry()
        self.step('reading','read')
        return data
    def send_verified_dates(self,g,projected,h):
        need(g is self.g and self.host==243 and sha(projected)==h)
        self.step('read','sending')
        _identity(g)
        header=dict(self.link,projection_sha256=h,sender_receipt=self.receipt)
        need(self.c.send_verified_dates(header,projected) is True)
        self.step('sending','sent')
        return True
    def authenticated_projection(self,g):
        need(g is self.g and self.host==241)
        self.step('admitted','auth')
        # Independent verifier supplies the authenticated sender record before payload consumption.
        p=self.v.authenticated_projection(dict(self.link),self.receipt)
        expected=dict(self.link,projection_sha256=pin(p['projection_sha256']),sender_receipt=pin(p['sender_receipt']))
        need(p==expected)
        self.header=expected
        self.proof=SimpleNamespace(**expected)
        self.step('auth','verified')
        return self.proof
    def receive_verified_dates_once(self,g,proof):
        need(self.host==241 and g is self.g and proof is self.proof)
        self.step('verified','receiving')
        _identity(g)
        raw=self.c.receive_verified_dates_once(dict(self.header),self.receipt)
        need(sha(raw)==self.header['projection_sha256'])
        self.step('receiving','received')
        return raw
    def commit_private(self,g,proof,nodes,status):
        need(g is self.g and proof is self.proof and vars(proof)==self.header)
        self.step('received','committing')
        _identity(g)
        need(self.a.commit_private(g,proof,nodes,status) is True)
        self.step('committing','sealed')
        return True

def export243(custody,source13,authority,channel):
    need(custody.TRAIN_PATH==PATH and source13.TRAIN==TRAIN)
    return custody.DateSide(_Service(243,authority,channel,None),source13).export243()

def seal241(custody,source13,authority,channel,verifier,*,roster,exposure_bytes,connected_blocks):
    # Pass the same in-memory objects as projection22.project; never resolve a source path on 241.
    need(custody.TRAIN_PATH==PATH and source13.TRAIN==TRAIN and source13.EXPOSURE==EXPOSURE)
    need(sha(exposure_bytes)==EXPOSURE)
    return custody.DateSide(_Service(241,authority,channel,verifier),source13).seal241(
        roster,exposure_bytes,connected_blocks)
