from pathlib import Path
import os,stat,hashlib,subprocess,socket,time
M=Path('/home/thsxw/labdrive_home')
D=M/'CL1313_private.ZJKolBez'
R=D/'DenseTNT_AB'
def need(ok):
    if not ok:raise ValueError('HOLD')
def col(k):return subprocess.check_output(['/usr/bin/findmnt','-rn','-M',str(M),'-o',k]).rstrip(b'\n')
def site():
    need(os.getuid()==os.geteuid()==1000090)
    need(hashlib.sha256(col('SOURCE')).hexdigest()=='584ff93215d598bd3f4c3893e25355c9f6a7de929b6522ad620f37fba7aa5097')
    need(col('FSTYPE')==b'fuse.sshfs' and col('TARGET')==os.fsencode(M))
    opts=col('OPTIONS').split(b',')
    need(b'rw' in opts and b'allow_other' not in opts)
    for p in (M,D):
        need(p.resolve(strict=True)==p and p.is_dir() and p.stat().st_uid==os.getuid() and os.access(p,7))
    v=os.statvfs(D)
    need(v.f_bavail*v.f_frsize>=32*10**9)
    return v.f_bavail*v.f_frsize
def describe(p):
    a=p.lstat()
    return (a.st_uid,oct(stat.S_IMODE(a.st_mode)),stat.S_ISDIR(a.st_mode),p.resolve(strict=True)==p,os.access(p,7))
def domain():
    free=site()
    for p in (D,R):
        x=describe(p)
        need(x[0]==1000090 and all(x[2:]) and p.stat().st_dev==M.stat().st_dev)
    return free
import struct,json,re
def card(data):return hashlib.sha256(json.dumps(data,sort_keys=True,separators=(',',':')).encode()).hexdigest()
class Vault:
    """One dedicated ordered stream. Only closed ciphertext bundles cross SSHFS.
    Completion and part bounds travel on authenticated administrative sessions."""
    def __init__(self,io,source,pair,deadline,sample):
        need(type(sample) is bool and type(source) is bool and re.fullmatch('[a-f0-9]{64}',pair))
        need(socket.gethostname()==('newslab-118-server' if source else 'newslab-server-241'))
        self.base=R/(('public_' if sample else 'sealed_')+pair)
        self.source=source
        self.stage=0
        self.seq=0
        self.io,self.deadline=io,deadline
        self.tx=bytearray()
        self.rx=bytearray()
        self.end=False
        self.used=0
        self.history=[]
        domain()
        if source:self.base.mkdir(mode=0o700)
    def path(self):
        need(self.stage<3 and self.seq<256 and time.time()<self.deadline)
        need(self.base.resolve(strict=True)==self.base and self.base.stat().st_uid==os.getuid())
        need(self.base.stat().st_dev==R.stat().st_dev and self.base.is_dir())
        return self.base/('%d-%03d.bin'%(self.stage,self.seq))
    def step(self,rec):
        self.history.append(rec)
        self.used+=rec['n']
        need(self.used<=9700000000)
        if rec['end']:
            self.stage+=1
            self.seq=0
        else:self.seq+=1
    def put(self,frame):
        need((self.stage==1)==self.source and not self.rx)
        n,kind,i=struct.unpack('>IBQ',frame[:13])
        need(len(frame)==n+29 and n<=1048576 and kind in (0,1 if self.stage==0 else 2))
        self.tx.extend(frame)
        if not kind and len(self.tx)<64*1048576:return
        path=self.path()
        need(len(self.tx)<=66*1048576)
        with path.open('xb') as f:
            need(f.write(self.tx)==len(self.tx))
            f.flush()
            os.fsync(f.fileno())
        rec=dict(pair=self.base.name,stage=self.stage,seq=self.seq,n=len(self.tx),
                 sha=hashlib.sha256(self.tx).hexdigest(),end=bool(kind))
        self.tx.clear()
        self.io.send(rec,8192,self.deadline)
        need(self.io.receive(8192,self.deadline)==card(rec))
        self.step(rec)
    def get(self,n):
        need((self.stage==1)!=self.source and not self.tx and 0<n<=1048576+16)
        if not self.rx:
            rec=self.io.receive(8192,self.deadline)
            need(rec['pair']==self.base.name and rec['stage']==self.stage and rec['seq']==self.seq)
            path=self.path()
            st=path.lstat()
            need(stat.S_ISREG(st.st_mode) and st.st_uid==os.getuid() and st.st_nlink==1)
            need(st.st_size==rec['n'] and 0<st.st_size<=66*1048576)
            with os.fdopen(os.open(path,os.O_RDONLY|os.O_NOFOLLOW),'rb') as f:
                data=f.read(st.st_size+1)
                need(len(data)==st.st_size and hashlib.sha256(data).hexdigest()==rec['sha'])
            self.rx.extend(data)
            self.end=rec
        need(n<=len(self.rx))
        data=bytes(self.rx[:n])
        del self.rx[:n]
        if not self.rx:
            self.io.send(card(self.end),8192,self.deadline)
            self.step(self.end)
        return data
    def finish(self):
        need(self.stage==3 and not self.tx and not self.rx)
        return dict(bundles=len(self.history),bytes=self.used,digest=card(self.history))
