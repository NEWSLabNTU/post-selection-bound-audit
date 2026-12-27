"""Section 6. PC synthetic candidate only. No opener, grant, or CLI.
The private host authenticates three package identities, ordered key streams,
a successful main commit and the additional write scope before any handoff.
No key, draw, donor, action, error field or cosine is serialized.
"""
import hashlib
import math
import os
import stat
import struct

SEEDS=(20261006,20261007,20261008)
MENUS=('swap','native','calibrated')
REASON=(None,'no_pool','nonfinite_v0','missing','nonfinite','invalid','failure')
PLAN=bytes.fromhex('e4a3204dc89338b5938cb5f4253dca81e7bcecba11626a1486dcdaeec301cf10')
HEADER=struct.Struct('<8sIBI32s32s32s32s')
ROW=struct.Struct('<IBBd')
MAGIC=b'WF7BHP01'
class Integrity(ValueError):
    pass

def require(cond):
    if not cond:
        raise Integrity('donor mean identity or value')

def pin(value):
    require(type(value) is str and len(value)==64 and bytes.fromhex(value).hex()==value)
    return bytes.fromhex(value)

def check_file(f):
    s=os.fstat(f.fileno())
    require(stat.S_ISREG(s.st_mode) and s.st_nlink==1)
    if os.name=='posix':
        require(s.st_uid==os.geteuid() and stat.S_IMODE(s.st_mode)==0o600)
    return s.st_dev,s.st_ino,s.st_size

def snapshot(source,seed,menu,n,key_sha):
    # Source identity comes from the producer, independently of the destination.
    s,m,order,values,reasons=source
    require((s,m,order)==(seed,menu,key_sha) and len(values)==len(reasons)==n)
    require(values.shape==(n,) and values.dtype.name=='float64')
    rows=[]
    for i in range(n):
        x,why=float(values[i]),reasons[i]
        require(why in REASON and ((why is None and math.isfinite(x) and x>=0) or
                                  (why is not None and math.isnan(x))))
        rows.append((x,why))
    return tuple(rows)

def begin(seed,menu,n,key_sha,package_sha,primary_sha):
    require(type(n) is int and n>0 and seed in SEEDS and menu in MENUS)
    return (MAGIC,seed,MENUS.index(menu),n,pin(key_sha),pin(package_sha),pin(primary_sha),PLAN)

def write(f,head,rows):
    digest=hashlib.sha256()
    def put(data):
        require(f.write(data)==len(data))
        digest.update(data)
    put(HEADER.pack(*head))
    for i,(x,why) in enumerate(rows):
        put(ROW.pack(i,int(why is None),REASON.index(why),x if why is None else math.nan))
    f.flush()
    os.fsync(f.fileno())
    return digest.hexdigest()

def readback(f,identity,head,expected,written):
    # Decode from the read side and compare every field against the original
    # independent projection. A self-consistent checksum is insufficient.
    n=len(expected)
    state=(*identity,HEADER.size+n*ROW.size)
    require(check_file(f)==state and f.seek(0)==0)
    h=hashlib.sha256()
    def take(nbytes):
        data=f.read(nbytes)
        require(len(data)==nbytes)
        h.update(data)
        return data
    require(HEADER.unpack(take(HEADER.size))==head)
    missing=0
    for i,(value,reason) in enumerate(expected):
        index,valid,code,seen=ROW.unpack(take(ROW.size))
        require(index==i and valid==int(reason is None) and code==REASON.index(reason))
        if valid:
            require(math.isfinite(seen) and seen.hex()==value.hex())
        else:
            require(math.isnan(seen))
            missing+=1
    require(f.read(1)==b'' and check_file(f)==state and h.hexdigest()==written)
    return dict(status='readback',sha256=written,rows=n,missing=missing)

def save(open_new,sources,*,n,key_sha,package_sha,primary_sha):
    """New independent handles only. The host retains failed writes privately.
    A mismatch in externally bound keys or authority is fatal before any write.
    Receipt metadata stay private. This function never retries or seals a grant.
    """
    require(type(n) is int and n>0)
    pin(key_sha)
    pin(package_sha)
    pin(primary_sha)
    pairs=[(s,m) for s in SEEDS for m in MENUS]
    require(set(sources)<=set(pairs))
    for s,m in pairs:
        if (s,m) in sources:
            require(sources[s,m][:3]==(s,m,key_sha))
    receipt={}
    for s,m in pairs:
        phase='source'
        try:
            head=begin(s,m,n,key_sha,package_sha,primary_sha)
            expected=snapshot(sources[s,m],s,m,n,key_sha)
            phase='open'
            with open_new(s,m) as f:
                dev,ino,size=check_file(f)
                require(size==0 and f.tell()==0)
                phase='write'
                digest=write(f,head,expected)
                phase='verify'
                status=readback(f,(dev,ino),head,expected,digest)
                phase='close'
            receipt[s,m]=status
        except Exception as exc:
            receipt[s,m]=dict(status='unavailable',phase=phase,reason=type(exc).__name__)
    return receipt
