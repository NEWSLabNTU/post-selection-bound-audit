"""Consume verified CL131 cache rows already in memory, before scoring."""
import numpy as np
from q6 import need

def ordered_cache(pop,cache_module,root,rows):
    """Rows from the already verified index. Never probe a name outside the approved cache."""
    from pathlib import PurePosixPath
    keys=tuple(pop.keys)
    records=sorted(rows,key=lambda r:r['window_id'].encode('utf8'))
    need(tuple(r['window_id'] for r in records)==keys)
    for r in records:
        for k in ('meta_file','npz_file'):
            p=PurePosixPath(r[k])
            need(not p.is_absolute() and '..' not in p.parts and p.parts and str(p)==r[k])
        meta,arrays=cache_module.load_window(root,r)
        need(meta['window_id']==r['window_id'])
        yield meta,arrays

def membership(pop,windows):
    keys=tuple(pop.keys)
    need(len(keys)==pop.n==len(set(keys)) and keys==tuple(sorted(keys,key=str.encode)))
    groups=[]
    for i,(meta,arrays) in enumerate(windows):
        need(i<len(keys) and meta['window_id']==keys[i] and meta['status']=='cached')
        need(not any('gt' in k or 'future' in k for k in arrays))
        slots=meta['slot_ids']
        cand=meta['cand_ids']
        n=meta['N_w']
        occ=min(n,14)
        ego=meta['sdc_id']
        need(type(n) is int and n>=0 and type(ego) is str and ego and len(slots)==15 and slots[0]==ego)
        need(meta['n_valid']==1+occ and meta['n_occ']==occ and all(v is None for v in slots[1+occ:]))
        ids=slots[1:1+occ]+cand
        need(len(ids)==n and meta['feat_ids']==ids and all(type(x) is str and x for x in ids))
        need(len(set(ids))==n and ego not in ids and cand==sorted(cand,key=str.encode))
        need(len(cand)==meta['L_w']==pop.L[i] and len(cand)==max(0,n-14))
        cur,typ,dist,valid=[np.asarray(arrays['feat_'+k]) for k in
                            ('cur_valid','type_code','dist_t0_m','hist_valid_frames')]
        need(all(v.shape==(n,) for v in (cur,typ,dist,valid)) and cur.dtype.kind=='b')
        need(np.all((typ>=1)&(typ<=4)) and np.all((valid>=1)&(valid<=21)))
        need((~cur).sum()==meta['pool_cur_invalid'] and (~cur[occ:]).sum()==meta['cand_cur_invalid'])
        need(np.isnan(dist[~cur]).all() and np.isfinite(dist[cur]).all())
        for prefix,offset,size,start in [('s0_',0,15,1),('cand_',occ,len(cand),0)]:
            xy=arrays[prefix+'obj_trajs']
            mask=np.asarray(arrays[prefix+'obj_trajs_mask'])
            need(xy.ndim==3 and xy.shape[:2]==(size,21) and xy.shape[2]>=9 and mask.shape==(size,21))
            need(np.isin(mask,[0,1]).all())
            mask=mask.astype(bool)
            if start:
                need(mask[0,20] and not mask[1+occ:].any())
            for j in range(occ if start else size):
                h=mask[start+j]
                k=offset+j
                need(h.sum()==valid[k] and h[20]==cur[k])
                hot=xy[start+j,np.flatnonzero(h)[-1],6:9]
                need(np.isfinite(hot).all() and (int(hot.argmax())+1 if hot.any() else 4)==typ[k])
                if cur[k]:
                    need(np.hypot(*np.asarray(xy[start+j,20,:2],dtype=np.float64))==dist[k])
        K=int(np.sum(cur & (typ==1) & (dist<=30)))
        groups.append(int(K>4)+int(K>9))
    need(len(groups)==len(keys))
    g=np.array(groups,dtype=np.int8)
    g.setflags(write=False)
    return keys,g
