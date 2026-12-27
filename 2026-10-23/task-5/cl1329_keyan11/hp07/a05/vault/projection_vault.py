"""In-domain CPU projections only. No site access, launcher, grant issuer or executable deserialization.
fd is an already verified new private directory. Preserve incomplete files but never restore them.
The trusted parent supplies the receipt SHA separately from the archive and owns one-use authorization.
"""
import hashlib, json, math, os, stat, struct
from types import MappingProxyType as Frozen, SimpleNamespace as NS
import numpy as np

SEEDS=(20261006,20261007,20261008)
VERSION='HP07-projection-v1'
CAP=96<<30
BLOCK=1<<30
META=32<<20
COMMON='key rec day L cache_hash cache meta ctx18 speed'.split()
LOCAL='side single hist'.split()
EXTRA='coefficients f0_columns bound_f0_columns header companions'.split()
def require(ok):
    if not ok: raise ValueError('HP projection held')
def sha(b):return hashlib.sha256(b).hexdigest()
def wire(x):return json.dumps(x,sort_keys=True,separators=(',',':'),allow_nan=False).encode('ascii')
def unjson(b):
    x=json.loads(b)
    require(wire(x)==b)
    return x
def pin(x):
    return isinstance(x,str) and len(x)==64 and all(c in '0123456789abcdef' for c in x)
def root(fd):
    s=os.fstat(fd)
    require(stat.S_ISDIR(s.st_mode) and stat.S_IMODE(s.st_mode)==0o700 and s.st_uid==os.geteuid())
def inspect(fd,name,f):
    s=os.fstat(f)
    require(stat.S_ISREG(s.st_mode) and stat.S_IMODE(s.st_mode)==0o400 and s.st_uid==os.geteuid() and s.st_nlink==1)
    require(os.path.samestat(s,os.stat(name,dir_fd=fd,follow_symlinks=False)))
    return s.st_dev,s.st_ino,s.st_size,s.st_ctime_ns,s.st_mtime_ns
def fresh(fd,name):
    f=os.open(name,os.O_WRONLY|os.O_CREAT|os.O_EXCL|os.O_NOFOLLOW|os.O_CLOEXEC,0o400,dir_fd=fd)
    return os.fdopen(f,'wb')
def opened(fd,name):
    f=os.open(name,os.O_RDONLY|os.O_NOFOLLOW|os.O_NONBLOCK|os.O_CLOEXEC,dir_fd=fd)
    return os.fdopen(f,'rb')
def persist(fd,name,b):
    with fresh(fd,name) as f:
        require(f.write(b)==len(b))
        f.flush();os.fsync(f.fileno())
    os.fsync(fd)
    require(read(fd,name,sha(b))==b)
    return sha(b)
def read(fd,name,want):
    with opened(fd,name) as f:
        st=inspect(fd,name,f.fileno())
        require(0<st[2]<=META)
        b=f.read(st[2]+1)
        require(len(b)==st[2] and sha(b)==want and inspect(fd,name,f.fileno())==st)
        return b

