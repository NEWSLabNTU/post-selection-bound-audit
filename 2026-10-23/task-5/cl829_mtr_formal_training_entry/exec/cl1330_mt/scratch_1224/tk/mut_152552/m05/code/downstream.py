"""CL1114 MTR K31. One production window at a time, no source or label access."""
import json, io
from hashlib import sha256
from pathlib import Path
import numpy as np

class Reject(ValueError):
    pass

def need(ok, reason):
    if not ok:
        raise Reject(reason)

def sha(data):
    return sha256(data).hexdigest()

def digest_json(item):
    return sha(json.dumps(item, ensure_ascii=False, separators=(',', ':'), sort_keys=True).encode())

def keys(meta):
    slots, cand = meta['slot_ids'], meta['cand_ids']
    nv = sum(x is not None for x in slots)
    objects = slots[:nv]+cand
    need(len(slots)==32 and nv>=1 and slots[0]==meta['target_id'] and
         slots[nv:]==[None]*(32-nv) and (not cand or nv==32) and
         all(isinstance(v,str) for v in objects) and len(set(objects))==len(objects), 'membership')
    return [(0,-1,-1)]+[(1,o,-1) for o in range(1,nv)]+[
        (2,o,i) for o in range(1,nv) for i in range(len(cand))]

def check_arrays(x, side, meta):
    acts = keys(meta)
    n = len(acts)
    for j,(f,dt) in enumerate(zip(('a_type','o_slot','i_index'),('int8','int16','int32'))):
        need(x[f].dtype==dt and np.array_equal(x[f],[a[j] for a in acts]),'action '+f)
    need(len(side['post_ids'])==len(side['post_ids_sha256'])==len(side['tensor_sha256'])==n,'length')
    for k,(kind,o,i) in enumerate(acts):
        after = meta['slot_ids'].copy()
        if kind:
            after.pop(o)
            after.append(meta['cand_ids'][i] if kind==2 else None)
        need(after==side['post_ids'][k] and digest_json(after)==side['post_ids_sha256'][k],'post')
    p,q,r=x['probs'],x['traj'],x['kept_ids']
    need(p.shape==(n,64) and q.shape==(n,64,30,2) and r.shape==(n,6)
         and x['kept_traj'].shape==(n,6,30,2),'query dimensions')
    need(p.dtype.kind==q.dtype.kind=='f' and np.isfinite(q).all() and
         np.isfinite(p).all() and (p>=0).all() and
         np.allclose(p.sum(1),1,atol=1e-6,rtol=0),'prediction')
    need(r.dtype.kind in 'iu' and (r>=0).all() and (r<64).all() and
         (np.diff(np.sort(r.astype(np.int64)),axis=1)>0).all() and
         np.array_equal(q[np.arange(n)[:,None],r],x['kept_traj']),'returned six')
    need(x['top1'].dtype=='int16' and np.array_equal(x['top1'],p.argmax(1)),'winner')

def read_shard(blob, row, item, selected, head):
    need(sha(blob)==row['sha256'],'shard digest')
    with np.load(io.BytesIO(blob),allow_pickle=False) as z:
        x={k:z[k] for k in z.files}
    raw=x.pop('side_json')
    need(raw.ndim==1 and raw.dtype==np.uint8,'side_json')
    side=json.loads(raw.tobytes())
    meta=item['meta']
    n=len(keys(meta))
    need(all(meta[k]==side[k] for k in meta) and side['input_sha256']==item['sha256']==selected['npz_sha256']
         and side['window_id']==row['window_id']==selected['window_id']
         and side['frame']==head['frame'] and side['seed']==head['model']['seed']
         and side['checkpoint_sha256']==head['model']['checkpoint_sha256'],'window identity')
    need(n==side['n_actions']==row['n_actions']==selected['n_actions'] and
         selected['L_mtr']==len(meta['cand_ids']) and selected['n_valid']==sum(v is not None for v in meta['slot_ids'])
         and selected['noise_window_index']==meta['noise_window_index'],'counts')
    groups=[min(128,n-i) for i in range(0,n,128)]
    need(selected['formal_batches']==groups and head['packing']==side['packing'] and
         side['batches']==(groups if head['packing']=='formal' else [1]*n),'batches')
    check_arrays(x,side,meta)
    return x,side

def order(head,rows,items,selected,ids):
    need(ids and len(ids)==len(set(ids)) and
         head['window_order']==ids==[r['window_id'] for r in rows]==
         [i['meta']['window_id'] for i in items]==[s['window_id'] for s in selected],'ordered windows')

def stream(root, input_path, selection_path, receipt, ids, sensitivity=False):
    # External receipt includes per-file hashes, run ID, epoch-40 checkpoint and seed.
    # READBACK and training-consumption sign-off remain external to this adapter.
    def bound(path):
        data=Path(path).read_bytes()
        need(sha(data)==receipt[Path(path).name+'_sha256'],'binding '+Path(path).name)
        return data
    root=Path(root)
    head=json.loads(bound(root/'HEADER.json'))
    role='certificate' if sensitivity else 'formal'
    need(head['version']=='mtr-query-ledger-1' and head['packing']==role and
         head['batch_size']==(1 if sensitivity else 128),'ledger role')
    run=json.loads(bound(root/'RUN_IDENTITY.json'))
    if 'merged_parts' in run:
        a,b=run['part_A'],run['part_B']
        need(sensitivity and a['part']=='A' and b['part']=='B' and
             all(a[k]==b[k] for k in ('input_sha256','selection_sha256','launch_code')) and
             {k:v for k,v in a['model'].items() if k!='checkpoint'}==
             {k:v for k,v in b['model'].items() if k!='checkpoint'},'merged identities')
        run=a
    data=bound(input_path)
    sel=bound(selection_path)
    need(run['model']==head['model'] and run['launch_code']==head['code'] and
         run['input_sha256']==sha(data)==head['cache_header_sha256'] and
         run['selection_sha256']==sha(sel) and head['model']['epoch']==40 and
         all(head['model'][k]==receipt[k] for k in ('seed','checkpoint_sha256','run_identity')),'run')
    rows=[json.loads(z) for z in bound(root/'LEDGER.jsonl').splitlines()]
    items=json.loads(data)['windows']
    selected=json.loads(sel)['windows']
    order(head,rows,items,selected,ids)
    for row,item,s in zip(rows,items,selected):
        need(row['file']=='w/'+sha(row['window_id'].encode())[:24]+'.npz','filename')
        yield read_shard((root/row['file']).read_bytes(),row,item,s,head)

def primitives(x,side,target,*,sensitivity=False):
    """In-memory metrics in metres on an already eligible target. Never persist frame data."""
    need(side['packing']==('certificate' if sensitivity else 'formal'),'ledger role')
    target=np.asarray(target,dtype=np.float64)
    need(target.shape==(30,2) and np.isfinite(target).all(),'target')
    p=x['probs'].astype(np.float64)
    q=x['traj'].astype(np.float64)
    r=x['kept_ids']
    n=len(p)
    top=p.argmax(1)
    ade=np.linalg.norm(q-target,axis=-1).mean(axis=-1)
    kept=np.linalg.norm(x['kept_traj'].astype(np.float64)-target,axis=-1).mean(axis=-1)
    minimum=kept.min(1)
    best=np.where(kept==minimum[:,None],r,64).min(1)
    return dict(packing=side['packing'],top=top,switch=top!=top[0],top_ade=ade[np.arange(n),top],
                weighted_ade=(ade*p).sum(1),weighted_xy=np.einsum('iq,iqtd->itd',p,q),
                minADE6=minimum,best_kept=best)
