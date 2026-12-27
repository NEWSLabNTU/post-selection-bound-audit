"""CL1302 offline draft. No loader, launch, file or network interface.
All assets come from the approved caller. sink receives restricted observations in memory.
A system pass retains only 30-frame Top-1 menus and S0 summaries for the CPU policy.
"""
import hashlib
import numpy as np

def need(x):
    if not x:
        raise ValueError("unpaired inputs, identity, shape or support")

def stamp(a):
    a=np.asarray(a)
    return a.dtype.str, a.shape, a.tobytes('C')

def predict(ad, rows, arrays, expected=None):
    # Match model_adapter.py 34-62 exactly. Compare the SAME object passed to _forward.
    t=ad.torch
    n=len(rows)
    need(0<n<=128 and not ad.model.training and int(arrays['w_track_index_to_predict'].item())==0)
    x=[np.stack([r[k] for r in rows]) for k in ('obj_trajs','obj_trajs_mask')]
    for k in ('w_map_polylines','w_map_polylines_mask'):
        a=arrays[k]
        x.append(np.broadcast_to(a,(n,)+a.shape))
    with t.no_grad():
        feed=ad.assemble(*ad.to_tensors(*x,np.zeros(n,dtype=np.int64)))
        need(set(feed)=={'ego_in','agents_in','roads'})
        nd={k:a.detach().cpu().numpy() for k,a in feed.items()}
        tags=[tuple((k,*stamp(nd[k][j])) for k in sorted(nd)) for j in range(n)]
        layout={k:(tuple(a.shape),tuple(a.stride()),str(a.device),str(a.dtype)) for k,a in feed.items()}
        if expected is not None:
            need(n==1 and tags[0]==expected)
        pred=ad.model._forward(feed)
        y,p=[pred[k].float().cpu().numpy() for k in ('predicted_trajectory','predicted_probability')]
    need(y.shape==(n,6,60,5) and p.shape==(n,6) and np.isfinite(y).all() and np.isfinite(p).all())
    ad.calls+=1
    ad.items+=n
    return [(y[j],p[j]) for j in range(n)],tags,layout

def winner(row):
    y,p=row
    return y[int(np.argmax(p)),:30,:2].astype(np.float64)

def changes(a,b):
    y,p=a
    z,q=b
    need(y.dtype==z.dtype==p.dtype==q.dtype==np.float32 and y.shape==z.shape==(6,60,5)
         and p.shape==q.shape==(6,) and np.isfinite(y).all() and np.isfinite(p).all())
    d=y.astype(float)-z.astype(float)
    v=np.linalg.norm(d[:,:30,:2],axis=2)*1000
    i,j=np.argmax(p),np.argmax(q)
    margins=lambda t: (int(np.sum(t==t.max())), float(np.diff(np.sort(t.astype(float))[-2:])[0]))
    w=1000*np.linalg.norm(winner(a)-winner(b),axis=1)
    return dict(same_y=stamp(y)==stamp(z),same_p=stamp(p)==stamp(q),max_by_channel=np.max(abs(d),axis=(0,1)),
                score_max=max(abs(p.astype(float)-q)),mode_mean_mm=v.mean(1),mode_peak_mm=v.max(1),
                top=(int(i),int(j)),ties_gap=(margins(p),margins(q)),top_bytes=stamp(winner(a))==stamp(winner(b)),
                mean_mm=w.mean(),peak_mm=w.max())

def group(ad, rows, arrays, ids, sink, historical=None):
    O,tags,layout=predict(ad,rows,arrays)
    need(len(set(ids))==len(rows)==len(ids))
    U=[]
    for j,key in enumerate(ids):
        unit,_,stride=predict(ad,rows[j:j+1],arrays,tags[j])
        U.append(unit[0])
        h=hashlib.sha256()
        for k,dt,sh,raw in tags[j]:
            h.update(repr((k,dt,sh,len(raw))).encode('ascii'))
            h.update(raw)
        metrics=changes(O[j],U[j])
        if len(ids)==1:need(metrics['same_y'] and metrics['same_p'])
        sink.pair(key,ids,j,h.digest(),layout,stride,metrics)
        if historical is not None:
            sink.history(key,changes(historical[j],O[j]),changes(historical[j],U[j]))
    return O,U

