from pathlib import Path
import os,stat,hashlib,subprocess,socket,time
M=Path('/home/thsxw/labdrive_home')
D=M/'CL1313_private.ZJKolBez'
R=D/'CL1322_08_private_full60'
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

import json,sys,resource,re,hmac,struct,subprocess
from batch08 import RAW,LOCAL,SEALED,EXTRA,UUID,preflight
TAG='DT-B1-CL1322-08-a01'
BASE=Path('/mnt/renegade/thsxw')/TAG
AREA=BASE/'all'
CODE=BASE/'package'
S=20261008
PY='/usr/bin/python3'
CHUNK=176*RAW  # Whole rows, ≤1 MiB per authenticated frame.
BUILD='b25676453264236af4e97c01add368e068bea73404ef29d6f3653271b0d9de9f'
def encode(x):return json.dumps(x,sort_keys=True,separators=(',',':'),allow_nan=False).encode()
def sha(b):return hashlib.sha256(b).hexdigest()
def pin(x):
    need(isinstance(x,str) and re.fullmatch('[a-f0-9]{64}',x) and len(set(x))>1)
    return x
def ident(p,n=None,nas=False):
    z=p.lstat()
    need(p.resolve(strict=True)==p and z.st_uid==1000090 and z.st_nlink==1 and stat.S_ISREG(z.st_mode))
    need(n is None or z.st_size==n)
    need(z.st_dev==(M if nas else BASE).stat().st_dev)
    if not nas:need(stat.S_IMODE(z.st_mode)==0o600)
    return [z.st_dev,z.st_ino,z.st_size,z.st_mtime_ns,z.st_ctime_ns]
def read(p,h=None):
    a=ident(p);need(a[2]<64000000)
    data=p.read_bytes()
    need(ident(p)==a and (not h or sha(data)==h))
    return data
def doc(p,h=None):return json.loads(read(p,h))
def fsyncdir(p):
    f=os.open(p,os.O_DIRECTORY|os.O_NOFOLLOW|os.O_RDONLY)
    try:os.fsync(f)
    finally:os.close(f)
def save(p,obj):
    b=encode(obj)
    with p.open('xb') as f:
        need(f.write(b)==len(b));f.flush();os.fsync(f.fileno())
    fsyncdir(p.parent)
    need(read(p)==b)
def stamp(j):return 'part%05d'%j
def loc(j,ext):return AREA/(stamp(j)+ext)
def window(i):
    need(type(i) is int and 0<=i<5858)
    return BASE/('20261008_%04d.full60'%i)
def stable():
    need(not any(os.path.lexists(AREA/k) for k in ('STOP','YIELD')))
    need(socket.gethostname()=='newslab-118-server' and os.getuid()==os.geteuid()==1000090)
    need(BASE.resolve(strict=True)==BASE and BASE.stat().st_uid==1000090 and stat.S_IMODE(BASE.stat().st_mode)==0o700)
    need(BASE.stat().st_dev==os.stat('/dev/nvme1n1p1').st_rdev)
def capacity(t,j,created,staged=0):
    stable()
    a,b=(domain() if created else site() for _ in range(2))
    q=t['limits'];v=os.statvfs(BASE)
    fs=os.statvfs(D)
    need(fs.f_favail==0 or fs.f_favail>len(t['ranges'])-j+32)
    need(fs.f_frsize>0 and fs.f_frsize<=1048576)
    need(len(t['ranges'])<=77)
    need(v.f_frsize==4096 and v.f_favail>t['inode_floor'][1]+5858)
    need(0<=staged<=LOCAL+SEALED)
    free=min(v.f_bavail*4096+staged,t['quota'][1])
    need(q['nas_reserve']>=1052420000000 and q['local_other']>=2000000000)
    need(q['temporary']>=2*EXTRA and q['nas_aux']>=1000000000)
    preflight(t['ranges'][j:],free,min(a,b,q['nas_ceiling']),q['local_other'],q['nas_reserve'],q['temporary'],q['nas_aux'])
    return [v.f_bavail*4096,min(a,b)]
"""Same selector embedded in each sealed package. Units are bytes after quota."""
def local23(free):
    if len(free)!=2 or any(type(x)!=int or x<=0 for x in free):
        raise ValueError('volume evidence')
    if free[1]>=17_000_000_000+512_000_000+19_296_333_824:
        return 'whole'
    caps=[(v-floor-512_000_000-5858*4095)//5845
          for v,floor in zip(free,(32_000_000_000,17_000_000_000))]
    if min(caps)>0 and sum(caps)>=3_299_254+65_536:
        return 'split'
    return None

# Either bound preserves the authorized per-batch maxima. At most 2*k+1
# groups because the sum of each adjacent pair exceeds the local cap.
PROFILES={'sealed':(3_000_000_000,3_100_000_000,13),
          'compact':(500_000_000,600_000_000,77)}
def choose23(free):
    local=local23(free)
    if local:return local
    for name,(windows,bundle,count) in PROFILES.items():
        if free[1]>=17_000_000_000+1_024_000_000+windows+bundle:
            return name
    return None

