"""Only generated windows and supplied synthetic random models. Never load weights."""
import os, hashlib, io, json, struct, tempfile, contextlib
from types import SimpleNamespace as NS
import numpy as np
from . import C,M,W,Q,K9,ACT,SEM,LED,pair,policy,reducer,observe,transport,receipt,adapter
from .pair import need,stamp
from .bounds import SEEDS
m=NS(C=C,M=M,W=W,Q=Q,K9=K9,ACT=ACT,SEM=SEM,LED=LED)
ROSTER=[('synth0','r0','d0'),('synth9','r1','d1')]
GRANT=hashlib.sha256(b'SYNTHETIC ONLY').hexdigest()
def digest(b):return hashlib.sha256(b).hexdigest()

def window(seed,L):
    rng=np.random.default_rng(seed+L)
    name='synth'+str(L)
    meta=dict(window_id=name,slot_ids=['o%02d'%i for i in range(15)],
              cand_ids=['c%d'%i for i in range(L)],N_w=14+L,L_w=L)
    a=dict(w_map_polylines=rng.normal(size=(256,20,9)).astype('f4'),
           w_map_polylines_mask=np.ones((256,20),bool),w_track_index_to_predict=np.array(0))
    for pref,n in [('s0_',15),('cand_',L)]:
        x=rng.normal(size=(n,21,39)).astype('f4')
        x[:,:,0]=np.arange(n)[:,None]+(20 if pref=='cand_' else 0)
        a.update({pref+'obj_trajs':x,pref+'obj_trajs_mask':np.ones((n,21),bool),
                  pref+'obj_trajs_pos':x[:,:,:3].copy(),pref+'obj_trajs_last_pos':x[:,-1,:3].copy()})
    acts=LED.actions_for(meta)
    s,c=LED.window_batches(meta,a)
    built=SEM.build_actions(s,c,acts)
    post=LED.check_window(meta,s,c,acts,built)
    n=len(acts)
    side=dict(meta,n_actions=n,cache_npz_sha256=digest(name.encode()),
              tensor_sha256=[SEM.tensor_digest(built,j) for j in range(n)],
              post_ids_sha256=[LED.sha256_bytes(LED.canonical_json(ids).encode()) for ids in post])
    kind,o,i=np.asarray(acts,dtype='i4').T
    y=np.zeros((n,6,60,5),'f4')
    y[kind==2,:,:,0]=-1
    probs=np.zeros((n,6),'f4');probs[:,0]=1
    h=dict(traj=y,probs=probs,a_type=kind,o_slot=o,i_index=i,top1=np.zeros(n,'i2'))
    for x in h.values():x.flags.writeable=False
    return NS(system=seed,key=name,L=L,kind=kind,single=h,side=side,meta=meta,cache=a,
              cache_hash=side['cache_npz_sha256'],ctx18=np.zeros(18),speed=1.)

def make_inputs(seed):
    need(seed in SEEDS)
    ws=[window(seed,l) for l in (0,9)]
    a={}
    for k in (3,10):
        a.update({f'cmed.p{k}_cuts':np.arange(1,k,dtype=float),f'cmed.p{k}_median':np.zeros((k,30,2)),
                  f'cmed.p{k}_occupied':np.ones(k,'i1')})
    for arm in ('n6','s'):
        for name,v in dict(beta=np.zeros((36,60)),keep=np.ones(36,'i1'),mu=np.zeros(36),
                           safe_sd=np.ones(36),ybar=np.tile([6.,0.],30),tau=np.array([0.])).items():
            a[arm+'.'+name]=v
    a.update({'n6.V':np.ones((10,30,2)),'n6.b_mm':np.full(10,10.),'n6.kappa':np.array([.2]),
              'n6.layer_occupied':np.ones(10,'i1'),'s.lam':np.ones(1)})
    hp=policy.policy(m,a,ws,[pair.historical(m,w) for w in ws],np.ones(2),ACT.ridge)
    for j,w in enumerate(ws):
        h=policy.choices(hp,j)
        z=dict(n6_acted=h['n6_on'],s_rows=h['rows'][1],
               picks=np.array([0,10,20,30,40] if j else [-1]*5,'i8'),
               predicted_gain_mm=np.arange(1.,6.)*1000 if j else np.full(5,np.nan))
        for k in policy.KS:
            z['acted_'+str(k)]=bool(j)
            t=np.full((30,2),np.nan)
            if j:t[:,0]=-k;t[:,1]=0
            z['action_top1_'+str(k)]=t
        w.hist=z
        real=policy.anchor(w,j,h,hp)
        z['final']=policy.finish(m,hp,j,h,real)
        for k in policy.KS:z['output_'+str(k)]=z['final']['S' if k==1 else k]
    return ws,a

