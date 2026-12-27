"""PC candidate. Only authenticated original Linux parents construct this object.
No CLI. Parent binds this file, custody, source13, connected_blocks and process
identity by digest, prevents logging/cores and exclusively owns the durable
per-role journal FD and private sink. Never use an applicant-provided service.
"""
import json, hashlib, os, re, stat, time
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
    need(g.pid==os.getpid() and g.not_before_ns<=time.time_ns()<g.expires_ns)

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

class Service:
    """Only original bootstrap injects authority, independent admin and fixed frame transport.
    verify_and_consume must also authenticate hostname/uid/pid, predecessor, ticket,
    item13 approval and durable empty original journal across all process restarts.
    """
    def __init__(self,host,authority,admin,transport,relay):
        need(host in (243,241) and len({id(authority),id(admin),id(transport)})==3)
        self.host,self.a,self.v,self.t,self.r=host,authority,admin,transport,relay
        self.phase='new'
    def gate(self,before,g,host):
        need(self.phase==before)
        self.phase='locked'
        need(g is self.g and self.host==g.host==host and self.r.binding(g)==self.b)
        _identity(g)
    def verified_grant_for_this_process(self):
        need(self.phase=='new')
        self.phase='locked'
        g=self.a.verified_grant_for_this_process()
        _identity(g)
        need(g.host==self.host and g.source_path==PATH and g.source_sha256==TRAIN)
        need(g.item13_sha256==INDEX and g.scope_sha256==SCOPE)
        self.g,self.b=g,self.r.binding(g)
        permit=g.permit243_sha256 if self.host==243 else g.permit241_sha256
        claim=dict(domain=g.domain,binding=self.b,host=g.host,hostname=g.hostname,uid=g.uid,pid=g.pid,
                   permit=permit,pair=g.pair_sha256,attempt=1,truth_join=False,
                   source_path=PATH,source_sha256=TRAIN,item13_sha256=INDEX,scope_sha256=SCOPE)
        if self.host==241:claim.update(roster_sha256=pin(g.roster_sha256),exposure_sha256=EXPOSURE)
        result=self.a.verify_and_consume(**claim)
        need(result.consumed_for==claim)
        self.receipt=pin(result.durable_receipt_sha256)
        _spend(result.journal_fd,self.host,self.receipt)
        self.phase='admitted'
        return g
    def authenticated_public(self,g):
        self.gate('admitted',g,243)
        pub=self.v.authenticated_public(g)
        need(sha(pub)==g.public_sha256)
        self.phase='public'
        return pub
    def verified_openssl(self,g):
        self.gate('public',g,243)
        exe=self.a.verified_openssl(g)
        need(type(exe) is str and os.path.isabs(exe))
        self.phase='ready'
        return exe
    def take_registry_once(self,g):
        self.gate('ready',g,243)
        data=_registry()
        self.phase='read'
        return data
    def commit_source_proof(self,g,b,h,wh):
        self.gate('read',g,243)
        need(b==self.b)
        self.wh=pin(wh)
        proof=dict(source_sha256=TRAIN,item13_sha256=INDEX,binding=b,projection_sha256=pin(h),
                   wire_sha256=self.wh,wire_bytes=self.r.SIZE)
        need(self.a.commit_source_proof(g,proof,self.receipt) is True)
        self.phase='proof'
        return True
    def emit_ciphertext_once(self,g,packet):
        self.gate('proof',g,243)
        self.r.check_frame(packet,self.b,self.wh)
        need(self.t.emit_ciphertext_once(g,packet) is True)
        self.phase='sent'
        return True
    def authenticated_projection(self,g):
        self.gate('admitted',g,241)
        # Verify the independent authenticated record, including the actual sender closure.
        p=self.v.authenticated_projection(g)
        expected=dict(source_sha256=TRAIN,item13_sha256=INDEX,binding=self.b,
                      projection_sha256=pin(p['projection_sha256']),wire_sha256=pin(p['wire_sha256']),
                      wire_bytes=self.r.SIZE)
        need(p==expected and self.v.verified_sender_exit(g,dict(expected)) is True)
        self.header=expected
        self.proof=SimpleNamespace(**expected)
        self.phase='verified'
        return self.proof
    def take_ciphertext_once(self,g,proof,size):
        self.gate('verified',g,241)
        need(proof is self.proof and vars(proof)==self.header and size==self.r.SIZE)
        packet=self.t.take_ciphertext_once(g,size)
        self.r.check_frame(packet,self.b,self.header['wire_sha256'])
        self.phase='received'
        return packet
    def commit_private(self,g,proof,nodes,status):
        self.gate('received',g,241)
        need(proof is self.proof and vars(proof)==self.header)
        def encode(x):
            return (json.dumps(x,sort_keys=True,separators=(',',':'),allow_nan=False)+'\n').encode()
        need(len(nodes)==243 and sha(encode(nodes))==pin(status['projection_sha256']))
        # Existing 241 private store exclusively creates and syncs a new member.
        # It opens a single readback handle to that same member under the same
        # custody lock. No caller-supplied path and no second source read.
        content=encode(dict(nodes=nodes,status=status,proof=self.header,receipt=self.receipt,
                            roster_sha256=g.roster_sha256,exposure_sha256=EXPOSURE))
        h=sha(content)
        done=False
        with self.a.private_member_once(g,self.b,self.receipt) as member:
            need(member.commit_and_sync(content)==h)
            back=member.readback_once(len(content)+1)
            need(type(back) is bytes and back==content and sha(back)==h)
            need(member.close_verified(h) is True)
            done=True
        need(done and self.r.binding(g)==self.b)
        self.phase='sealed'
        return True

def export243(custody,source13,dates,service):
    need(service.host==243 and custody.TRAIN_PATH==PATH and source13.TRAIN==TRAIN)
    return custody.DateSide(dates.Sender(service,source13),source13).export243()

def prepare241(source13,dates,service):
    # Inside the authorized 241 process only. Return receiver.public to the admin binder;
    # keep the object itself alive locally for seal241.
    need(service.host==241 and source13.TRAIN==TRAIN and source13.EXPOSURE==EXPOSURE)
    return dates.Receiver(service,source13)

def seal241(custody,source13,receiver,*,roster,exposure_bytes,connected_blocks):
    need(custody.TRAIN_PATH==PATH and receiver.src is source13 and receiver.host==241)
    need(sha(exposure_bytes)==EXPOSURE)
    return custody.DateSide(receiver,source13).seal241(roster,exposure_bytes,connected_blocks)
