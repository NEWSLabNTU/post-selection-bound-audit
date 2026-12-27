"""CL1254A derived from CL1244. Paired predictions stored on disk. CPU only. Do not import a model."""
import os, sys, json, io, hashlib, time, traceback, multiprocessing as mp
from pathlib import Path as P
import numpy as np
from itertools import zip_longest
def sha(b):return hashlib.sha256(b).hexdigest()
def objsha(z):return sha(json.dumps(z,sort_keys=True,separators=(',',':'),ensure_ascii=False).encode())
def need(ok,info):
    if not ok: raise ValueError(str(info))
def filehash(p):
    h=hashlib.sha256()
    with open(p,'rb') as f:
        for b in iter(lambda:f.read(4194304),b''):h.update(b)
    return h.hexdigest()
def log(*xs):print(time.strftime('%Y-%m-%dT%H:%M:%S%z'),*xs,flush=True)
ROLE=('formal','certificate')
DT=np.dtype([('ordinal','<i4'),('row','<i4'),('L','<i4'),('action','i1'),('slot','<i2'),('candidate','<i4'),('formal_host','<i2'),('single_host','<i2'),('formal_top','u1'),('single_top','u1'),('kept_changed','u1'),('kept_set_changed','u1'),('max_mm','<f8'),('mean_mm','<f8')])
def manifests(cfg):
    s=cfg['s']
    entries=[]; heads=[]; provenance=None
    for phase in ROLE:
        spec=cfg[phase]; root=P(spec['root']); blobs={}
        for n,h in spec['pins'].items():
            content=(root/n).read_bytes()
            need(sha(content)==h,(s,phase,n,'digest'))
            if n!='READBACK.json': blobs[n]=content
        head=json.loads(blobs['HEADER.json']);heads.append(head)
        ident=json.loads(blobs['RUN_IDENTITY.json'])
        ids=[ident['part_A'],ident['part_B']] if 'merged_parts' in ident else [ident]
        if phase=='certificate':
            if s=='06':
                merge=json.loads(blobs['MERGE.json'])
                provenance=[]
                for z in merge['parts']:
                    lo,hi=z['range_zero_based']
                    need(lo==len(provenance) and lo<hi,(s,'MERGE bounds'))
                    provenance.extend([int(z['host'])]*(hi-lo))
            elif s=='07':
                need('/thsxw_mtr_womd07_139_' in ids[0]['model']['checkpoint'],'07 origin')
                provenance=[139]*5858
            else:
                parts=ident['merged_parts']
                provenance=[]
                for key,v in zip(('a','b'),ids):
                    lo,hi=parts[key+'_range']
                    need(lo==len(provenance) and hi-lo+1==parts[key+'_windows'],(s,key,'bounds'))
                    provenance.extend([int(v['host'][-3:])]*(hi-lo+1))
        need(head['packing']==phase and head['batch_size']==(128 if phase=='formal' else 1),(s,phase,'packing'))
        need(head['model']['checkpoint_sha256']==cfg['ck'] and head['model']['seed']==20261000+int(s),'header model')
        for identpart in ids:
            m=identpart['model']
            need(identpart['input_sha256']==head['cache_header_sha256']=='a49f206229739486bee1567cd0300d64d11fe94b0aac3d77d8259a358b1b4390','input')
            need(identpart['selection_sha256']=='630de8a26781af773940f4c108bb6bab512b44056e968cdc1b889b0d5084b34e','selection')
            need(all(m[f]==heads[0]['model'][f] for f in ('checkpoint_sha256','seed','run_identity','mtr_source_sha256','run_config_sha256')),'run identity')
        rows=list(map(json.loads,blobs['LEDGER.jsonl'].splitlines()))
        need(len(rows)==5858 and sum(a['n_actions'] for a in rows)==3150786,'manifest dimensions')
        entries.append(rows)
    need(len(provenance)==5858,'provenance')
    if s=='06':
        for z in merge['parts']:
            lo,hi=z['range_zero_based']
            need(sum(r['n_actions'] for r in entries[1][lo:hi])==z['actions'],'merge actions')
    need(heads[0]['frame']==heads[1]['frame'],'frame')
    return entries,heads,provenance
def shard(root,rec):
    f=rec['file']
    need(f=='w/'+sha(rec['window_id'].encode())[:24]+'.npz',('pointer',f))
    path=P(root)/f
    data=path.read_bytes()
    need(sha(data)==rec['sha256'],('bad shard sha',str(path)))
    with np.load(io.BytesIO(data),allow_pickle=False) as z:
        meta=json.loads(z['side_json'].tobytes())
        a={k:z[k] for k in ('a_type','o_slot','i_index','probs','traj','kept_ids','top1')}
    return meta,a
