"""Private HP07-a05 sink. Only after authenticated admission. No private output to PC."""
import json, os, stat, hashlib, time
from pathlib import Path
from cl1306_keyan10.auto.core.pair import need
from cl1306_keyan10.auto.core import policy
from cl1306_keyan10.auto.core.bounds import SEEDS
import numpy as np
RUN='HP07-a05'
def wire(value):
    def convert(o):
        if isinstance(o,np.generic):return o.item()
        raise TypeError('not a scalar')
    return (json.dumps(value,default=convert,allow_nan=False,separators=(',',':'))+'\n').encode()
def sync(fd):os.fsync(fd)
def put(fd,leaf,payload):
    need('/' not in leaf and leaf not in ('','.','..'))
    f=os.open(leaf,os.O_WRONLY|os.O_CREAT|os.O_EXCL|os.O_NOFOLLOW,0o600,dir_fd=fd)
    with os.fdopen(f,'wb') as dst:
        need(dst.write(payload)==len(payload));dst.flush();sync(f)
    sync(fd)
    return hashlib.sha256(payload).hexdigest()
class Restricted:
    def __init__(self,fd,seed,grant,windows,companions):
        st=os.fstat(fd)
        need(stat.S_ISDIR(st.st_mode) and stat.S_IMODE(st.st_mode)==0o700 and st.st_uid==os.geteuid())
        self.fd,self.seed,self.grant=fd,seed,grant
        self.windows={w.key:w for w in windows};self.combo=companions
        need(seed in SEEDS and len(self.windows)==4817 and set(self.windows)==set(companions))
        self.layouts={}; self.indexed=0; self.done=False; self.h=hashlib.sha256()
        self.f=os.fdopen(os.open(str(seed)+'.idx',os.O_WRONLY|os.O_CREAT|os.O_EXCL|os.O_NOFOLLOW,0o600,dir_fd=fd),'wb')
        self.single_pos={k:0 for k in self.windows};self.combo_pos={k:0 for k in self.windows}
        self.extra={k:set() for k in self.windows}
    def verify_group_and_layout(self,key,ids,j,layout,stride):
        s,w,r,combo=key
        need(s==self.seed and ids[j]==key and not self.done)
        n=len(ids); window=self.windows[w]
        if r=='combo':
            q=self.combo_pos[w];old=sorted(self.combo[w])
            need(j==q and n==len(old) and combo==old[j])
            need(self.single_pos[w]==len(window.kind))
            self.combo_pos[w]+=1
        else:
            q=self.single_pos[w];need(q==r and j==r%128 and n==min(128,len(window.kind)-(r-j)))
            self.single_pos[w]+=1
        need(set(layout)==set(stride)=={'ego_in','agents_in','roads'})
        for k in layout:
            a,b=layout[k],stride[k]
            need(a[0][0]==n and b[0][0]==1 and a[0][1:]==b[0][1:] and a[2:]==b[2:])
        tag=wire([layout,stride])
        return self.layouts.setdefault(tag,len(self.layouts))
    def append_private_index(self,b):
        need(len(b)==48 and not self.done)
        self.indexed+=1;self.h.update(b)
        return self.f.write(b)
    def bind_extra_only(self,s,w,k):
        z=self.extra[w]
        need(s==self.seed and k not in self.combo[w] and k not in z and len(z)<3)
        z.add(k)
        return True
    def finalize_and_sync_restricted(self,n,counts,maxima):
        need(n==self.indexed==3139908+policy.EXPECTED[self.seed][0] and not self.done)
        need(all(self.single_pos[k]==len(w.kind) and self.combo_pos[k]==len(self.combo[k]) for k,w in self.windows.items()))
        need(sum(map(len,self.extra.values()))==counts['extra'])
        self.f.flush();need(self.f.tell()==48*n);sync(self.f.fileno());self.f.close();sync(self.fd)
        self.receipt=put(self.fd,str(self.seed)+'.summary',wire(dict(run=RUN,seed=self.seed,grant=self.grant,
            rows=n,index_sha256=self.h.hexdigest(),layouts=[json.loads(t) for t in self.layouts],
            counts=list(counts.items()),maxima=list(maxima.items()))))
        self.done=True
        return True
def combined(fd,grant,results,completed):
    need(set(completed)==set(SEEDS) and all(completed[s]['exit']==0 for s in SEEDS))
    out=[]
    for (x,y),table in results.items():
        if table is None:
            need('O' in (x,y));out.append([x,y,None]);continue
        need(len(table)==24)
        out.append([x,y,[[s,b,k,v.numerator,v.denominator] for (s,b,k),v in table.items()]])
    return put(fd,'closed.json',wire(dict(run=RUN,grant=grant,children=completed,bounds_mm=out,utc=int(time.time()))))
