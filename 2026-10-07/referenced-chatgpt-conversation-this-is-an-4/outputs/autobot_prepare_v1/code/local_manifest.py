"""Mini-only CPU manifest: hashes and real frame identities, no trajectory values."""
import os, sys
os.nice(19)
sys.dont_write_bytecode = True
os.environ['CUDA_VISIBLE_DEVICES'] = ''
os.environ['OMP_NUM_THREADS'] = '1'
import csv, json, hashlib, sqlite3, re, bisect, time
from pathlib import Path
from collections import defaultdict
import numpy as np

OUT = Path('outputs/autobot_prepare_v1')
ROOT = Path('/home/thsxw/Wayformer-Nuplan-dataset')
MINI = ROOT/'nuplan-v1.1/mini'
IDS = json.loads(Path('outputs/neighbor_split_audit_v1/id_lists.json').read_text())
ALLOW = set(IDS['official_mini52'])
DENY = set(IDS['sealed20']) | set(IDS['dev80'])
split = list(csv.DictReader((OUT/'source/frozen_lists/mini_split.csv').open()))
role = {r:r0['role'] for r0 in split for r in r0['recording_names'].split(';')}
assert set(role) == ALLOW and not ALLOW & DENY
def sha(p):
    h=hashlib.sha256()
    with p.open('rb') as f:
        for b in iter(lambda:f.read(8<<20),b''): h.update(b)
    return h.hexdigest()
def group(p): return re.match(r'^(.*_veh-\d+)_\d+_\d+$',p.stem).group(1)
def day(g): return g[:10]+'|'+g.split('_veh-')[1]
def write(name, obj): (OUT/'manifests'/name).write_text(json.dumps(obj,ensure_ascii=False,indent=1))
def dump(name, rows):
    with (OUT/'manifests'/name).open('w',newline='') as f:
        w=csv.DictWriter(f,fieldnames=list(rows[0]));w.writeheader();w.writerows(rows)
files=[]; shards=defaultdict(list)
dbs=sorted(MINI.glob('*.db')); assert len(dbs)==64
for j,p in enumerate(dbs):
    g=group(p); assert g in ALLOW and g not in DENY and p.parent==MINI
    st=p.stat(); h=sha(p)
    c=sqlite3.connect(p.as_uri()+'?mode=ro&immutable=1',uri=True)
    loc,mapv=c.execute('SELECT location,map_version FROM log').fetchone()
    rr=c.execute("SELECT lp.token,lp.timestamp,ep.token IS NOT NULL FROM lidar_pc lp JOIN lidar l ON l.token=lp.lidar_token LEFT JOIN ego_pose ep ON ep.token=lp.ego_pose_token WHERE l.channel='MergedPointCloud' ORDER BY lp.timestamp").fetchall();c.close()
    assert p.stat().st_mtime_ns==st.st_mtime_ns and p.stat().st_size==st.st_size
    ts=np.array([r[1] for r in rr],np.int64);assert np.all(np.diff(ts)>0)
    shards[g].append(dict(db=p.name,times=ts,tokens=[bytes(r[0]).hex() for r in rr],poses=np.array([bool(r[2]) for r in rr]),city=loc,map_name=mapv))
    files.append(dict(relative_path=str(p.relative_to(ROOT)),bytes=st.st_size,sha256=h,mtime_ns=st.st_mtime_ns,kind='mini_db',recording=g,vehicle_day=day(g)))
    print('HASH',j+1,64,p.name,flush=True)
assert set(shards)==ALLOW
for p in sorted((ROOT/'maps').rglob('*')):
    if p.is_file():
        st=p.stat(); files.append(dict(relative_path=str(p.relative_to(ROOT)),bytes=st.st_size,sha256=sha(p),mtime_ns=st.st_mtime_ns,kind='map',recording='',vehicle_day=''))
write('FILES.json',dict(source_root=str(ROOT),files=files,db_count=64,db_bytes=sum(r['bytes'] for r in files if r['kind']=='mini_db'),map_bytes=sum(r['bytes'] for r in files if r['kind']=='map')))
dump('FILES.csv',files)
def row(g,s,i,grid,indices):
    return dict(recording=g,vehicle_day=day(g),city=s['city'],role=role[g],db=s['db'],map_name=s['map_name'],grid_timestamp_us=int(grid),anchor_token=s['tokens'][i],anchor_timestamp_us=int(s['times'][i]),initial_token=s['tokens'][indices[0]],initial_timestamp_us=int(s['times'][indices[0]]),expected_tokens=[s['tokens'][k] for k in indices],expected_timestamps_us=[int(s['times'][k]) for k in indices],shard_first_us=int(s['times'][0]),shard_last_us=int(s['times'][-1]))
