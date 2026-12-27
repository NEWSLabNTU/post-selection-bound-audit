"""WF-O private output for review. Empty windows have index entries and no payload."""
from pathlib import Path
from hashlib import sha256
from contextlib import contextmanager
from types import SimpleNamespace as NS
from .binding import need
import os, json, io
import numpy as np
def enc(x):
    return json.dumps(x,sort_keys=True,separators=(',',':'),allow_nan=False).encode()+b'\n'
def put(p,raw):
    fd=os.open(p,os.O_WRONLY|os.O_CREAT|os.O_EXCL|os.O_NOFOLLOW,0o600)
    with os.fdopen(fd,'wb') as f:
        need(f.write(raw)==len(raw))
        f.flush()
        os.fsync(f.fileno())
    return sha256(raw).hexdigest()
def synced(root):
    fd=os.open(root,os.O_DIRECTORY|os.O_RDONLY|os.O_NOFOLLOW)
    try:os.fsync(fd)
    finally:os.close(fd)
class Writer:
    def __init__(self,root,header):
        self.root=Path(root)
        self.root.mkdir(mode=0o700)
        self.header=header
        self.rows=[]
        self.total=0
    def empty(self,i,key,offset):
        need(i==len(self.rows) and self.total==offset)
        self.rows.append(dict(id=key,offset=offset,keys=[],sha=None,reference=None))
        return True
    def append_and_sync(self,key,keys,t,p,a,ref):
        need(len(keys)==len(t)==len(p)==len(a)>0 and keys[0]['ordinal']==self.total)
        with io.BytesIO() as b:
            np.savez(b,t=t,p=p,a=a)
            h=put(self.root/('%04d.npz'%len(self.rows)),b.getvalue())
        self.rows.append(dict(id=key,offset=self.total,keys=keys,sha=h,reference=ref))
        self.total+=len(keys)
        return True
    def finish_separate_manifest(self,tally):
        need(self.total==tally['actions'] and len(self.rows)==tally['windows'])
        need(sum(bool(r['keys']) for r in self.rows)==tally['references']==tally['nonempty'])
        h=put(self.root/'INDEX.json',enc(dict(header=self.header,tally=tally,rows=self.rows)))
        synced(self.root)
        synced(self.root.parent)
        return h,tally
class Reader:
    def __init__(self,root,h,header):
        self.root=Path(root)
        b=(self.root/'INDEX.json').read_bytes()
        need(sha256(b).hexdigest()==h)
        z=json.loads(b)
        need(z['header']==header)
        self.rows,self.tally=z['rows'],z['tally']
        self.names={'INDEX.json'}
        self.pos=self.n=0
    def read_exact(self,i,key):
        d=self.rows[i]
        need(i==self.pos and d['id']==key and d['offset']==self.n)
        self.pos+=1
        if not d['keys']:
            need(d['sha'] is None and d['reference'] is None)
            return NS(keys=[],reference=None)
        name='%04d.npz'%i
        b=(self.root/name).read_bytes()
        need(sha256(b).hexdigest()==d['sha'])
        self.names.add(name)
        self.n+=len(d['keys'])
        with np.load(io.BytesIO(b),allow_pickle=False) as a:
            need(sorted(a.files)==['a','p','t'])
            return NS(keys=d['keys'],reference=d['reference'],trajectory=a['t'],probability=a['p'],top=a['a'])
    def exact_eof(self):
        return self.pos==len(self.rows) and set(os.listdir(self.root))==self.names
    def independent_receipt(self):
        need(self.exact_eof())
        return self.tally
