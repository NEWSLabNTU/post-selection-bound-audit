"""Disk roundtrip in an ephemeral directory containing synthetic means only."""
import hashlib, importlib.util, os, tempfile, sys
from pathlib import Path
import numpy as np
D=Path(__file__).resolve().parent
def load(path):
    m=importlib.util.spec_from_file_location('means',path)
    mod=importlib.util.module_from_spec(m)
    m.loader.exec_module(mod)
    return mod
m=load(D/'means.py')
def check(v):
    if not v:raise AssertionError('fixture')
def sha(b):return hashlib.sha256(b).hexdigest()
n=9
kw=dict(n=n,key_sha=sha(b'ordered fixture'),package_sha=sha(b'fixture three'),primary_sha=sha(b'fixture receipt'))
src={}
for s in m.SEEDS:
    for j,k in enumerate(m.MENUS):
        x=np.array([0.,np.nan,np.nan,1.,2.,(s%10)*.5,j*.01,0.,np.nextafter(6.,7.)])
        reason=[None,'no_pool','nonfinite_v0']+[None]*6
        x.flags.writeable=False
        src[s,k]=(s,k,kw['key_sha'],x,reason)
focus=(m.SEEDS[1],'calibrated')
def exercise(d,test):
    data=dict(src)
    calls=[]
    class Corrupt:
        def __init__(self,f):self.f=f
        def __getattr__(self,k):return getattr(self.f,k)
        def __enter__(self):return self
        def __exit__(self,*a):self.f.close()
        def write(self,b):
            if self.f.tell()==0:
                fields=list(m.HEADER.unpack(b))
                if test=='menu':fields[2]=1
                if test=='seed':fields[1]+=1
                if test=='anchor':fields[4]=bytes(32)
                b=m.HEADER.pack(*fields)
            elif self.f.tell()==m.HEADER.size:
                fields=list(m.ROW.unpack(b))
                if test=='value':fields[-1]=0.25
                if test=='sign':fields[-1]=-0.
                if test=='order':fields[0]=1
                if test=='valid':fields[1]=0
                if test=='why':fields[2]=1
                if test=='write':raise OSError('test')
                b=m.ROW.pack(*fields)
            return self.f.write(b)
        def flush(self):
            if test=='cut':self.f.truncate(self.f.tell()-1)
            if test=='long':self.f.write(b'!')
            return self.f.flush()
    def new(s,k):
        calls.append((s,k))
        if (s,k)==focus and test=='open':raise PermissionError()
        f=(d/(str(s)+k)).open('xb+')
        if os.name=='posix':os.fchmod(f.fileno(),0o600)
        return Corrupt(f) if (s,k)==focus and test!='ok' else f
    if test=='missing':data.pop(focus)
    if test=='tag':
        data[focus]=src[m.SEEDS[0],'swap']
        try:m.save(new,data,**kw)
        except m.Integrity:
            check(not calls)
            return
        raise AssertionError(test)
    result=m.save(new,data,**kw)
    check(len(calls)==len(set(calls))==len(data))
    for (s,k),record in result.items():
        if (s,k)==focus and test!='ok':
            check(record['status']=='unavailable')
            continue
        check(record['status']=='readback' and record['missing']==2 and record['rows']==n)
        check(sha((d/(str(s)+k)).read_bytes())==record['sha256'])
with tempfile.TemporaryDirectory(dir=D) as root:
    tests='ok menu seed anchor value sign order valid why write cut long open missing tag'.split()
    for case in tests:
        dest=Path(root)/case
        dest.mkdir()
        exercise(dest,case)
print('MEANS',sha((D/'means.py').read_bytes()))
print('PC fixture 3 seeds x 3 menus x 9 synthetic windows, exact readback, 14 isolated or rejected cases',tests)
print('No label, ledger, real grant, service, draw or study input.')