train=[];validation=[]; capacity=[]
OFF=np.arange(-20,31,dtype=np.int64)*100000
for g in sorted(shards):
    ss=sorted(shards[g],key=lambda s:s['times'][0]);start=min(s['times'][0] for s in ss)+2000000;end=max(s['times'][-1] for s in ss)
    grids=np.arange(start,end+1,2000000,dtype=np.int64);seen=set(); eligible=[]
    for s in ss:
        ts=s['times'];T=grids[:,None]+OFF[None,:];hi=np.searchsorted(ts,T);lo=hi-1
        dl=np.where(lo>=0,abs(T-ts[np.clip(lo,0,len(ts)-1)]),np.iinfo(np.int64).max)
        dh=np.where(hi<len(ts),abs(ts[np.clip(hi,0,len(ts)-1)]-T),np.iinfo(np.int64).max)
        ix=np.where(dl<=dh,np.clip(lo,0,len(ts)-1),np.clip(hi,0,len(ts)-1));ok=((np.minimum(dl,dh)<=30000)&s['poses'][ix]).all(1)
        for j in np.flatnonzero(ok):
            if int(grids[j]) in seen:continue
            seen.add(int(grids[j])); i=int(ix[j,20]);eligible.append(row(g,s,i,int(grids[j]),ix[j]))
    capacity.append(dict(recording=g,role=role[g],anchors_2s=len(eligible)))
    if role[g]=='train': train.extend(eligible)
    else:
        # Exact registered development-window rule, applied per shard then recording cap.
        vv=[]
        for s in ss:
            ts=s['times'];n=len(ts)
            for target in range(int(ts[0])+2000000,int(ts[-1])-3000000+1,15000000):
                hi=bisect.bisect_left(ts,target);ii=min([k for k in (hi-1,hi) if 0<=k<n],key=lambda k:(abs(int(ts[k])-target),k))
                if abs(int(ts[ii])-target)>75000 or ii<40 or ii+60>=n:continue
                ix=np.arange(ii-40,ii+61,2);assert len(ix)==51
                if not s['poses'][ix].all() or np.any(np.diff(ts[ii-40:ii+61])>100000):continue
                vv.append(row(g,s,ii,target,ix))
        unique={r['anchor_token']:r for r in vv}
        def key(r):return hashlib.sha256(('power-capacity-v1-20261012|'+g+'|'+r['anchor_token']).encode()).hexdigest()
        chosen=sorted(sorted(unique.values(),key=key)[:20],key=lambda r:r['anchor_timestamp_us']);validation.extend(chosen)
assert sum(r['anchors_2s'] for r in capacity)==12831
assert len(train)==10080
byday=defaultdict(list)
for r in train: byday[r['vehicle_day']].append(r)
tentative=[]
for d,rr in sorted(byday.items()):
    rr.sort(key=lambda r:(r['anchor_timestamp_us'],r['recording'],r['anchor_token']))
    idx=[int((i+.5)*len(rr)//500) for i in range(500)] if len(rr)>500 else list(range(len(rr)))
    for k in idx: tentative.append(dict(rr[k],cap_index_before_conversion=k))
assert len(tentative)==8865
assert len({r['vehicle_day'] for r in validation})==8
write('TRAIN_CANDIDATES.json',dict(windows=train,scope='ALL eligible training anchors before conversion success and cap500; final cap applied to successful conversions'))
write('TRAIN_TENTATIVE_CAP500.json',dict(windows=tentative,scope='tentative only; cap must be recomputed on successful conversions'))
write('VALIDATION_WINDOWS.json',dict(windows=validation,scope='registered grid/hash rule before conversion; failed conversions recorded'))
cert=[]
allrows=train+validation
for city in sorted({r['city'] for r in allrows}):
    rr=[r for r in allrows if r['city']==city]
    cert.append(min(rr,key=lambda r:(r['initial_timestamp_us']-r['shard_first_us'],r['recording'],r['anchor_token'])))
    cert.append(min(rr,key=lambda r:(r['shard_last_us']-r['expected_timestamps_us'][-1],r['recording'],r['anchor_token'])))
known={r['anchor_token'] for r in cert}
for r in sorted(allrows,key=lambda r:hashlib.sha256(('mini-cert-v1|'+r['recording']+'|'+r['anchor_token']).encode()).hexdigest()):
    if r['anchor_token'] not in known:cert.append(r);known.add(r['anchor_token'])
    if len(cert)==10:break
assert len(cert)==10
write('MINI_CERT_WINDOWS.json',dict(windows=cert,selection='per city nearest shard start/end plus fixed hash to ten; input/outcome blind'))
write('LOCAL_STATUS.json',dict(db_files=64,recordings=52,vehicle_days=35,all_2s_anchors=12831,training_candidates=10080,tentative_training_cap500=8865,validation_windows=len(validation),validation_days=len({r['vehicle_day'] for r in validation}),cert_windows=10,no_model_forward=True,no_metrics=True,no_sealed_access=True))
print('LOCAL_MANIFEST_COMPLETE',len(train),len(tentative),len(validation),flush=True)
