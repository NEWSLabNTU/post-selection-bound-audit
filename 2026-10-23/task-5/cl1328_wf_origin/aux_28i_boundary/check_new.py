"""New inputs only. No previous acceptance code or outputs in this process."""
from types import ModuleType
from pathlib import Path
import json, hashlib, math
import numpy as np

D=Path(__file__).resolve().parent
FILES=[["cl1328_wf_origin/aux_28i/consume28i.py","7f794ab5ccfbacbb79ca403f575b9524d3c91be4a1658856c7c66f40676cd9e2"],["cl1328_wf_origin/aux_W05_28h/symbolic_w05.py","7b8e5b4a62cda53dd27e8445420e6a1fe927aafddb2b0df95cf7a4b74d296e3e"],["cl1328_wf_origin/aux_aw2_pc28/aw2_keys.py","d91fb670546d28cfce0341df2c1b45c74b8119dd40172b2f5c3cd4e39ddecfca"],["cl1328_wf_origin/aux_w05_index28/window_index.py","e082079e714dc5f346e9460a1e7341c42a3a4ff4a84223e66fd9ec6dc9a55e9a"]]
REF='dc443d99551dc948bddd0e66221f44c5a64db3a924ef10da4f553ea5885076e2'
S='paper-short'
C='paper-wide'
I=('paper-A','paper-B','paper-C')
PERSONS=(0,1,2)
FULL=tuple(('paper-'+scene,'paper-'+win,('paper-X',)+tuple('paper-slot%d'%j for j in range(1,k+1))
            +(None,)*(31-k),tuple('paper-spare%d'%j for j in range(n)))
           for scene,win,k,n in [('dd','Q',31,9),('mm','V',2,0),('tt','C',31,2)])
MODES=('kind','slot','candidate','object_id','candidate_id')
SMALL=(0,4,8,9)
WIDE=(1,5,2,6,3,7)
SPLIT=((C,WIDE),(S,SMALL))
EDGE=(127,128,255,256)


def eq(name,a,b):
    print(name,'expected',repr(a),'observed',repr(b),file=out,flush=True)
    if a!=b:
        raise AssertionError(name)


def load(file,pin):
    src=file.read_bytes()
    eq(file.name,pin,hashlib.sha256(src).hexdigest())
    return src


def source(name,item):
    mod=ModuleType(name)
    exec(compile(load(D.parents[1]/item[0],item[1]),item[0],'exec'),mod.__dict__)
    return mod


def y(i):
    t=np.arange(30,dtype=np.float64)
    return np.stack((t-7+2*i,11-t-i),1)


def values(i,u,full,mask):
    n=len(u)
    traj=np.full((n,6,60,5) if full else (n,6,30,2),271,dtype=np.float32)
    a=(np.asarray(u)[:,None]+np.array([2,0,1,5,4,3])[None,:])[:,:,None]
    traj[:,:,:30,:2]=y(i)
    traj[:,:,:10,1]-=4*a
    traj[:,:,10:30,0]-=6*a
    traj[:,:,10:30,1]+=8*a
    p=np.tile(np.array([2,2,2,1,1,0],np.float32)/8,(n,1))
    p[mask]=[0,0,.25,0,.25,.5]
    top=np.zeros(n,np.int16)
    top[mask]=5
    return m.Tensor(traj,p,top)


def physical(i):
    slots,spares=FULL[i][2:]
    live=[(n,v) for n,v in enumerate(slots) if n and v]
    return (('S0',-1,-1,None,None),)+tuple(('D',n,-1,v,None) for n,v in live)+tuple(
        ('R',n,c,v,w) for n,v in live for c,w in enumerate(spares))


def packet(origin,s,j):
    sel=selectors[j]
    kind,h,_=sel
    route=(I[s],)+sel
    menu=kind=='N2'
    rows=[]
    blocks=[]
    chunks=[]
    for i,f in enumerate(frames):
        k,L=((31,9),(2,0),(31,2))[i]
        if not menu and i==1:
            continue
        if menu:
            keys=physical(i)
            meta=[dict(zip(MODES,x)) for x in keys]
            amp=[18+h+i+s*3]+list(range(3,k+3))
            for _,slot,cid,_,_ in keys[1+k:]:
                amp.append({(25,8):4+h,(31,1):8,(11,6):35+h}.get((slot,cid),40+slot+cid))
            ntheta=k+L
        else:
            keys=tuple(range((279,0,62)[i]))
            meta=list(keys)
            amp=[{61:7,127:14,128:6,256:5}.get(q,45+q)+h+int(kind=='N1b') for q in keys]
            ntheta=len(keys)*(k if kind=='N1b' else 1)
        spans=[]
        for pos in range(0,len(keys),128):
            stop=min(pos+128,len(keys))
            key=keys[pos:stop]
            stamp=z.Stamp(route,i,f.recording_id,f.window_id,len(rows),len(spans),
                          'full' if menu else 'xy30')
            blocks.append(z.Batch(stamp,tuple(z.Symbol(stamp,v) for v in key)))
            scores=values(i,amp[pos:stop],menu,np.isin(np.arange(pos,stop),[128,256]))
            chunks.append(m.Chunk(origin,stamp,key,scores))
            spans.append((pos,stop))
        rows.append(dict(window_id=f.window_id,keys=meta,occupancy=k,L=L,n_angles=ntheta,batches=spans))
    return m.Parcel(origin,z.Delivery(route,route+(rows,),tuple(blocks)),tuple(chunks))


