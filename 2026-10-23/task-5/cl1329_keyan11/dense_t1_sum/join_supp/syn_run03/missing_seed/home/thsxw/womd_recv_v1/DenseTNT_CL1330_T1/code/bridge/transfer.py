"""CL1308 local source only. No entry point, connection, credentials, automatic retry or authority.
An external original-domain controller must authenticate the release, transport and one-use channel.
"""
import hashlib,json,math,os,re,stat
from pathlib import Path
from types import SimpleNamespace as NS
from contextlib import contextmanager

SEEDS=(20261006,20261007,20261008)
WEIGHTS=dict(zip(SEEDS,(
 '3483cbf8639bfbacfd0acde5fe226f5d241a386bb371cdb0ea5c3004bc0a97ce',
 '9835d5fcee321f277b0b3d1989c724b3bb51f1bb28b5fc961be7edc52178a156',
 '205d819a7d18e8fcd91ff32821af4c37b4dac5b77dd66573f994086072293d0d')))
N=3299254
SIZE=N*2933
INDEX='7ebad77db0aa01e62e54ea1ddfd7ac60b07f1ac62f667f02bea2df6a30daff90'
ACT='36419fc0410243d129e1d4e4256e21ac088d70d78f62f9b28cf83f298ec7ab1a'
B1='0ff830ded961471952a148495457f842ded9479114652290241253afd2f2df03'
B2='3f711cce5d42799ef3b476b409df953bbf663973d644af6613a0436c4ab664b0'
# Administrative identity only. No substitution for approved origin, closures or review.
START_B1='be8b3c41f5d3afe5e15c58459fd44eb870af7d93223271688ab766a8439f6c40'
START_B2='a1f26090d1bc91c7250d0e5709dffea89a92b7538f5f2d144dbbdbc04f52831a'
COMPLETE_B2='5e62cbdbcfe8ee3000b8387c26db15dde692d5056563fa1dfd6b0c2bd394b3a1'
GEN='bbbc584f310ec84c2f025b97e9f5d1b8d4a40c9bb3b30f402e211c5a734d0878'
RECEIVE='853657b23a442e9c8e44accf237057177c944f708aad89343103764a6a77c649'
def need(q):
    if not q:raise ValueError('hold this scope')
def sha(b):return hashlib.sha256(b).hexdigest()
def compact(x):return json.dumps(x,ensure_ascii=False,separators=(',',':'),allow_nan=False).encode()
def pinned(h):need(isinstance(h,str) and re.fullmatch('[0-9a-f]{64}',h))
def names(s):
    need(s in SEEDS)
    prefix='densetnt_'+str(s)
    return prefix+'_first30.bin',prefix+'_windows.jsonl',prefix+'_manifest.json'
def roster(raw):
    need(sha(raw)==INDEX)
    rows=list(map(json.loads,raw.splitlines()))
    need(len(rows)==len({r['window_id'] for r in rows})==5858)
    for r in rows:
        ids=r['roster'];outside=r['outside'];n=len(ids)-1
        need(r['window_id']==r['scenario_id'] and r['anchor']==20 and ids[0]==r['sdc_id'])
        need(0<=n<=31 and (not outside or n==31) and len(set(ids+outside))==len(ids+outside))
        need(all(type(i) is int for i in ids+outside) and r['actions']==1+2*n+n*len(outside))
        need(len(r['pose'])==3 and all(map(math.isfinite,r['pose'])))
    need(sum(r['actions'] for r in rows)==N)
    return rows

def source_identity(anchor,s):
    need(anchor['seed']==s and anchor['checkpoint_sha256']==WEIGHTS[s] and anchor['manifest']==B1)
    need(anchor['attempt']=='DT-B1-CL1307-a01' and anchor['native']==INDEX and anchor['actions']==ACT)
    for k in ('ticket','assignment','complete','close_result','environment','build','transfer_grant','transfer_code'):
        pinned(anchor[k])
    out=anchor['close']
    need((out['seed'],out['rows'],out['bytes'])==(s,N,N*5845))
    for k in ('receipts','physical','full'):pinned(out[k])
    return out

