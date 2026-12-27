"""In-memory reporting adapter. No private detail export. The caller supplies the
independent signed rosters, the limited history bridge, a packed-index writer and
an in-memory reducer. Public disclosure is a separate reviewed action.
"""
from itertools import zip_longest
from . import policy, bounds, independent
from .pair import stamp,need
import numpy as np

def differ(a,b):
    def prefix(v):
        return [] if v is None else [int(x) for x in v if x>=0]
    x,y=map(lambda c:prefix(c['path']),(a,b))
    first=next((j for j,(u,v) in enumerate(zip_longest(x,y),1) if u!=v),None)
    d={'N6':(a['n6_on'],b['n6_on'],stamp(a['step'])!=stamp(b['step'])),'divergence':first,
       'length':(len(x),len(y)),'first':x[:1]!=y[:1]}
    for k in policy.KS:
        p,q=a['rows'][k],b['rows'][k]
        d[k]=dict(gates=(bool(p),bool(q)),length=(len(p),len(q)),
                  reordered=set(p)==set(q) and p!=q, changed=a['keys'][k]!=b['keys'][k],
                  member_change=len(p)==len(q) and set(p)!=set(q))
    return d

class Stream:
    def __init__(self,reducer):
        self.r=reducer
        self.count=[0]*4
        self.paths={}
    def pair(self,key,ids,j,h,layout,stride,metrics):
        self.count[int(key[2]=='combo')]+=1
        self.r.add_pair(key,ids,j,h,layout,stride,metrics)
    def history(self,key,ho,hu):
        self.count[2]+=1
        self.r.add_history(key,ho,hu)
    def new_key(self,s,w,k):
        self.count[3]+=1
        self.r.record_unpaired(s,w,k)
    def window(self,s,w,choices,H,Fo,Fu,U,O,real,c):
        need((s,w) not in self.paths)
        self.paths[s,w]={'H':H,'Fo':Fo,'Fu':Fu,'U':U,'O':O}
        for k,t in real.items():
            for a in 'OU':
                self.r.old_top_only(s,w,k,a,1000*np.linalg.norm(t-c[a][k],axis=-1))
        for a,b in ('HO','OU','HU'):
            self.r.add_choice(s,w,a+b,choices[a],choices[b],differ(choices[a],choices[b]))
        self.r.final_change(s,w,self.paths[s,w])

def run_in_memory(mod,three,roster,second_roster,reducer):
    # Site layer must validate common roster, history authorization, process and GPU.
    stream=Stream(reducer)
    extra=0
    for s in bounds.SEEDS:
        with three.one_system(s) as (ad,ws,coeff):
            need([(w.key,w.rec,w.day) for w in ws]==roster)
            extra+=policy.system(mod,ad,s,ws,coeff,stream)[4]
    need(stream.count==[9419724,26709,9419724,extra] and extra<=36729)
    need(len(stream.paths)==14451 and list(roster)==list(second_roster))
    reports={}
    for x,y in [('H','U'),('H','Fo'),('Fo','Fu'),('Fu','U'),('O','U')]:
        if x=='O' and any(v['O'] is None for v in stream.paths.values()):
            reports[x,y]=None
            continue
        cert={}
        def emit(s,w,t):
            need((s,w) not in cert)
            cert[s,w]=t
        def pairs():
            for s in bounds.SEEDS:
                for w,r,d in roster:
                    v=stream.paths[s,w]
                    yield s,w,v[x],v[y]
        primary=bounds.certificate(roster,pairs(),emit)
        audit=((s,w,v[x],v[y],cert[s,w]) for (s,w),v in stream.paths.items())
        reports[x,y]=independent.audit(second_roster,audit,primary)
    return reducer.close_with_verified_bounds(reports)