def batch(label,js,ss):
    packets=[]
    for s in ss:
        ctx=m.Context(label,I[s],'paper-k%d'%s,'paper-z%d'%s)
        refs=[]
        for i,f in enumerate(frames):
            orig=pick=base=None
            if set(js)&{8,9}:
                orig=physical(i)
                loc=(128,0,93)[i]
                pick=m.Winner(loc,orig[loc])
            if any(j<8 for j in js):
                base=values(i,[29+i+3*s],True,np.array([False]))
            refs.append(m.Reference(ctx,f,orig,base,pick))
        packets.append(m.Seed(ctx,tuple(refs),tuple(packet(ctx,s,j) for j in js[::-1])))
    return tuple(packets)


def session(ss=PERSONS,groups=SPLIT):
    mods=tuple(m.Model(v,'paper-k%d'%s,'paper-z%d'%s,s in ss) for s,v in enumerate(I))
    return m.Consumer(aw2=aw,index=index,symbolic=z,full=FULL,models=mods,
                      partition=tuple((name,tuple(selectors[j] for j in js)) for name,js in groups))


def goals(label):
    return tuple(m.Target(label,f,y(i)) for i,f in enumerate(frames))


def avg(vs):
    return tuple(sum(xs)/len(xs) for xs in zip(*vs))


def aslist(obj):
    return json.loads(json.dumps(obj,allow_nan=False))


def verify(r,label,js,ss):
    eq('group',(label,tuple(I[s] for s in ss),tuple(I[s] for s in PERSONS if s not in ss)),
       (r.group,tuple(x.context.seed for x in r.seeds),r.missing))
    for s,seed in zip(ss,r.seeds):
        eq('ordering',tuple((I[s],)+selectors[j] for j in js),tuple(v.route for v in seed.parts))
        for j,part in zip(js,seed.parts):
            name=str(part.route)
            method=selectors[j][0]
            phys=method=='N2'
            eq(name+' rows',[(0,0,311),(1,1,3),(2,2,94)] if phys else
               [(0,0,279),(1,None,0),(2,1,62)],
               [(x.frame.ordinal,x.share_row,len(x.actions)) for x in part.windows])
            for i,win in enumerate(part.windows):
                exp=pred[s][j][i]
                entries=truth['menus'][method][i]
                # Compare every position, object, repeat, direction, mode and scalar exactly.
                bad=[]
                for q,v in enumerate(win.actions):
                    b=0 if q<128 else (1 if q<256 else 2)
                    if (tuple(v.entry.position)!=(q,b,q-128*b)
                        or aslist(v.entry[1:])!=entries[q]
                        or aslist(v[1:])!=exp['actions'][q]):
                        bad.append(q)
                eq(name+' mismatches window '+str(i),[],bad)
                if i==0:
                    eq(name+' boundary modes',[0,5,0,5],[win.actions[q].mode for q in EDGE])
                fixed=win.fixed
                eq(name+' window '+str(i),
                   [exp[x] for x in ('baseline','peak','fixed','hdel','hdelall')],
                   aslist([win.baseline,win.peak,None if fixed is None else fixed.entry.position.index,
                           win.hdel,win.hdelall]))
                if phys:
                    eq(name+' signed original '+str(i),exp['actions'][exp['fixed']][2],list(fixed.gain))
    if len(ss)<2:
        eq('unpooled',None,r.combined)
        return
    eq('pooled selectors',tuple(selectors[j] for j in js),tuple(v.selector for v in r.combined))
    for j,col in zip(js,r.combined):
        expected=[]
        for i,f in enumerate(frames):
            views=[pred[s][j][i] for s in ss]
            chosen=avg([w['actions'][w['fixed']][2] for w in views]) if j>=8 else None
            expected.append((f,avg([w['peak'] for w in views]),chosen))
        eq('pooled '+str(j),(tuple(I[s] for s in ss),tuple(expected),
           avg([row[1] for row in expected]),avg([row[2] for row in expected]) if j>=8 else None),
           (col.seeds,col.by_frame,col.mean_peak,col.mean_fixed))


