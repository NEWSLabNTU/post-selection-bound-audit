"""Invented B-level hand case, including the cache permutation. No I/O."""
import hashlib, json, struct
from types import SimpleNamespace as NS
from pathlib import PurePosixPath
import numpy as np

def sha(b):
    return hashlib.sha256(b).hexdigest()

def raw(x):
    return json.dumps(x,ensure_ascii=False,separators=(',',':'),allow_nan=False).encode()

def fingerprint(x):
    return sha(json.dumps(x,sort_keys=True,ensure_ascii=False,allow_nan=False).encode())

def line(x):
    return raw(x)+b'\n'

def key(i):
    # Independently reconstruct the common fit-hand design from symbolic names.
    for n in range(500):
        w='art-%d-%d'%(i,n)
        if int.from_bytes(hashlib.sha256(('womd-fold-v1|'+w).encode()).digest(),'big')%5==i%5:
            return w
    raise ArithmeticError('fold')

def rows(old,new):
    yield 'S0',old,None,None
    for h,v in enumerate(old[1:],1):
        yield 'D:'+str(h),[k for k in old if k!=v],v,None
    for h,v in enumerate(old[1:],1):
        for j,u in enumerate(new):
            yield 'R:%d:%d'%(h,j),[k for k in old if k!=v]+[u],v,u
    for h,v in enumerate(old[1:],1):
        yield 'O:'+str(h),[k for k in old if k!=v]+[v],v,v

def synthetic(m):
    names=tuple(map(key,range(11)))
    lex=sorted(names)
    order=fingerprint([[w,2*i,lex.index(w)] for i,w in enumerate(names)])
    folds=fingerprint([[w,i%5] for i,w in enumerate(names)])
    table={};cache=[];history=[]
    for i,w in enumerate(names):
        live=i<10
        old=list(range(32)) if live else [0]
        new=[72] if live else []
        table[w]=dict(window_id=w,scenario_id=w,roster=old,outside=new,
                      sdc_id=0,anchor=20,pose=[0.,0.,0.],actions=94 if live else 1)
        cache.append(dict(window_id=w,scenario_id=w,superset_index=2*i,status='cached'))
        history.append(dict(id=w,fold=i%5,context=[k-i for k in range(18)],speed=2.,
          N=32 if live else 0,L=int(live),eligible_context=live,
          history=dict(slot_ids=old,cand_ids=new,extra_past=[i])))
    seq=tuple(reversed(names))
    items={'native':(b''.join(line(table[w]) for w in seq),),
           'cache':(b''.join(map(line,cache)),),'features':(b''.join(map(line,history)),)}
    seeds=('20261006','20261007','20261008')
    a=NS(SEEDS=seeds,SHARED={n:sha(b[0]) for n,b in items.items()},TAG='invented-only',
         FIXED={},WEIGHTS={},B1_ATTEMPT={},ACT=fingerprint('actions'),N=941,ROWB=2933,
         NWIN=len(names),SUPERSET=22,LIVE=10,REFERENCE=fingerprint('independent-reader'))
    a.INDEX=a.SHARED['native']
    closed=dict(ledgers={},intakes={},anchors={})
    proofs={k:fingerprint(['pre-authorized-artificial',k]) for k in items}
    for j,k in enumerate(seeds):
        ck=a.WEIGHTS[k]=fingerprint(['fake-checkpoint',j])
        attempt=a.B1_ATTEMPT[k]='art-toy-%d'%j
        global_ids=hashlib.sha256()
        ref=hashlib.sha256()
        parts=[];blocks=[];index=[]
        start=0
        for w in seq:
            i=names.index(w)
            r=table[w]
            legacy=hashlib.sha256()
            local_ids=hashlib.sha256()
            data=[]
            for pos,(act,used,old,new) in enumerate(rows(r['roster'],r['outside'])):
                physical=['DenseTNT',int(k),ck,w,w,0,20,r['pose'],act,used,old,new]
                p=hashlib.sha256(raw(physical)).digest()
                global_ids.update(p);local_ids.update(p)
                legacy.update(line([w,0,20,act,used,old,new]))
                y=i-j+(1000 if act.startswith('R:') and pos>32 else 0)
                xy=np.zeros((6,30,2),dtype='<f8')
                xy[:,:,1]=y
                data.append(struct.pack('<IB',start+pos,0)+xy.tobytes()+struct.pack('<6d',*([0.]*6)))
                if not pos:
                    ref.update(w.encode()+xy.tobytes())
                    if i<10:
                        front=history[i]['context']+[.32,.01,2.]
                        tip=[0.,y,0.,y,0.,y,0.,0.]
                        ref.update(np.array(front+tip,dtype='<f8').tobytes())
                        ref.update(np.array(front+6*[1./6.]+[0.]+tip,dtype='<f8').tobytes())
            n=len(data)
            block=b''.join(data)
            blocks.append(block)
            full=fingerprint(['full',i,j])
            parts.append([start,n,local_ids.hexdigest(),sha(block),full])
            index.append(line(dict(window_id=w,start=start,rows=n,key_sha256=legacy.hexdigest(),
                    physical_sha256=parts[-1][2],bytes_sha256=sha(block),full_sha256=full)))
            start+=n
        source=dict(seed=int(k),native=a.INDEX,actions=a.ACT,checkpoint_sha256=ck,attempt=attempt,
                    close=dict(physical=global_ids.hexdigest()),lineage={'fiction':True})
        wire=b''.join(blocks)
        ix=b''.join(index)
        foot=sha(raw(dict(source=source,parts=parts,stream_sha256=sha(wire),bytes=len(wire))))
        name='densetnt_'+k+'_first30.bin'
        manifest=raw(dict(model='densetnt',seed=int(k),file=name,source=source,
                  stream_sha256=sha(wire),index_sha256=sha(ix),bytes=len(wire),
                  rows=start,row_bytes=2933,windows=len(seq),footer_sha256=foot))
        items[k+'.manifest']=(manifest,)
        items[k+'.index']=(ix,)
        items[k+'.stream']=tuple(blocks)
        proofs[k+'.manifest']=closed['anchors'][k]=fingerprint(source)
        proofs[k+'.index']=closed['intakes'][k]=fingerprint(['intake',k])
        proofs[k+'.stream']=rb=fingerprint(dict(seed=int(k),intake=closed['intakes'][k],
               S0_F0_sha=ref.hexdigest(),order=order,folds=folds,reference=a.REFERENCE))
        closed['ledgers'][k]=dict(manifest_sha=sha(manifest),index_sha=sha(ix),footer_sha=foot,
               payload=sha(wire),checkpoint=ck,readback_sha=rb,S0_F0_sha=ref.hexdigest())
    a.FIXED={n:PurePosixPath('densetnt_'+n.split('.')[0]+'_first30.bin' if n.endswith('.stream') else n) for n in items}
    a.CLOSE_IDENT=fingerprint(closed)
    anchors=tuple(fingerprint([w,0,20,[0.,0.,0.]]) for w in names)
    view=m.world.link.View('DenseTNT','F0-29',m.COLUMNS,names,anchors)
    scope=dict(operation='P12-DenseTNT-B-F0-29',first=a.TAG,close=a.CLOSE_IDENT,isolation='no-label-no-provider',
               view=fingerprint([view.cell,view.name,view.columns,names,anchors]),
               schemas=dict(native=list(table[names[0]]),cache=list(cache[0]),features=list(history[0]),
                            history=list(history[0]['history'])),
               members={r:dict(disposition='independent-unlabelled',proof=proofs[r],content=sha(b''.join(v)))
                        for r,v in items.items()})
    return a,closed,items,view,scope

