"""118 independent proposal. No CLI. B1 and B2 use distinct approvals and input sets.
Stream final bytes once. Keep interrupted artefacts, no recovery, deletion or implicit export."""
import hashlib,json,os,stat,struct,math
from contextlib import contextmanager
from types import SimpleNamespace
import numpy as np
from . import b12,b3
from .storage import need,rootcheck,WIDTH,SEEDS,name,digest,Budget,placement
NTRAIN=36854
def plan(original,available,quota,blocks,inodes,leave,scratch,manifests,training,wave):
    # All reservations are per volume. Deduct only future bytes. Never subtract already used space twice.
    budgets=tuple(Budget(min(f,q),b,l,t,s,m) for f,q,b,l,s,m,t in zip(
        available,quota,blocks,leave,scratch,manifests,training,strict=True))
    items,used=placement(b12.layout(original),budgets,wave)
    for d in (0,1):
        need(sum(len(wave) for x in items if x[4]==d)<=inodes[d]) # after non-window reservation
    return items,used,digest((wave,items))

def read_full(stream,ordinal,identity):
    data=stream.read(5845)
    need(len(data)==5845 and data[5813:]==identity)
    ix,top=struct.unpack_from('<IB',data)
    xy=np.frombuffer(data,dtype='<f8',count=720,offset=5).reshape(6,60,2)
    p=struct.unpack_from('<6d',data,5765)
    need(ix==ordinal and 0<=top<6 and np.isfinite(xy).all() and all(map(math.isfinite,p)))
    need(p.index(max(p))==top)
    return data,xy,np.asarray(p),top

@contextmanager
def held(fd,root,nm,length):
    need(rootcheck(fd)==root)
    f=os.open(nm,os.O_RDONLY|os.O_NOFOLLOW|os.O_CLOEXEC,dir_fd=fd)
    def sig(v):return v.st_dev,v.st_ino,v.st_size,v.st_mtime_ns,v.st_ctime_ns
    with os.fdopen(f,'rb') as src:
        st=os.fstat(f)
        need(stat.S_ISREG(st.st_mode) and stat.S_IMODE(st.st_mode)==0o600 and st.st_nlink==1 and st.st_size==length)
        yield src
        need(src.tell()==length and src.read(1)==b'')
        need(sig(st)==sig(os.stat(nm,dir_fd=fd,follow_symlinks=False)) and rootcheck(fd)==root)

def b1_close(site,seed,original,items,expected,fd,roots,receipts,wave):
    # Rebuild all window identities in original order during the authorized close; no derivative copy.
    need(seed in SEEDS and len(roots)==len(fd)==2 and len({a for a,b in roots})==2)
    need(seed in SEEDS[1:] and wave==(seed,))
    need(site.permitted_full_readback(seed,roots,expected) is True and digest((wave,items))==expected)
    need(len(receipts)==len(items)==5858)
    raw=b12.layout(original);count=0;ids=hashlib.sha256();full=hashlib.sha256()
    for (i,row,k,n,card),entry,rc in zip(raw,items,receipts,strict=True):
        d=entry[-1]
        need(d in (0,1) and tuple(entry)==(i,k,n,card,d) and k==count)
        need(rc['seed']==seed and tuple(rc['placement'])==tuple(entry) and rc['assignment']==site.window_assignment(i))
        need(site.validate_receipt(rc) is True)
        local=hashlib.sha256()
        from barrier22 import section
        need(d==1 and seed==20261008 and site.archive.consumed==k*5845)
        with section(site.archive,n*5845) as src:
            for key,roster,o,a in b3.actions(row):
                fields=['DenseTNT',seed,b12.WEIGHTS[seed],row['window_id'],row['scenario_id'],
                        row['sdc_id'],20,row['pose'],key,list(roster),o,a]
                tag=hashlib.sha256(json.dumps(fields,separators=(',',':'),ensure_ascii=False,allow_nan=False).encode()).digest()
                z,_,_,_=read_full(src,count,tag)
                local.update(z);ids.update(tag);full.update(z);count+=1
        need(count==k+n and local.hexdigest()==rc['sha256'])
    need(count==3299254)
    return dict(seed=seed,full=full.hexdigest(),physical=ids.hexdigest(),rows=count,bytes=count*WIDTH,receipts=digest(receipts))

def member(seed,key,i):
    root,scenario,sdc=key
    return hashlib.sha256(b12.wire(['DenseTNT','train',seed,b12.WEIGHTS[seed],i,root,scenario,sdc,20])).digest()
def filename(seed):
    need(seed in SEEDS)
    return 'train-'+str(seed)+'.full60'
class TrainingStream:
    def __init__(self,seed,stream,approved_keys):
        self.s,self.f,self.keys,self.i,self.h=seed,stream,approved_keys,0,hashlib.sha256()
    def append(self,key,x,p,best):
        need(self.i<NTRAIN and self.keys[self.i]==key)
        z=struct.pack('<IB',self.i,best)+x.tobytes()+p.tobytes()+member(self.s,key,self.i)
        need(len(z)==WIDTH and self.f.write(z)==WIDTH)
        self.i+=1;self.h.update(z)
        return True
@contextmanager
def training_output(site,seed):
    fd,root,ordered=site.bound_training_output(seed)
    need(rootcheck(fd)==root and len(ordered)==len(set(ordered))==NTRAIN)
    need(site.capacity_and_private_scope(seed,root,NTRAIN*WIDTH) is True)
    f=os.open(filename(seed),os.O_CREAT|os.O_EXCL|os.O_NOFOLLOW|os.O_WRONLY|os.O_CLOEXEC,0o600,dir_fd=fd)
    with os.fdopen(f,'wb') as dst:
        writer=TrainingStream(seed,dst,ordered)
        yield writer
        need(writer.i==NTRAIN and dst.tell()==NTRAIN*WIDTH)
        dst.flush();os.fsync(f)
    os.fsync(fd)
    need(site.record_closed(seed,root,writer.h.hexdigest(),NTRAIN*WIDTH) is True)
def train_rows(seed,fd,root,order,want):
    # Only the signed in-domain consumer. It must exhaust this iterator before committing.
    need(len(order)==len(set(order))==NTRAIN and len({a[0] for a in order})==100)
    h=hashlib.sha256()
    with held(fd,root,filename(seed),NTRAIN*WIDTH) as src:
        for i,key in enumerate(order):
            z,x,p,t=read_full(src,i,member(seed,key,i))
            h.update(z)
            yield SimpleNamespace(key=key,xy60=x,scores=p,top=t)
    need(h.hexdigest()==want)
class B2:
    def __init__(self,authority):
        self.control=authority
    def __getattr__(self,k):return getattr(self.control,k)
    def private_training_predictions(self,seed):return training_output(self.control,seed)
    def ordered_training_pairs(self,seed):
        fd,root,order,h=self.control.bound_private_receipt(seed)
        common=self.control.approved_training_targets(seed,order)
        for p,g in zip(train_rows(seed,fd,root,order,h),common,strict=True):
            need(g.key==p.key)
            yield p.key,g,p