def preflight(seed,ws,a):
    def unexpected(detail):raise AssertionError('synthetic anchor')
    return policy.preflight(m,seed,ws,a,ACT.ridge,unexpected)

def prepare(seed):
    ws,a=make_inputs(seed)
    return ws,a,preflight(seed,ws,a)

class Buffer(io.BytesIO):
    def sendall(self,b):self.write(b)
    def shutdown(self,n):need(n==1)
    def recv(self,n):return self.read(n)

def send_packet(sock,packet):
    need(0<len(packet)<100000)
    sock.sendall(struct.pack('!I',len(packet))+packet)
    sock.shutdown(1)

def recv_packet(sock):
    n,=struct.unpack('!I',transport.exact(sock,4))
    need(0<n<100000)
    pkt=transport.exact(sock,n)
    need(sock.recv(1)==b'')
    return pkt

@contextlib.contextmanager
def directory():
    if os.name=='nt':
        yield None
        return
    with tempfile.TemporaryDirectory(prefix='synthetic_combo_') as tmp:
        fd=os.open(tmp,os.O_RDONLY|os.O_DIRECTORY)
        try:yield fd
        finally:os.close(fd)

class MemoryIndex(receipt.Restricted):
    """Windows only. Keep the original ordinal, layout and extra-key methods."""
    def __init__(self,s,ws,keys):
        self.seed=s;self.windows={w.key:w for w in ws};self.combo=keys
        self.layouts={};self.indexed=0;self.done=False;self.h=hashlib.sha256()
        self.single_pos=dict.fromkeys(keys,0);self.combo_pos=dict.fromkeys(keys,0)
        self.extra={k:set() for k in keys};self.f=io.BytesIO()
    def finalize_and_sync_restricted(self,n,counts,maxima):
        need(n==self.indexed==159 and self.f.tell()==48*n)
        need(all(self.single_pos[k]==len(w.kind) and self.combo_pos[k]==len(self.combo[k]) for k,w in self.windows.items()))
        need(sum(map(len,self.extra.values()))==counts['extra'])
        self.receipt=digest(self.f.getvalue());self.done=True
        return True

class CheckedModel:
    """Reference forward uses the original adapter and a second, identical input batch."""
    def __init__(self,ad):
        self.training=ad.model.training
        self.ad=ad
        self.ref=adapter.LabelFreeAutoBot(ad.model,ad.device,{})
        self.saved=[]
    def _forward(self,feed):
        pred=self.ad.model._forward(feed)
        t=self.ad.torch
        with t.no_grad():
            ref=self.ref.forward(*self.raw)
        for key,val in zip(('predicted_trajectory','predicted_probability'),ref):
            need(stamp(pred[key].float().cpu().numpy())==stamp(val))
        self.saved.append(ref)
        return pred

def checked(ad):
    need(not ad.model.training)
    model=CheckedModel(ad)
    def convert(*raw):
        model.raw=raw
        return ad.to_tensors(*raw)
    return NS(torch=ad.torch,model=model,to_tensors=convert,assemble=ad.assemble,calls=0,items=0)

