"""B3 local-only candidate. Reuses the unmodified physical row generator and original pipe.
The active controller and intake must both pin the same signed lineage and code.
A real transport still requires original on-site binding of the records to the grant.
"""
from pathlib import Path
from types import SimpleNamespace as NS
from contextlib import contextmanager
import os, stat, hashlib
from .transfer import Source, SEEDS, WEIGHTS, N, ACT, GEN, INDEX, pinned, sha, roster, need
from .lineage22 import RUN, OLD, proof_hash, local_route, provenance

def verify_anchor(a,s,expected):
    pinned(expected)
    need(provenance(a['lineage'])==expected)
    e=a['lineage']['seeds'][str(s)]
    need(s in SEEDS and e['id']==a['attempt']==RUN[SEEDS.index(s)])
    need(a['seed']==s and a['native']==INDEX and a['actions']==ACT)
    need(a['checkpoint_sha256']==WEIGHTS[s])
    for k in ('ticket','assignment','manifest','close_result','environment','build','start','roots','complete'):
        need(a[k]==e[k])
    for k in ('transfer_grant','transfer_code'):pinned(a[k])
    c=a['close']
    need(proof_hash(c)==e['close_hash'])
    if s==SEEDS[2]:
        from .origin23 import profile
        profile(e)
        need(c.get('storage','local')==e['storage'] and c.get('catalogue')==e['relay']['catalogue'])
    need((c['seed'],c['rows'],c['bytes'])==(s,N,N*5845))
    for k in ('receipts','physical','full'):pinned(c[k])
    return c

class LocalSource(Source):
    """Local full60 route. Never fall back to a different copy on a missing file."""
    def __init__(self,cap,s,pipe,expected,anchor,raw,old_items,entries,prefix_raw,receipts):
        from cl1306_keyan10.dense import b3,stream,storage,b12
        need(sha(Path(b3.__file__).read_bytes())==GEN)
        self.cap,self.pipe,self.anchor,self.core=cap,pipe,anchor,b3
        self.stream,self.storage=stream,storage
        self.close=verify_anchor(anchor,s,expected)
        signed=cap.verified_origin(anchor)
        need(signed is True)
        self.rows=roster(raw)
        lineage=anchor['lineage']
        route=local_route(s,b12.layout(raw),old_items,entries,prefix_raw,receipts,lineage,expected,self.close)
        self.slots={}
        self.units=[]
        for run,d,i,k,n,card,assignment,h in route:
            key=(run,d)
            if key not in self.slots:
                need(run in RUN and (run==RUN[SEEDS.index(s)] or (s==SEEDS[1] and run==OLD)))
                if run==RUN[1]:need(d==1)
                evidence=lineage['old'] if run==OLD else lineage['seeds'][str(s)]
                root=Path(('/home/thsxw','/mnt/renegade/thsxw')[d])/('dense_B1_cl1306' if run==OLD else run)
                need(root.resolve(strict=True)==root)
                fd=os.open(root,os.O_RDONLY|os.O_DIRECTORY|os.O_NOFOLLOW|os.O_CLOEXEC)
                cap.stack.callback(os.close,fd)
                st=os.fstat(fd)
                need(os.path.samestat(root.lstat(),st) and st.st_uid==os.getuid() and stat.S_IMODE(st.st_mode)==0o700)
                identity=storage.rootcheck(fd)
                need(list(identity)==evidence['roots'][d] and all(identity!=v[1] for v in self.slots.values()))
                self.slots[key]=(fd,identity)
            self.units.append(NS(start=k,count=n,disk=d,source=key,ordinal=i,digest=h))
        self.parts=[]
        self.ids=hashlib.sha256()
        self.m=NS(seed=s,checkpoint=WEIGHTS[s],signed=signed,window=self.units.__getitem__)
    def validate_whole_roots(self,m):
        return m is self.m and all(self.storage.rootcheck(fd)==identity for fd,identity in self.slots.values())
    @contextmanager
    def locked_source(self,u):
        fd,identity=self.slots[u.source]
        name=self.storage.name(self.m.seed,u.ordinal)
        with self.stream.held(fd,identity,name,5845*u.count) as f:
            def read(n):
                data=f.read(n)
                if n==5845:
                    need(len(data)==n)
                    self.ids.update(data[5813:])
                else:need(n==1 and not data)
                return data
            yield NS(read=read)