def blocks(mod,w):
    # w already authenticated by caller. h = original complete single menu, sidecar included.
    led,sem,m=mod.LED,mod.SEM,mod.M
    a,meta,h,side=w.cache,w.meta,w.single,w.side
    need(meta['window_id']==w.key==side['window_id'] and side['cache_npz_sha256']==w.cache_hash)
    need(all(side[f]==meta[f] for f in ('slot_ids','cand_ids')))
    need(not any('gt' in f or 'future' in f for f in a))
    s0,c=led.window_batches(meta,a)
    acts=led.actions_for(meta)
    keys=mod.W.all_keys(h)
    need(len(acts)==len(keys)==side['n_actions']==len(h['traj'])==len(h['probs']))
    need(acts==list(zip(h['a_type'],h['o_slot'],h['i_index'])))
    need(np.array_equal(h['top1'],h['probs'].argmax(1)))
    for start in range(0,len(acts),128):
        block=acts[start:start+128]
        built=sem.build_actions(s0,c,block)
        post=led.check_window(meta,s0,c,block,built)
        rows=[]; ids=[]; H=[]
        for j in range(len(block)):
            r=start+j
            k=keys[r]
            need(sem.tensor_digest(built,j)==side['tensor_sha256'][r])
            need(led.sha256_bytes(led.canonical_json(post[j]).encode())==side['post_ids_sha256'][r])
            need(list(m.combo_ids(meta['slot_ids'],meta['cand_ids'],k))==list(post[j]))
            alt=m.build_combo(s0,c,k,led.AGENT_FIELDS)
            row={f:built[f][j] for f in led.AGENT_FIELDS}
            need(all(stamp(row[f])==stamp(alt[f]) for f in row))
            rows.append(row)
            ids.append((w.system,w.key,r,k))
            H.append((h['traj'][r],h['probs'][r]))
        yield start,rows,a,tuple(ids),H

class Heads:
    """Lazy view of validated resident ledger. No file member and no lazy disk access."""
    def __init__(self,h):
        self.y=h['traj']
        self.k=h['top1']
        need(type(self.y) is np.ndarray and type(self.k) is np.ndarray)
        need(not self.y.flags.writeable and not self.k.flags.writeable)
    def __getitem__(self,j):
        if j is Ellipsis:
            return self.y[np.arange(len(self.k)),self.k,:30,:2].astype(np.float64)
        return self.y[j,int(self.k[j]),:30,:2].astype(np.float64)

def historical(mod,w):
    for start,rows,a,ids,H in blocks(mod,w):
        for y,p in H:
            need(y.shape==(6,60,5) and p.shape==(6,) and y.dtype==p.dtype==np.float32)
            need(np.isfinite(y).all() and np.isfinite(p).all())
        if not start:summary=mod.Q.s0_summary(*H[0])
    return Heads(w.single),summary

def singles(mod,ad,w,sink):
    streams={k:np.empty((len(w.kind),30,2),np.float32) for k in 'OU'}
    summaries={}
    for start,rows,a,ids,H in blocks(mod,w):
        O,U=group(ad,rows,a,ids,sink,H)
        for name,part in zip('OU',(O,U)):
            for j,(y,p) in enumerate(part):
                need(y.dtype==p.dtype==np.float32)
                streams[name][start+j]=y[int(np.argmax(p)),:30,:2]
            if start==0:summaries[name]=mod.Q.s0_summary(*part[0])
    return {s:(streams[s],summaries[s]) for s in streams}

def combos(mod,ad,w,old,new,sink):
    # Distinct *historical* keys first. Never change an old companion row.
    m,led=mod.M,mod.LED
    s,c=led.window_batches(w.meta,w.cache)
    def build(key):
        need(not key[0] and 2<=len(key[1])<=5 and key==m.combo_key(*key))
        m.combo_ids(w.meta['slot_ids'],w.meta['cand_ids'],key)
        return m.build_combo(s,c,key,led.AGENT_FIELDS)
    keys=sorted(set(old))
    need(len(keys)<=3)
    out={'O':{},'U':{}}
    if keys:
        ids=tuple((w.system,w.key,'combo',k) for k in keys)
        for arm,part in zip('OU',group(ad,[build(k) for k in keys],w.cache,ids,sink)):
            out[arm].update((k,winner(t)) for k,t in zip(keys,part))
    for k in sorted(set(new)-set(keys)):
        unit,_,_=predict(ad,[build(k)],w.cache)
        sink.new_key(w.system,w.key,k)
        out['U'][k]=winner(unit[0])
    return out