def recompute(ws,a,plans,sink,saved):
    # Decode raw batch and singleton outputs independently of pair.singles/combos.
    it=iter(saved)
    def take(n):
        y,p=next(it)
        need(y.shape==(n,6,60,5) and p.shape==(n,6))
        return y,p
    def group(n):
        O=take(n)
        U=tuple(np.concatenate(v,axis=0) for v in zip(*(take(1) for _ in range(n))))
        return O,U
    menus={k:[] for k in 'OU'}
    for w in ws:
        groups=[group(min(128,len(w.kind)-i)) for i in range(0,len(w.kind),128)]
        for tag,batches in zip('OU',zip(*groups)):
            y,p=[np.concatenate(v) for v in zip(*batches)]
            menus[tag].append((C.top1_xy(y,p)[0],Q.s0_summary(y[0],p[0])))
    ps={k:policy.policy(m,a,ws,v,np.ones(2),ACT.ridge) for k,v in menus.items()}
    for j,w in enumerate(ws):
        h,old,_,H=plans[j]
        c={'O':{},'U':{}}
        if old:
            for tag,(y,p) in zip('OU',group(len(old))):
                c[tag].update(zip(sorted(old),C.top1_xy(y,p)[0]))
        for key in sorted(set(ps['U']['d'].need(j))-set(old)):
            c['U'][key]=C.top1_xy(*take(1))[0][0]
        paths=sink.paths[w.system,w.key]
        need(transport.encode(H)==transport.encode(paths['H']))
        for version,tag in [('Fo','O'),('Fu','U'),('O','O'),('U','U')]:
            p=ps[tag];ch=h if version.startswith('F') else policy.choices(p,j)
            if tag=='O' and version=='O' and set(p['d'].need(j))-set(old):
                need(paths[version] is None)
                continue
            d=p['d']
            out={'N6':d.baseline[j]-np.where(ch['n6_on'],ch['step'],0.)}
            for k in policy.KS:
                rows=ch['rows'][k]
                v=d.baseline[j].copy()
                if rows:
                    top=menus[tag][j][0][rows[0]] if len(rows)==1 else c[tag][ch['keys'][k]]
                    v+=top-d.native[j]
                out['S' if k==1 else k]=v
            need(transport.encode(out)==transport.encode(paths[version]))
    need(next(it,None) is None)

def run_seed(seed,ad):
    ws,a,plans=prepare(seed)
    companions={w.key:pl[1] for w,pl in zip(ws,plans)}
    probe=checked(ad)
    with directory() as fd:
        dest=MemoryIndex(seed,ws,companions) if fd is None else receipt.Restricted(fd,seed,GRANT,ws,companions)
        sink=observe.Stream(reducer.Reducer(seed,ROSTER,dest))
        extra=policy.execute(m,probe,seed,ws,a,plans,sink,ACT.ridge)
        counts=[156,3,156,extra]
        need(sink.count==counts and probe.items==318+extra and probe.calls==163+extra)
        need((probe.items,probe.calls)==(probe.model.ref.items,probe.model.ref.calls))
        sink.r.finish(counts)
        need(dest.done)
        recompute(ws,a,plans,sink,probe.model.saved)
        buf=Buffer()
        terminal=transport.send(buf,seed,ROSTER,GRANT,sink.paths)
        head=receipt.wire(dict(seed=seed,terminal=terminal,counts=counts,receipt=dest.receipt,
                               calls=probe.calls,items=probe.items,missing=sink.paths[seed,'synth9']['O'] is None))
        return head+buf.getvalue()

def accept(packets,exits):
    need(set(packets)==set(exits)==set(SEEDS))
    paths={};completed={}
    for seed in SEEDS:
        need(type(exits[seed]) is int and exits[seed]==0)
        header,data=packets[seed].split(b'\n',1)
        row=json.loads(header)
        need(row['seed']==seed and len(bytes.fromhex(row['receipt']))==32)
        _,_,plans=prepare(seed)
        expected={key:digest(transport.encode(plan[3])) for (key,_,_),plan in zip(ROSTER,plans)}
        v,end=transport.receive(Buffer(data),seed,ROSTER,GRANT,expected)
        need(row['terminal']==end and not paths.keys()&v.keys())
        need(v[seed,'synth0']['O'] is not None and (v[seed,'synth9']['O'] is None)==row['missing'])
        extra=row['counts'][3]
        need(type(extra) is int and 0<=extra<=3 and row['counts']==[156,3,156,extra])
        need(row['calls']==163+extra and row['items']==318+extra)
        paths.update(v);completed[seed]=dict(row,exit=exits[seed])
    results=observe.aggregate(paths,ROSTER,list(ROSTER))
    missing=any(r['missing'] for r in completed.values())
    need(len(results)==6)
    for pairkey,table in results.items():
        if 'O' in pairkey and missing:need(table is None)
        else:need(len(table)==24)
    with directory() as fd:
        if fd is not None:
            pin=receipt.combined(fd,GRANT,results,completed)
            with os.fdopen(os.open('closed.json',os.O_RDONLY,dir_fd=fd),'rb') as f:raw=f.read()
            need(digest(raw)==pin and len(json.loads(raw)['children'])==3)
    return dict(synthetic=True,counts=[completed[s]['counts'] for s in SEEDS],
                missing_O=[completed[s]['missing'] for s in SEEDS],
                comparisons=[0 if t is None else len(t) for t in results.values()],
                terminal='PASS',posix_receipt=os.name!='nt')