class Codec:
    """No pickle. Binary ndarray records preserve exact float bits, including NaNs."""
    def __init__(self,DigestList):
        self.DigestList=DigestList
    def encode(self,x):
        chunks=[]
        def blob(b):
            chunks.append(b)
            return len(b)
        def save(v):
            t=type(v)
            if v is None or t in (str,int,bool):return v
            if t is float:return ['f',struct.pack('>d',v).hex()]
            if t is bytes:return ['b',blob(v)]
            if t is self.DigestList:return ['g',blob(v.raw)]
            if t in (tuple,list):return ['t' if t is tuple else 'l',[save(z) for z in v]]
            if t in (dict,Frozen):return ['m' if t is Frozen else 'd',[[save(k),save(z)] for k,z in v.items()]]
            require(t is np.ndarray or isinstance(v,np.generic))
            a=np.asarray(v)
            require(a.dtype.kind in 'buif' and not a.dtype.hasobject and a.flags.c_contiguous)
            return ['a' if t is np.ndarray else 's',a.dtype.str,list(a.shape),blob(a.tobytes('C'))]
        m=wire(save(x))
        require(len(m)<=META and 8+len(m)+sum(map(len,chunks))<=BLOCK)
        return b''.join([struct.pack('>Q',len(m)),m,*chunks])
    def decode(self,b):
        require(type(b) is bytes and 8<=len(b)<=BLOCK)
        pos=8+struct.unpack('>Q',b[:8])[0]
        require(8<pos<=min(len(b),META+8))
        def blob(n):
            nonlocal pos
            require(type(n) is int and 0<=n<=len(b)-pos)
            pos+=n
            return memoryview(b)[pos-n:pos]
        def restore(v):
            if v is None or type(v) in (str,int,bool):return v
            require(type(v) is list and len(v) in (2,4))
            t=v[0]
            if t=='f':return struct.unpack('>d',bytes.fromhex(v[1]))[0]
            if t=='b':return bytes(blob(v[1]))
            if t=='g':
                x=blob(v[1]);require(len(x)%32==0)
                return self.DigestList([x[i:i+32].hex() for i in range(0,len(x),32)],len(x)//32)
            if t in ('t','l'):return (tuple if t=='t' else list)(restore(k) for k in v[1])
            if t in ('m','d'):
                d={}
                for k,z in v[1]:
                    k=restore(k);require(k not in d);d[k]=restore(z)
                return Frozen(d) if t=='m' else d
            require(t in ('a','s') and len(v)==4)
            dt=np.dtype(v[1]);shape=tuple(v[2])
            require(dt.str==v[1] and dt.kind in 'buif' and not dt.hasobject and len(shape)<=12)
            require(all(type(i) is int and 0<=i<=BLOCK for i in shape) and dt.itemsize*math.prod(shape)==v[3])
            a=np.frombuffer(blob(v[3]),dtype=dt).reshape(shape)
            require(not a.flags.writeable and (t=='a' or not shape))
            return a if t=='a' else a[()]
        out=restore(unjson(b[8:pos]))
        require(pos==len(b))
        return out

class Stage:
    """Parent writes only the whitelisted CPU pack before fork. No receipt until CPU barrier."""
    def __init__(self,fd,codec,identity,cap=CAP):
        root(fd)
        require(not os.listdir(fd) and pin(identity) and 0<cap<=CAP)
        self.fd=fd;self.codec=codec;self.identity=identity;self.left=cap
        self.index={};self.sealed=False
    def write(self,name,items):
        require(not self.sealed and name not in self.index)
        records=[]
        with fresh(self.fd,name) as f:
            for item in items:
                b=self.codec.encode(item)
                self.left-=len(b)
                require(self.left>=0 and f.write(b)==len(b))
                records.append([len(b),sha(b)])
                del b
            f.flush();os.fsync(f.fileno())
        os.fsync(self.fd)
        # Verify each frame from the actual destination before permitting the next step.
        with opened(self.fd,name) as f:
            st=inspect(self.fd,name,f.fileno())
            for size,digest in records:require(sha(f.read(size))==digest)
            require(f.read(1)==b'' and inspect(self.fd,name,f.fileno())==st)
        self.index[name]=[list(st),records]
    def shared(self,triple,windows):
        require(not self.index)
        self.rows=tuple((w.key,w.rec,w.day) for w in windows)
        require(self.rows==tuple(triple[1]) and len(self.rows)>0)
        def items():
            yield triple
            for w in windows:yield {k:getattr(w,k) for k in COMMON}
        self.write('shared',items())
    def seed(self,seed,pack,checks):
        require(1<=len(self.index)<=3 and SEEDS[len(self.index)-1]==seed==pack.pin.seed)
        require(pack.grant==pack.pin.grant and tuple(pack.authorised_roster)==self.rows)
        require(tuple((w.key,w.rec,w.day) for w in pack.windows)==self.rows)
        require(tuple(checks)==tuple(r[0] for r in self.rows) and all(pin(d) for d in checks.values()))
        def items():
            yield (seed,vars(pack.pin),{k:getattr(pack,k) for k in EXTRA},checks)
            for w in pack.windows:
                require(w.system==seed and w.kind is w.single['a_type'])
                yield {k:getattr(w,k) for k in LOCAL}
        self.write(str(seed),items())
    def confirm(self,history,closed):
        # Called synchronously inside confirm_all_three_historical_checks, before AUTH.
        require(not self.sealed and pin(history) and pin(closed) and len(self.index)==4)
        self.sealed=True
        manifest=wire([VERSION,self.identity,history,closed,self.index])
        require(len(manifest)<=META)
        for name,(st,_) in self.index.items():
            with opened(self.fd,name) as f:require(list(inspect(self.fd,name,f.fileno()))==st)
        return persist(self.fd,'committed',manifest)

class Restore:
    """Root mounted read-only; each read requires independent, externally bound receipt and one-use claim."""
    def __init__(self,fd,codec,expected,identity,history,closed,claim):
        root(fd)
        require(all(pin(x) for x in (expected,identity,history,closed)))
        require(claim(expected,identity,history,closed) is True)
        self.fd=fd;self.codec=codec
        version,link,h,c,self.index=unjson(read(fd,'committed',expected))
        require([version,link,h,c]==[VERSION,identity,history,closed])
        require(set(self.index)=={'shared',*map(str,SEEDS)})
        self.pos=0
    def frames(self,name):
        st,items=self.index[name]
        with opened(self.fd,name) as f:
            require(list(inspect(self.fd,name,f.fileno()))==st)
            for size,digest in items:
                require(type(size) is int and 8<=size<=BLOCK)
                b=f.read(size)
                require(len(b)==size and sha(b)==digest)
                yield self.codec.decode(b)
            require(f.read(1)==b'' and list(inspect(self.fd,name,f.fileno()))==st)
    def shared(self,independent):
        require(self.pos==0);self.pos=-1
        it=self.frames('shared')
        triple=next(it);self.common=tuple(it)
        self.rows=tuple((d['key'],d['rec'],d['day']) for d in self.common)
        require(len(self.rows)>0 and self.rows==tuple(triple[1])==tuple(independent(*triple)))
        self.pos=1
        return triple
    def seed(self,seed,approved_pin,encode_history):
        require(1<=self.pos<=3 and seed==SEEDS[self.pos-1])
        count=self.pos;self.pos=-1
        it=self.frames(str(seed))
        s,fields,extra,checks=next(it)
        require(seed==s==approved_pin.seed and fields==vars(approved_pin) and set(extra)==set(EXTRA))
        windows=[]
        for i,loc in enumerate(it):
            require(i<len(self.rows) and set(loc)==set(LOCAL))
            w=NS(**self.common[i],**loc,system=seed,kind=loc['single']['a_type'])
            require(checks[w.key]==sha(encode_history(w.hist['final'])))
            windows.append(w)
        require(len(windows)==len(self.rows)==len(checks))
        self.pos=count+1
        return NS(**extra,windows=tuple(windows),authorised_roster=list(self.rows),
                  grant=approved_pin.grant,pin=approved_pin,
                  anchor_speed=Frozen({w.key:w.speed for w in windows})),Frozen(checks)

class Quiet:
    """HP07-a05 fail-open holder (research 11). The run owns one instance in the parent.
    The first failure of any step ends the save for this run: one small marker is left in
    the run domain (step name and builtin exception class only), nothing is raised, and no
    later step writes. Only Exception is absorbed. A forked child calls leave() at once."""
    def __init__(self,fd,identity):
        self.fd=fd;self.vfd=None;self.stage=None;self.state='open';self.receipt=None
        try:
            from cl1306_keyan10.auto.core.identity import DigestList
            os.mkdir('projection',0o700,dir_fd=fd)
            os.fsync(fd)
            self.vfd=os.open('projection',os.O_RDONLY|os.O_DIRECTORY|os.O_NOFOLLOW|os.O_CLOEXEC,dir_fd=fd)
            self.stage=Stage(self.vfd,Codec(DigestList),identity)
        except Exception as exc:self._held('open',exc)
    def _held(self,step,exc):
        self.state='held';self.stage=None
        try:
            category=type(exc).__name__ if type(exc).__module__=='builtins' else 'other'
            b=wire([VERSION,step,category])
            f=os.open('projection.held',os.O_WRONLY|os.O_CREAT|os.O_EXCL|os.O_NOFOLLOW|os.O_CLOEXEC,0o400,dir_fd=self.fd)
            try:
                os.write(f,b);os.fsync(f)
            finally:os.close(f)
        except Exception:pass
        self.drop()
    def drop(self):
        v,self.vfd=self.vfd,None
        if v is not None:
            try:os.close(v)
            except OSError:pass
    def leave(self):
        self.state='left';self.stage=None
        self.drop()
    def shared(self,triple,windows):
        if self.state!='open':return
        try:self.stage.shared(triple,windows)
        except Exception as exc:self._held('shared',exc)
    def seed(self,seed,pack,checks):
        if self.state!='open':return
        try:self.stage.seed(seed,pack,checks)
        except Exception as exc:self._held('seed%d'%(SEEDS.index(seed)+1) if seed in SEEDS else 'seed',exc)
    def confirm(self,history,closed):
        if self.state!='open':return None
        try:
            self.receipt=self.stage.confirm(history,closed)
            self.state='sealed'
        except Exception as exc:self._held('confirm',exc)
        self.drop()
        return self.receipt