class Toy:
    """Only preconstructed byte tuples. No admit method or real path support."""
    def __init__(self,data,fault):
        self.items=data
        self.fault=fault
        self.metadata=[]
        self.fetched=[]
        self.audited=False
    def confirm(self,pin,triples):
        self.bound=pin
        return self.fault!='proof' and tuple(z[0] for z in triples)==tuple(self.items)
    def identity(self,k):
        self.metadata.append(k)
        num=1 if self.fault=='alias' else len(self.metadata)
        return (777,num,0,0,1,sum(map(len,self.items[k])),0,0)
    def room(self,pin,sizes):
        q=dict(scope=pin,cpus=(7,),active_cpus=(7,),available=2**32,growth=0,margin=1024,
            process_cap=2**31,heap_and_stack=2**20,fit_and_draws=2**22,scratch=4096,free_bytes=4096,
            quota=4096,inodes=1,free_inodes=1,expires_ns=2**62,wall_ns=10**11,
            generation=fingerprint('only-hand-case'),verified=True)
        if self.fault=='ram':q['available']=q['process_cap']+q['margin']-1
        if self.fault=='cap':q['process_cap']=1
        if self.fault=='disk':q['free_bytes']-=1
        if self.fault=='expiry':q['expires_ns']=q['wall_ns']
        if self.fault=='cpu':q['active_cpus']=(2,)
        return q
    def locked(self,g,p):
        return self.fault!='generation' and p==self.bound
    def current(self,pin):
        return self.fault!='revoked' and pin==self.bound
    def fetch(self,k,sizes,stamp):
        self.fetched.append(k)
        chunks=self.items[k]
        if self.fault=='byte' and k=='20261006.stream':
            return (bytes([chunks[0][0]^1])+chunks[0][1:],*chunks[1:])
        return chunks
    def reconcile(self,pin,opened):
        self.audited=True
        return self.fault!='audit' and tuple(self.fetched)==tuple(r for r,t in opened)==tuple(self.items)