def compare(k):
    records=[r[k] for r in INDEX]
    (f,a),(c,b)=[shard(CFG[p]['root'],row) for p,row in zip(ROLE,records)]
    n=records[0]['n_actions']; L=len(f['cand_ids']); nv=sum(v is not None for v in f['slot_ids'])
    bad=[]; reject=[]; h1=int(CFG['host']); h2=ORIGIN[k]
    for col in ('window_id','target_id','slot_ids','cand_ids','seed','frame','checkpoint_sha256','input_sha256','fixed_window_fields_sha256','n_actions'):
        if f[col]!=c[col]:reject.append(col)
    for i,side in enumerate((f,c)):
        rec=records[i]
        if not side['window_id']==rec['window_id']==HEADS[i]['window_order'][k]:reject.append('window_order')
        if not (side['seed']==20261000+int(CFG['s']) and side['frame']==HEADS[i]['frame'] and side['checkpoint_sha256']==CFG['ck']):reject.append('model')
        if not (side['n_actions']==rec['n_actions']==n and len(side['input_sha256'])==64 and all(len(side[q])==n for q in ['post_ids','post_ids_sha256','tensor_sha256'])):reject.append('manifest')
        if side['packing']!=ROLE[i] or side['batches']!=([1]*n if i else [min(128,n-j) for j in range(0,n,128)]):reject.append('batch')
    if nv+L*(nv-1)!=n or (L and nv!=32) or len(f['slot_ids'])!=32 or f['slot_ids'][0]!=f['target_id']:reject.append('dimensions')
    def rejectrow(j,why):
        def key(z):
            return tuple(int(z[t][j]) for t in ('a_type','o_slot','i_index')) if j<len(z['a_type']) else None
        return (k,j,why,key(a),key(b))
    if reject:
        raise ValueError([rejectrow(j,','.join(sorted(set(reject)))) for j in range(max(r['n_actions'] for r in records))])
    need(all(o['probs'].shape==(n,64) and o['traj'].shape==(n,64,30,2) and o['kept_ids'].shape==(n,6) for o in [a,b]),(k,'shapes'))
    good=np.ones(n,bool)
    for j,(ka,kb) in enumerate(zip(zip(a['a_type'].tolist(),a['o_slot'].tolist(),a['i_index'].tolist()),zip(b['a_type'].tolist(),b['o_slot'].tolist(),b['i_index'].tolist()))):
        want=(0,-1,-1) if j==0 else ((1,j,-1) if j<nv else (2,1+(j-nv)//L,(j-nv)%L))
        why=[]
        if ka!=kb or ka!=want:why.append('key/order')
        if f['tensor_sha256'][j]!=c['tensor_sha256'][j] or len(f['tensor_sha256'][j])!=64:why.append('tensor')
        if f['post_ids_sha256'][j]!=c['post_ids_sha256'][j] or f['post_ids'][j]!=c['post_ids'][j]:why.append('post')
        if why:
            good[j]=False;bad.append(rejectrow(j,','.join(why)))
    need(all(len(o[q])==n for o in [a,b] for q in ('a_type','o_slot','i_index','top1')),(k,'array length'))
    need(not bad and h1==h2==139,(k,bad[:1]))
    probs=[];tops=[];gaps=[];errs=[];ties=[]
    for side in (a,b):
        p=side['probs'].astype(np.float64)
        need(np.isfinite(p).all() and np.isfinite(side['traj']).all(),(k,'finite'))
        err=abs(p.sum(axis=1)-1).max()
        t=p.argmax(axis=1)
        need(err<=1e-6 and np.array_equal(t,side['top1']),(k,err,'sum/top'))
        need(np.all(p[np.arange(n),side['kept_ids'][:,0].astype(int)]==p.max(axis=1)),(k,'kept winner'))
        q=np.sort(p,axis=1)
        gaps.append(q[:,-1]-q[:,-2]);tops.append(t);probs.append(p);errs.append(err)
        ties.append(int((gaps[-1]==0).sum()))
    dc=np.abs(a['traj'].astype(np.float64)-b['traj'].astype(np.float64)).reshape(n,-1).max(1)
    dp=np.abs(probs[0]-probs[1]).max(1)
    ch=np.flatnonzero(tops[0]!=tops[1])
    need(np.all(gaps[0][ch]<=2*dp[ch]),(k,'reach'))
    def row(j):
        return [k,int(j),f['window_id'],*[int(a[x][j]) for x in ('a_type','o_slot','i_index')],int(tops[0][j]),int(tops[1][j]),dc[j],gaps[0][j],gaps[1][j],dp[j]]
    return [n,int((dc>1e-4).sum()),int((dc>1e-3).sum()),len(ch),*ties], [*errs,dp.max()], row(dc.argmax()), [row(j) for j in ch], dc.tobytes(), [r['sha256'] for r in records]
for s,nw,na,nc in [('07',5858,3150786,1472),('08',3645,2031875,1148)]:
    CFG=json.loads((P('/home/thsxw/cl1244_mtr_pair_v1')/('roots'+s+'.json')).read_bytes())
    INDEX,HEADS,ORIGIN=manifests(CFG)
    need(ORIGIN==[139]*nw+[133]*(5858-nw),'origin')
    need(len(set(HEADS[0]['window_order'][:nw]))==nw,'distinct')
    ct=np.zeros(6,dtype=np.int64);mx=np.zeros(3);best=[None,None]
    with open(s+'.changes','x') as out, open(s+'.dc','xb') as raw,open(s+'.checked','x') as rec,mp.get_context('fork').Pool(5) as pool:
        for k,(counts,maxima,peak,changed,data,pins) in enumerate(pool.imap(compare,range(nw))):
            ct+=counts;mx=np.maximum(mx,maxima)
            if best[0] is None or peak[8]>best[0][8]:best[0]=peak
            for r in changed:
                if best[1] is None or r[9]>best[1][9]:best[1]=r
                print(json.dumps(r),file=out)
            raw.write(data);print(k,counts[0],*pins,file=rec)
            if k%500==0:log('OK',s,k)
    need(ct[0]==na and ct[3]==nc,(s,ct))
    with open(s+'.summary','x') as f:print(json.dumps(dict(seed=s,windows=nw,counts=ct.tolist(),maxima=mx.tolist(),selectors=best)),file=f)
    log('COMPLETE',s,ct.tolist())
