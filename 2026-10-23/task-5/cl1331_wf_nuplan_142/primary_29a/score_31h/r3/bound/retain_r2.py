"""WF held-out supplement candidate. No reader, directory access, release or grant.
The custody service owns one new, exclusive, private regular file per group.
It authenticates identity, root, expiry and purpose and seals successful digests.
Offsets are defined only against the matching presealed package and original order.
"""
import hashlib
import os
import stat
import struct
import numpy as np

SEEDS=(20261006,20261007,20261008)
ARMS=('C-med','N6','n6u','S','M1','M2','CG(F0)','CG_S')
NAMES=('action_ade_mm','calibrated_R_top1_mm','native_sse_mm2','arm_mm')
LABEL='补充分析，非登记终点'
# Original actions x (Top1,PW,min6), replacement Top1, native SSE (square millimeters),
# ARMS x (Top1 ADE,PW ADE,min6 ADE,Top1 FDE). All scalars are little endian f64.
HEADER=struct.Struct('<8sII32s32s')
ROW=struct.Struct('<IIIIB')
WHY=(None,'mask','missing','nonfinite','integrity')
def need(ok):
    if not ok:raise ValueError('scalar contract')
def digest(h):
    need(isinstance(h,str) and len(h)==64 and bytes.fromhex(h).hex()==h)
    return bytes.fromhex(h)

class Section:
    def __init__(self,f,group,count,package_sha,primary_sha):
        info=os.fstat(f.fileno())
        need(stat.S_ISREG(info.st_mode) and info.st_size==0 and info.st_nlink==1 and f.tell()==0)
        if os.name=='posix':
            need(info.st_uid==os.geteuid() and stat.S_IMODE(info.st_mode)==0o600)
        self.f=f
        self.ident=(info.st_dev,info.st_ino)
        self.sealed=False
        magic=b'WF7Bv2\0\0' if group==3 else b'WF7Bv1\0\0'
        self.head=HEADER.pack(magic,group,count,digest(package_sha),digest(primary_sha))
        self.write_hash=hashlib.sha256()
        self.length=0
        self.write(self.head)

    def write(self,b):
        need(not self.sealed and self.f.write(b)==len(b))
        self.length+=len(b)
        self.write_hash.update(b)

    def append(self,layout,value):
        seed,i,n,r,why=layout
        g=HEADER.unpack(self.head)[1]
        shape=((n,3),(r,),(),(len(ARMS),4))[g]
        x=np.asarray(value)
        need(x.dtype==np.float64 and x.shape==shape)
        need(not np.isinf(x).any() and not (x<0).any())
        if why is not None:need(np.isnan(x).all())
        self.write(ROW.pack(seed,i,n,r,WHY.index(why)))
        self.write(x.astype('<f8',copy=False).tobytes(order='C'))

    def verify(self,layouts,group):
        need(not self.sealed)
        self.sealed=True
        f=self.f
        f.flush()
        os.fsync(f.fileno())
        def check():
            st=os.fstat(f.fileno())
            need(self.ident==(st.st_dev,st.st_ino) and st.st_size==self.length and st.st_nlink==1)
        check()
        need(f.seek(0)==0)
        sha=hashlib.sha256()
        def take(size):
            b=f.read(size)
            need(len(b)==size)
            sha.update(b)
            return b
        need(take(HEADER.size)==self.head and HEADER.unpack(self.head)[1:3]==(group,len(layouts)))
        absent=0
        for s,i,n,r,why in layouts:
            need(ROW.unpack(take(ROW.size))==(s,i,n,r,WHY.index(why)))
            size=(3*n,r,1,4*len(ARMS))[group]
            values=np.frombuffer(take(8*size),dtype='<f8')
            absent+=int(np.isnan(values).sum())
        need(f.read(1)==b'' and sha.digest()==self.write_hash.digest())
        check()
        return dict(**(dict(arms=ARMS) if group==3 else {}),status='missing' if absent else 'verified',bytes=self.length,
                    sha256=sha.hexdigest(),rows=len(layouts),unavailable_cells=absent,reason='masked, missing or nonfinite scalar' if absent else None)

def save(open_new,packages,records,*,package_sha,primary_sha):
    """Post-commit only. Files are supplied by a separately authorized custodian.
    A failed or incomplete section cannot be reported as complete. Never retry.
    No identifiers, trajectories, targets, per-step errors or action FDE are written.
    """
    need(tuple(packages)==SEEDS)
    rows=packages[SEEDS[0]]['metadata']['rows']
    need(len(records)==len(rows)*len(SEEDS)>0)
    layouts=[]
    for k,rec in enumerate(records):
        s,i,key,m,rc,sse,arms,why=rec
        j,which=divmod(k,3)
        need(s==SEEDS[which] and i==j and key==rows[i]['key'] and why in WHY)
        w=packages[s]['windows'][i]
        n=len(w['actions'])
        r=31*rows[i]['excess']
        need(n>=1 and r>=0 and (n==32+r if r else n<=32))
        need(n-r==sum(a['kind']!='R' for a in w['actions']))
        layouts.append((s,i,n,r,why))
    result={}
    for g,name in enumerate(NAMES):
        phase='open'
        try:
            with open_new(name) as f:
                phase='write'
                writer=Section(f,g,len(layouts),package_sha,primary_sha)
                for layout,row in zip(layouts,records):
                    writer.append(layout,row[3+g])
                phase='readback'
                result[name]=writer.verify(layouts,g)
                phase='close'
        except Exception as e:
            result[name]=dict(status='unavailable',stage=phase,reason=type(e).__name__)
    return result