def eligible(free):return choose23(free)=='compact'
def validate_plan(t):
    need(t['storage']=='full60' and t['seed']==S and t['id']==TAG and t['split'] is False)
    need(t['block']==[4096,4096] and t['floor']==[32000000000,17000000000])
    need(t['roots'][1]==[BASE.stat().st_dev,BASE.stat().st_ino])
    need(sha(json.dumps([S,t['ranges']],separators=(',',':')).encode())==t['ranges_sha'])
    need(len(t['entries'])==5858 and t['assignment']==sha(json.dumps([[S],t['entries']],separators=(',',':')).encode()))
    need(t['b2']['build']==BUILD)
    pos=k=0
    for first,end,total,rounded in t['ranges']:
        need(first==pos and first<end<=5858)
        x=y=0
        for i,off,n,c,d in t['entries'][first:end]:
            need(i==pos and off==k and n>0 and c in UUID and d==1)
            pos+=1;k+=n;x+=n*RAW;y+=(n*RAW+4095)//4096*4096
        need((total,rounded)==(x,y) and y<=LOCAL)
    need((pos,k)==(5858,3299254))
def check_ticket(th):
    stable()
    t=doc(BASE/(pin(th)+'.json'),th);validate_plan(t)
    need(doc(AREA/'start')['ticket']==th and doc(BASE/'binding')['ticket']==th)
    need(doc(BASE/'reservation',t['registry'])['id']==TAG)
    return t
def mac(key,data):return hmac.digest(key,data,'sha256')
def signed(key,obj):return dict(body=obj,tag=mac(key,b'index'+encode(obj)).hex())
def unsign(key,d):
    need(hmac.compare_digest(d['tag'],signed(key,d['body'])['tag']))
    return d['body']
def key_open(t):
    p=BASE/'admit'/'full60.key'
    need(ident(p,32)[2]==32)
    return read(p,t['key_sha'])
def record(t,th,j,rows,phases):
    f,end,total,rounded=t['ranges'][j]
    sizes=[];offset=0
    for i,rc in zip(range(f,end),rows,strict=True):
        e=t['entries'][i]
        need(rc==dict(placement=e,seed=S,assignment=t['assignment'],sha256=pin(rc['sha256'])))
        n=e[2]*RAW
        sizes.append([e,offset,n,rc['sha256']]);offset+=n
    need(offset==total)
    return dict(id=TAG,seed=S,root=t['roots'][1],ticket=th,manifest=t['manifest'],registry=t['registry'],
                previous=t['previous'],weight=t['weight08'],build=BUILD,phases=phases,
                assignment=t['assignment'],route=t['route'],ranges=t['ranges_sha'],part=j,bounds=t['ranges'][j],
                layout=sizes,bytes=total,chunk=CHUNK,key_sha=t['key_sha'])
def chunks(ix):
    yield encode(ix)
    for e,_,length,h in ix['layout']:
        p=window(e[0]);sig=ident(p,length)
        dig=hashlib.sha256()
        with p.open('rb') as f:
            for at in range(0,length,CHUNK):
                n=min(CHUNK,length-at);b=f.read(n);need(len(b)==n);dig.update(b);yield b
            need(f.read(1)==b'')
        need(dig.hexdigest()==h and ident(p,length)==sig)
def cipher(key,th,j):
    from cryptography.hazmat.primitives.ciphers.aead import AESGCM
    return AESGCM(mac(key,b'CL1322/full60/part/'+bytes.fromhex(th)+struct.pack('>I',j)))
def pack(key,ix,path):
    # One fresh, exclusive key for this attempt, distinct derived key per batch.
    # Fixed-size chunk boundaries derive from the locally authenticated index.
    need(len(encode(ix))<=4194304)
    a=cipher(key,ix['ticket'],ix['part']);aad=hashlib.sha256(encode(ix)).digest()
    h=hashlib.sha256();n=0
    with path.open('xb') as f:
        for seq,plain in enumerate(chunks(ix)):
            z=a.encrypt(seq.to_bytes(12,'big'),plain,aad)
            n+=len(z);need((n+4095)//4096*4096<=SEALED and f.write(z)==len(z))
            h.update(z)
        f.flush();os.fsync(f.fileno())
    fsyncdir(path.parent)
    need(path.stat().st_blocks*512<=SEALED)
    return dict(index=ix,sha256=h.hexdigest(),size=n)
def decrypt(key,receipt,p,nas):
    ix=receipt['index'];a=cipher(key,ix['ticket'],ix['part'])
    header=encode(ix);aad=hashlib.sha256(header).digest()
    h=hashlib.sha256();seq=0;old=ident(p,receipt['size'],nas)
    with p.open('rb') as f:
        def take(n):
            nonlocal seq
            z=f.read(n+16);need(len(z)==n+16);h.update(z)
            result=a.decrypt(seq.to_bytes(12,'big'),z,aad);seq+=1
            return result
        need(take(len(header))==header)
        pos=0
        for e,k,n,dg in ix['layout']:
            need(pos==k and n==e[2]*RAW)
            local=hashlib.sha256()
            for offset in range(0,n,CHUNK):
                b=take(min(n-offset,CHUNK));local.update(b);pos+=len(b);yield b
            need(local.hexdigest()==dg)
        need(pos==ix['bytes'] and f.read(1)==b'' and h.hexdigest()==receipt['sha256'])
    need(ident(p,receipt['size'],nas)==old)
def verify(key,r,p,nas):
    for _ in decrypt(key,r,p,nas):pass
def upload(r,p,q):
    old=ident(p,r['size']);h=hashlib.sha256()
    with q.open('xb') as dst,p.open('rb') as src:
        while True:
            b=src.read(CHUNK)
            if not b:break
            h.update(b);need(dst.write(b)==len(b))
        dst.flush();os.fsync(dst.fileno())
    need(h.hexdigest()==r['sha256'] and ident(p,r['size'])==old)
    return ident(q,r['size'],True)
