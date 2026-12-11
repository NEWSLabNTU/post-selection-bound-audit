"""Build a mock /root/autodl-tmp for rehearsing composition_run_v3 CPU stages.
Real: G tables, H action maps (incl. real tokens/groups of H windows), H step1_summary, hcommon/h_data copies.
Synthetic: native.npz/complete.json/gains.npz contents, plan.json, partition, H records, manifests (hashes of synthetic files)."""
import json, gzip, csv, hashlib, shutil, os, sys
from pathlib import Path
import numpy as np
LOC=Path('/mnt/user-data/uploads/zhe-g/outputs'); B=Path('/root/autodl-tmp')
SRC=B/'data_size_learning_curve_v1'; G=B/'matching_subset_v1'; H=B/'h_run_v1'
KK={'SF':18,'WF':19}; ONE={'vehicle':[1,0,0],'pedestrian':[0,1,0],'bicycle':[0,0,1]}
rng=np.random.default_rng(0)
def sha(p): return hashlib.sha256(Path(p).read_bytes()).hexdigest()
if B.exists(): shutil.rmtree(B)
(G/'tables').mkdir(parents=True); (G/'work').mkdir(parents=True)
for p in (LOC/'matching_subset_v1/returned_server/tables').iterdir(): shutil.copy2(p,G/'tables'/p.name)
shutil.copy2(LOC/'matching_subset_v1/returned_server/work/saved_tables_validation.json',G/'work/saved_tables_validation.json')
for d in ['structure','formal','code']: (H/d).mkdir(parents=True)
for m in KK: shutil.copy2(LOC/f'h_run_v1/structure/action_map_{m}.npz',H/'structure'/f'action_map_{m}.npz')
shutil.copy2(LOC/'h_run_v1/step1_summary.json',H/'step1_summary.json')
for f in ['hcommon.py','h_data.py']: shutil.copy2(LOC/'h_run_v1/code'/f,H/'code'/f)
def table(m,name,role):
    with gzip.open(G/'tables'/f'{name}_{m}_{role}.csv.gz','rt') as f: return list(csv.DictReader(f))
def side(m,role):
    with gzip.open(G/'tables'/f'sidecar_{m}_{role}.json.gz','rt') as f: return json.load(f)
# all 994 windows (same set for both models) from the real read manifests
allsid={m:sorted(p.split('/')[-2] for p in json.load(open(LOC/f'matching_subset_v1/returned_server/work/read_{m}.json')) if p.endswith('/native.npz')) for m in KK}
assert allsid['SF']==allsid['WF'] and len(allsid['SF'])==994
rec={}
def setrec(s,r):
    assert rec.setdefault(s,r)==r,('recording conflict',s,r,rec[s])
