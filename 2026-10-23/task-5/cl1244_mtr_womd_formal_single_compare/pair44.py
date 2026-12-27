"""CL1244. Paired predictions stored on disk. CPU only. Do not import a model."""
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
        return np.empty(0,DT),[rejectrow(j,','.join(sorted(set(reject)))) for j in range(max(r['n_actions'] for r in records))]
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
    ii=np.flatnonzero(good)
    values=[]
    for z in [a,b]:
        pr=z['probs'][ii]
        need(np.isfinite(pr).all(),(k,'probabilities'))
        t=pr.argmax(axis=1)
        need(np.array_equal(z['top1'][ii],t),(k,'top1'))
        values.append((t,z['traj'][ii,t,:30,:2].astype(np.float64)))
    (t1,q1),(t2,q2)=values
    delta=q1-q2
    mm=1000*np.hypot(delta[:,:,0],delta[:,:,1])
    need(np.isfinite(mm).all(),(k,'top trajectory'))
    ar=np.empty(len(ii),DT)
    x=a['kept_ids'][ii];y=b['kept_ids'][ii]
    for nm,data in zip(DT.names,[k,ii,L,a['a_type'][ii],a['o_slot'][ii],a['i_index'][ii],h1,h2,t1,t2,(x!=y).any(1),(np.sort(x,axis=1)!=np.sort(y,axis=1)).any(1),mm.max(axis=1),mm.mean(axis=1)]): ar[nm]=data
    return ar,bad
def worker(k):
    try:return compare(k)
    except Exception as e:raise RuntimeError((CFG['s'],k,str(e))) from e
def main(s,workers):
    global CFG,INDEX,HEADS,ORIGIN
    start=time.monotonic()
    CFG=json.loads(P('roots'+s+'.json').read_bytes())
    INDEX,HEADS,ORIGIN=manifests(CFG)
    log('HEAD_OK',s,os.uname().nodename,workers)
    total=removed=0
    with open('action'+s+'.bin','xb') as out,open('unmatched'+s+'.jsonl','xb') as rej,open('checked'+s+'.tsv','x') as record:
        with mp.get_context('fork').Pool(workers) as pool:
            for k,(a,bad) in enumerate(pool.imap(worker,range(5858),chunksize=4)):
                out.write(a.tobytes())
                for item in bad:rej.write((json.dumps(item)+'\n').encode())
                total+=len(a);removed+=len(bad)
                print(k,ORIGIN[k],INDEX[0][k]['sha256'],INDEX[1][k]['sha256'],len(a),len(bad),sep='\t',file=record)
                if k==0 or (k+1)%200==0 or k==5857:log('PROGRESS',s,k+1,total,removed,round(time.monotonic()-start,1))
    need(total+removed==3150786,(total,removed))
    with open('schema'+s+'.json','x') as f:json.dump(DT.descr,f)
    log('END_PAIR',s,total,removed)
if __name__=='__main__':main(sys.argv[1],int(sys.argv[2]))
