"""B1 design. POSIX preopened private roots only. No path discovery, job, or recovery.
Reservations cover exactly the signed wave. Prior outputs remain on disk."""
import os,stat,json,hashlib,math
from collections import defaultdict
from dataclasses import dataclass
from contextlib import contextmanager

WIDTH=5845
SEEDS=(20261006,20261007,20261008)
N=3299254
def need(c):
    if not c:raise ValueError('invalid allocation or storage evidence')
@dataclass(frozen=True)
class Budget:
    free:int                        # min(available, authorized quota remaining)
    granule:int
    leave:int                      # engineering plan, not scientific threshold
    training:int
    scratch:int                    # includes all in-flight work except final window bytes
    manifests:int                  # includes directory, evidence and receipts
    def cap(self,copies):
        fields=(self.free,self.granule,self.leave,self.training,self.scratch,self.manifests)
        need(all(type(x) is int and x>=0 for x in fields) and self.granule>0)
        # Every seed has at most 5858 rounded-up window files on this disk.
        return (self.free-self.leave-self.training-self.scratch-self.manifests-
                copies*5858*(self.granule-1))//(copies*WIDTH)

def placement(plan,budgets,wave):
    """Assign disk independently of the GPU. Exact subset sum with binary grouped multiplicities."""
    need(len(budgets)==2 and len(plan)==5858)
    need(wave in (SEEDS,SEEDS[:2],SEEDS[2:]))
    copies=len(wave)
    groups=defaultdict(list);pos=0
    for j,(i,r,k,n,uuid) in enumerate(plan):
        need(j==i and pos==k and type(n) is int and n>0)
        groups[n].append(j);pos+=n
    cap0,cap1=[b.cap(copies) for b in budgets]
    lo=max(0,N-cap1);hi=min(N,cap0)
    need(pos==N and lo<=hi)
    target=min(hi,max(lo,(N+cap0-cap1)//2))
    reachable=1;trace=[];mask=(1<<(hi+1))-1
    for cnt in sorted(groups,reverse=True):
        g=groups[cnt];off=0;take=1
        while off<len(g):
            ix=tuple(g[off:off+take]);w=cnt*len(ix)
            if w<=hi:
                new=((reachable<<w)&mask)&~reachable
                if new:trace.append((new,w,ix));reachable|=new
            off+=len(ix);take*=2
    valid=reachable&~((1<<lo)-1)
    need(valid!=0)
    left=(valid&((1<<(target+1))-1)).bit_length()-1
    right=valid&~((1<<target)-1)
    best=min([x for x in (left,(right&-right).bit_length()-1) if x>=0],key=lambda x:(abs(x-target),x))
    pick=best;slots=[1]*len(plan)
    for new,w,ix in reversed(trace):
        if (new>>pick)&1:
            for i in ix:need(slots[i]==1);slots[i]=0
            pick-=w
    need(pick==0 and sum(p[3] for p in plan if slots[p[0]]==0)==best)
    used=[0,0]
    items=[]
    for (i,r,k,n,uuid),disk in zip(plan,slots):
        block=budgets[disk].granule
        used[disk]+=copies*((WIDTH*n+block-1)//block)*block
        items.append((i,k,n,uuid,disk))
    for b,v in zip(budgets,used):
        need(v+b.leave+b.scratch+b.manifests+b.training<=b.free)
    return tuple(items),tuple(used)
def digest(plan):
    return hashlib.sha256(json.dumps(plan,ensure_ascii=True,separators=(',',':')).encode()).hexdigest()
def rootcheck(fd):
    st=os.fstat(fd)
    need(stat.S_ISDIR(st.st_mode) and st.st_mode&0o077==0)
    return st.st_dev,st.st_ino
def name(s,i):
    need(s in SEEDS and type(i) is int and 0<=i<5858)
    return f'{s}_{i:04d}.full60'
def locked_read(fd,nm,length):
    f=os.open(nm,os.O_RDONLY|os.O_NOFOLLOW|os.O_CLOEXEC,dir_fd=fd)
    try:
        st=os.fstat(f)
        need(stat.S_ISREG(st.st_mode) and st.st_size==length and st.st_nlink==1 and st.st_mode&0o077==0)
        with os.fdopen(f,'rb',closefd=False) as stream:
            d=hashlib.sha256()
            while True:
                data=stream.read(1048576)
                if not data:break
                d.update(data)
            end=os.stat(nm,dir_fd=fd,follow_symlinks=False)
            need((st.st_dev,st.st_ino,st.st_mtime_ns,st.st_ctime_ns,st.st_size)==
                 (end.st_dev,end.st_ino,end.st_mtime_ns,end.st_ctime_ns,end.st_size))
            return d.hexdigest()
    finally:os.close(f)

class Store:
    """The authenticated caller owns both descriptors, budget, write sequence and durable receipt sink."""
    def __init__(self,fds,approved_roots,items,expected_digest,authority,wave):
        self.fds=tuple(fds);self.roots=tuple(approved_roots);self.authority=authority
        need(tuple(map(rootcheck,fds))==self.roots and len({r[0] for r in self.roots})==2)
        self.wave=wave
        self.items=items;self.assignment=digest((wave,items));need(self.assignment==expected_digest)
    @contextmanager
    def window(self,i,k,n,seed,card):
        need(seed in self.wave)
        ii,kk,nn,cc,d=self.items[i]
        need((i,k,n,card)==(ii,kk,nn,cc))
        fd=self.fds[d];nm=name(seed,i);length=n*WIDTH
        need(rootcheck(fd)==self.roots[d])
        v=os.fstatvfs(fd)
        need(self.authority.reserve_verified(self.assignment,seed,i,d,length,v.f_bavail*v.f_frsize,v.f_favail) is True)
        # File is invisible to consumers until independent completion. Interrupted files stay quarantined.
        f=os.open(nm,os.O_CREAT|os.O_WRONLY|os.O_EXCL|os.O_NOFOLLOW|os.O_CLOEXEC,0o600,dir_fd=fd)
        with os.fdopen(f,'wb') as s:
            yield s
            s.flush();os.fsync(s.fileno());need(s.tell()==length)
        os.fsync(fd)
        hx=locked_read(fd,nm,length)
        need(self.authority.match_and_record(self.assignment,seed,i,k,n,card,d,hx) is True)
    def close_manifest(self,seed,verified_receipts):
        need(seed in self.wave and len(verified_receipts)==5858)
        position=0
        for i,(unit,expected) in enumerate(zip(verified_receipts,self.items)):
            j,k,n,card,d=expected
            need(j==i and k==position and tuple(unit['placement'])==expected and unit['seed']==seed)
            need(unit['assignment']==self.assignment and self.authority.validate_receipt(unit) is True)
            need(locked_read(self.fds[d],name(seed,i),n*WIDTH)==unit['sha256'])
            position+=n
        need(position==N)
        return digest(verified_receipts)