hman={}; gread={}
for m,K in KK.items():
    with np.load(H/'structure'/f'action_map_{m}.npz',allow_pickle=False) as f: am={k:f[k] for k in f.files}
    amidx={str(s):i for i,s in enumerate(am['scene_ids'])}
    for s,g in zip(am['scene_ids'],am['groups']): setrec(str(s),str(g))
    tok={}; typ={}; g8={}; c4={}; N={}
    for s,i in amidx.items():
        N[s]=int(am['N'][i]); a,b=int(am['token_offsets'][i]),int(am['token_offsets'][i+1]); tok[s]=[str(t) for t in am['tokens'][a:b]]; assert len(tok[s])==N[s]
    for role in ['main','swap']:
        D=table(m,'donors',role); P=table(m,'pairs',role); S=side(m,role)
        for d,sc in zip(D,S):
            setrec(d['window_id'],d['recording']); setrec(d['d_window_id'],d['d_recording'])
            ip=int(d['i_rank'])-1; dp=int(d['d_pool_pos']); t=d['type']
            for key in [(d['window_id'],ip),(d['d_window_id'],dp)]: assert typ.setdefault(key,t)==t,('type conflict',key)
            k=(d['d_window_id'],dp); og=tuple(float(x) for x in sc['original_g'])
            assert g8.setdefault(k,og)==og and c4.setdefault(k,float(sc['original_col4']))==float(sc['original_col4'])
            s=d['d_window_id']
            if s in amidx: assert tok[s][dp]==d['d_token'],('real donor token differs',s,dp)
            else:
                N[s]=max(N.get(s,0),dp+1); tok.setdefault(s,{})
                if isinstance(tok[s],dict): assert tok[s].setdefault(dp,d['d_token'])==d['d_token']
        for p in P:
            s=p['window_id']; assert s in amidx
            assert tok[s][int(p['o_rank'])-1]==p['o_token'] and tok[s][int(p['i_rank'])-1]==p['i_token'],('real target token differs',s)
    for s in allsid[m]:
        n=N.get(s,KK[m]); t=tok.get(s,{})
        if isinstance(t,dict): N[s]=n=max(n,K); tok[s]=[t.get(j,f'{s[:8]}x{j}') for j in range(n)]
    for s in allsid[m]:
        n=N[s]; d=SRC/'data'/m/s; d.mkdir(parents=True,exist_ok=True)
        pool=rng.normal(size=(n,20,9)).astype(np.float32)
        for j in range(n):
            t=typ.get((s,j),['vehicle','pedestrian','bicycle'][j%3]); pool[j,:,5:8]=np.array(ONE[t],np.float32)
            if (s,j) in g8: pool[j,:,8]=np.array(g8[(s,j)],np.float32); pool[j,:,4]=np.float32(c4[(s,j)])
        ego=rng.normal(size=(20,9)).astype(np.float32); ego[:,5:8]=np.array([1,0,0],np.float32)
        base=np.concatenate([ego[None],pool[:K]]).astype(np.float32) if n>=K else np.zeros((K+1,20,9),np.float32)
        np.savez(d/'native.npz',pool=pool,ego=ego,matrix=rng.normal(size=(8,4)).astype(np.float32),baseline_agents=base,labels=rng.normal(size=(30,4)).astype(np.float32),history_times=np.zeros(20,np.float32))
        (d/'complete.json').write_text(json.dumps(dict(tokens=tok[s])))
        cnt=K*max(0,n-K); np.savez(d/'gains.npz',J1=np.zeros(cnt),minADE=np.zeros(cnt))
        for f in ['native.npz','complete.json']: gread.setdefault(m,{})[str(d/f)]=dict(sha256=sha(d/f),fields=[])
        if s in amidx:
            for f in ['native.npz','complete.json','gains.npz']: hman[str(d/f)]=sha(d/f)
    (G/'work'/f'read_{m}.json').write_text(json.dumps(gread[m]))
    (H/'structure'/f'structure_{m}.json').write_text(json.dumps(dict(action_map=dict(sha256=sha(H/'structure'/f'action_map_{m}.npz')))))
    with (H/'formal'/f'records_{m}.csv').open('w',newline='') as f:
        w=csv.writer(f); w.writerow(['model','scene_id','recording','ftype','draw','obj_rank','theta','delta','J_top1','J_minADE6'])
        for s in amidx: w.writerow([m,s,rec[s],'base',0,0,'','','1.0','1.0' if m=='WF' else ''])
(H/'inputs_manifest.json').write_text(json.dumps(dict(generated_utc='mock',count=len(hman),entries=[dict(path=p,sha256=h) for p,h in hman.items()])))
groups=sorted(set(rec.values())); fill=[f'fillgrp{i:02d}' for i in range(80-len(groups))]; groups+=fill
for j,s in enumerate(allsid['SF']):
    if s not in rec: rec[s]=fill[j%len(fill)] if fill else groups[j%80]
assert len(set(rec[s] for s in allsid['SF']))==80, len(set(rec[s] for s in allsid['SF']))
(SRC/'plan.json').write_text(json.dumps(dict(queue=[dict(scene_id=s,group=rec[s]) for s in allsid['SF']],K=KK,models=list(KK),groups=groups)))
(B/'data_expansion_audit_v1').mkdir(parents=True)
(B/'data_expansion_audit_v1/NEW_DATA_PARTITION.json').write_text(json.dumps(dict(sealed_confirmation_groups=[f'SEALGRP{i:02d}' for i in range(20)])))
(B/'envs/confirmation/bin').mkdir(parents=True); os.symlink('/usr/bin/python3',B/'envs/confirmation/bin/python')
print('MOCK READY', {m:len(gread[m]) for m in gread}, 'H entries', len(hman), 'recordings in G', len(set(rec.values()))-len(fill))
print('MOCK_READ_SHA', {m:sha(G/'work'/f'read_{m}.json') for m in KK})