class Source:
    """cap.open_b1 returns a signed anchor, per-lane decoded window receipts and read-only roots.
    The controller checks the entire original ticket -> start -> spawn -> result -> exit -> complete chain.
    """
    def __init__(self,cap,s,pipe):
        from cl1306_keyan10.dense import b3,stream,storage,b12
        need(sha(Path(b3.__file__).read_bytes())==GEN)
        self.core=b3;self.cap=cap;self.pipe=pipe;self.stream=stream;self.storage=storage
        self.anchor,raw,lanes,self.fds=cap.open_b1(s,B1)
        self.close=source_identity(self.anchor,s)
        self.rows=roster(raw)
        self.roots=tuple(map(storage.rootcheck,self.fds))
        need(len({a for a,b in self.roots})==2 and list(map(list,self.roots))==self.anchor['roots'])
        wave=tuple(self.anchor['wave'])
        need(s in wave and wave in (SEEDS,SEEDS[:2],SEEDS[2:]))
        entries,used=storage.placement(b12.layout(raw),tuple(storage.Budget(**p) for p in self.anchor['budgets']),wave)
        need(storage.digest((wave,entries))==self.anchor['assignment'] and list(used)==self.anchor['used'])
        receipts=[]
        for card,lane in zip(b12.DEVICES,lanes,strict=True):
            need([tuple(r['placement']) for r in lane]==[e for e in entries if e[3]==card])
            need(storage.digest(lane)==self.anchor['lane_sha'][card])
            receipts.extend(lane)
        receipts.sort(key=lambda r:r['placement'][0])
        need(len(receipts)==5858 and storage.digest(receipts)==self.close['receipts'])
        self.units=[];self.parts=[];self.ids=hashlib.sha256()
        for e,r in zip(entries,receipts,strict=True):
            i,k,n,card,d=e
            need(r['seed']==s and r['assignment']==self.anchor['assignment'] and tuple(r['placement'])==e)
            pinned(r['sha256'])
            self.units.append(NS(start=k,count=n,disk=d,ordinal=i,digest=r['sha256']))
        self.m=NS(seed=s,checkpoint=WEIGHTS[s],signed=cap.verified_origin(self.anchor),window=self.units.__getitem__)
        need(self.m.signed is True)
    def independent_manifest(self,s):
        need(s==self.m.seed);return self.m
    def validate_whole_roots(self,m):
        return m is self.m and tuple(map(self.storage.rootcheck,self.fds))==self.roots
    def separate_r9_authority(self,m,receiver):
        return receiver is self and m is self.m and self.cap.claim_once(self.anchor,self.pipe) is True
    def registered_windows_in_source_order(self,m):return iter(self.rows)
    def independent_expected_weight(self,s):return WEIGHTS[s]
    def verify_assignment(self,u,i,s):return u is self.units[i] and i==len(self.parts) and s==self.m.seed
    @contextmanager
    def locked_source(self,u):
        d=u.disk;name=self.storage.name(self.m.seed,u.ordinal)
        with self.stream.held(self.fds[d],self.roots[d],name,5845*u.count) as f:
            def read(n):
                z=f.read(n)
                if n==5845:
                    need(len(z)==n);self.ids.update(z[5813:])
                return z
            yield NS(read=read)
    def validate_independent_window(self,u,keys,short):
        self.parts.append([u.start,u.count,keys,short,u.digest])
        return True
    def confirm_global(self,m,full,r9):
        need(full==self.close['full'] and self.ids.hexdigest()==self.close['physical'] and len(self.parts)==5858)
        self.footer=dict(source=self.anchor,parts=self.parts,stream_sha256=r9,bytes=SIZE)
        return True
    def transfer(self):
        # The pipe frames a private descriptor after payload and receives a separate receiver acknowledgement.
        need(self.core.inspect(self,self.m.seed,self) is True)
        return self.ack
    def write(self,data):
        need(len(data)==2933);return self.pipe.write(data)
    def close_and_reconcile(self,n,h):
        need(n==SIZE and self.footer['stream_sha256']==h)
        self.ack=self.cap.finish_and_check_ack(self.pipe,self.footer)
        return self.ack is True

def private_root(path):
    p=Path(path)
    need(p.is_absolute() and p.resolve(strict=True)==p and p.parent==Path('/home/thsxw/womd_recv_v1'))
    need(p.name!='densetnt' and re.fullmatch('densetnt_b_[a-z0-9_]+',p.name))
    st=p.stat()
    need(stat.S_ISDIR(st.st_mode) and stat.S_IMODE(st.st_mode)==0o700 and st.st_uid==os.getuid())
    return p

def create(root,name,blocks,n):
    p=root/name
    need(p.parent==root)
    h=hashlib.sha256();count=0
    fd=os.open(p,os.O_CREAT|os.O_EXCL|os.O_WRONLY|os.O_NOFOLLOW,0o600)
    with os.fdopen(fd,'wb') as f:
        for b in blocks:
            need(0<len(b)<=n-count and f.write(b)==len(b));count+=len(b);h.update(b)
        need(count==n);f.flush();os.fsync(fd)
    d=os.open(root,os.O_DIRECTORY|os.O_NOFOLLOW)
    try:os.fsync(d)
    finally:os.close(d)
    return h.hexdigest()