def reject(tag,code,call):
    try:
        call()
    except ValueError as exc:
        eq(tag,code,str(exc))
    else:
        eq(tag,code,'no rejection')


def run():
    global m,z,aw,index,truth,selectors,frames,pred
    truth=json.loads(load(D/'records/expected.json',REF))
    selectors=[tuple(x) for x in truth['selectors']]
    pred=truth['examples']
    m,z,aw,index=[source(n,f) for n,f in zip(('m','z','aw','index'),FILES)]
    frames=tuple(m.Frame(i,*row[:2]) for i,row in enumerate(FULL))
    worker=session()
    v=batch(C,WIDE,PERSONS)
    verify(worker.consume(C,goals(C),v),C,WIDE,PERSONS)
    p=batch(S,SMALL,PERSONS)
    g=goals(S)
    verify(worker.consume(S,g,p),S,SMALL,PERSONS)
    reject('repeat success','SPENT',lambda:worker.consume(S,g,p))
    for ss in ((0,2),(1,),()):
        nw=session(ss,((S,(8,9)),(C,(0,4)+WIDE)))
        verify(nw.consume(S,g if ss else (),batch(S,(8,9),ss)),S,(8,9),ss)
    reject('overlap','OVERLAP',lambda:session(groups=((S,SMALL),(C,WIDE+(0,)))))
    reject('hole','UNCOVERED',lambda:session(groups=((S,SMALL),(C,WIDE[:-1]))))
    reject('target','TARGET_ORDER',lambda:session().consume(S,g[::-1],p))
    def bad(tag,code,value):
        reject(tag,code,lambda:session().consume(S,g,value))
    bad('member','SEED_GATE',p[1:])
    a=p[0]
    x=a.parcels[0]
    b=x.chunks[1]
    def rep(first):
        return (first,)+p[1:]
    def put(parcel):
        return rep(a._replace(parcels=(parcel,)+a.parcels[1:]))
    def chunk(b1):
        return put(x._replace(chunks=x.chunks[:1]+(b1,)+x.chunks[2:]))
    for field,to in [('group',C),('weight','paper-k1'),('zero','paper-z1')]:
        bad(field,'CHUNK_SOURCE',chunk(b._replace(context=b.context._replace(**{field:to}))))
    bad('amp','CHUNK_STAMP',chunk(b._replace(stamp=a.parcels[1].chunks[1].stamp)))
    bad('batch','CHUNK_STAMP',chunk(b._replace(stamp=b.stamp._replace(batch=2))))
    bad('physical','CHUNK_KEYS',chunk(b._replace(keys=(b.keys[1],)+b.keys[1:])))
    q=a.parcels[-1]
    qs=q.chunks[2]
    new=q._replace(chunks=q.chunks[:2]+(qs._replace(keys=(0,)+qs.keys[1:]),)+q.chunks[3:])
    bad('q','CHUNK_KEYS',rep(a._replace(parcels=a.parcels[:-1]+(new,))))
    ref=a.references[0]
    bad('original','WINNER',rep(a._replace(references=(
        ref._replace(winner=ref.winner._replace(position=127)),)+a.references[1:])))
    bad('misrouted','OUTSIDE_GROUP',put(packet(a.context,0,1)))
    bad('missing','INCOMPLETE',rep(a._replace(parcels=a.parcels[1:])))
    p1=b.tensor.probability.copy()
    p1[0,5]=.25
    bad('probability','WEIGHT',chunk(b._replace(tensor=b.tensor._replace(probability=p1))))
    k1=b.tensor.top1.copy()
    k1[1]=1
    bad('tie','TOP1',chunk(b._replace(tensor=b.tensor._replace(top1=k1))))
    bad('width','SHAPE',chunk(b._replace(tensor=b.tensor._replace(trajectory=b.tensor.trajectory[:,:,:30,:2]))))
    lost=session()
    reject('missing data','CHUNKS',lambda:lost.consume(S,g,put(x._replace(chunks=x.chunks[:-1]))))
    reject('spent after failure','SPENT',lambda:lost.consume(S,g,p))
    verify(lost.consume(C,goals(C),v),C,WIDE,PERSONS)
    print('RESULT: PASS',file=out)


if __name__=='__main__':
    with (D/'records/checked.txt').open('x',encoding='utf8',newline='\n') as out:
        run()