class Receiver:
    """Separate one-use 241 intake. Quarantine is the sole copy. No accepted marker on partial input."""
    def __init__(self,cap,s,root):
        self.cap=cap;self.s=s;self.root=private_root(root)
        self.file,self.index,self.manifest=names(s)
    def separate_receiving_permission(self,m):return self.cap.verified_intake(m.seed,self.root,self.footer)
    def anchored_dense_weight(self,s):return WEIGHTS[s]
    def validate_whole_manifest(self,m):return m is self.m and m.seed==self.s and m.r9_sha256==self.wire
    def independent_source_rows(self):return iter(self.rows)
    def registered_actions(self,r):
        # Legacy CL1257 key hash differs from the physical B1 identity digest.
        legacy=hashlib.sha256();count=0
        for label,used,old,new in self.actions(r):
            k=[r['window_id'],r['sdc_id'],20,label,list(used),old,new]
            fields=['DenseTNT',self.s,WEIGHTS[self.s],r['window_id'],r['scenario_id'],r['sdc_id'],20,
                    r['pose'],label,list(used),old,new]
            self.physical.update(hashlib.sha256(compact(fields)).digest())
            legacy.update((json.dumps(k,separators=(',',':'))+'\n').encode())
            count+=1
            yield label,used,old,new
        u=self.units[len(self.entries)]
        need(count==u.count==r['actions'])
        self.entries.append(dict(window_id=r['window_id'],start=u.start,rows=count,key_sha256=legacy.hexdigest(),
                                 bytes_sha256=u.short_sha256,physical_sha256=u.key_sha256,full_sha256=u.full))
    def independent_acceptance(self,s,m,h):
        need(h==self.wire and s==self.s and len(self.entries)==5858)
        need(self.physical.hexdigest()==self.footer['source']['close']['physical'])
        def sig(a):return a.st_dev,a.st_ino,a.st_nlink,a.st_size,a.st_mtime_ns,a.st_ctime_ns
        need(sig(self.before)==sig((self.root/self.file).lstat()))
        raw=b''.join(compact(e)+b'\n' for e in self.entries)
        ix=create(self.root,self.index,[raw],len(raw))
        obj=dict(model='densetnt',seed=s,file=self.file,source=self.footer['source'],stream_sha256=h,
                 index_sha256=ix,bytes=SIZE,rows=N,row_bytes=2933,windows=5858,footer_sha256=sha(compact(self.footer)))
        raw=compact(obj)
        mh=create(self.root,self.manifest,[raw],len(raw))
        return self.cap.commit_intake_once(s,self.root,mh,ix,h,obj['footer_sha256'])
    def accept(self,channel):
        # Provider permits exact raw payload framing only. No network or signing implementation here.
        from cl1306_keyan10.dense import receive
        need(sha(Path(receive.__file__).read_bytes())==RECEIVE)
        need(self.cap.claim_intake_once(self.s,self.root,channel,SIZE) is True)
        self.rows=roster(self.cap.independent_native(INDEX))
        self.actions=self.cap.original_actions(ACT)
        import sys
        need(sha(Path(sys.modules[self.actions.__module__].__file__).read_bytes())==ACT)
        self.wire=create(self.root,self.file,channel.payload_until_boundary(),SIZE)
        self.footer=self.cap.authenticate_footer_and_eof(channel,self.s,self.wire)
        from .anchors22 import validate_family, verify_anchor
        pin=self.cap.p['B1_closes']
        validate_family(self.footer['source']['lineage'],pin)
        verify_anchor(self.footer['source'],self.s,pin)
        self.physical=hashlib.sha256()
        parts=self.footer['parts'];need(len(parts)==5858 and self.footer['bytes']==SIZE)
        self.units=[];self.entries=[]
        for k,n,keys,short,full in parts:
            for hx in (keys,short,full):pinned(hx)
            self.units.append(NS(start=k,count=n,key_sha256=keys,short_sha256=short,full=full))
        self.m=NS(seed=self.s,checkpoint=WEIGHTS[self.s],window=self.units.__getitem__,r9_sha256=self.footer['stream_sha256'])
        fd=os.open(self.root/self.file,os.O_RDONLY|os.O_NOFOLLOW)
        with os.fdopen(fd,'rb') as f:
            a=os.fstat(fd)
            need(a.st_size==SIZE and a.st_nlink==1 and stat.S_ISREG(a.st_mode))
            self.before=a
            return receive.receive(f,self,self.m)
