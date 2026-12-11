import os,sys,json,pickle,csv,hashlib,sqlite3,collections,time,traceback,importlib.util,types,shutil,gc,ctypes
from pathlib import Path
os.environ.update(CUDA_VISIBLE_DEVICES='',OMP_NUM_THREADS='1',MKL_NUM_THREADS='1',OPENBLAS_NUM_THREADS='1',HDF5_USE_FILE_LOCKING='FALSE')
sys.dont_write_bytecode=True
import numpy as np,h5py
N=Path('/root/autodl-tmp/autobot_data_check_v1');P=Path('/root/autodl-tmp/autobot_prepare_v1');R=Path('/root/autodl-tmp/autobot_cert_v1/repos')
def load(p): return json.loads(Path(p).read_text())
def save(p,v):
 p=N/p;p.parent.mkdir(parents=True,exist_ok=True);q=p.with_suffix('.tmp');q.write_text(json.dumps(v,indent=1,ensure_ascii=False,default=str));q.replace(p)
def csvout(p,rows):
 p=N/p;p.parent.mkdir(parents=True,exist_ok=True)
 with p.open('w',newline='') as f:
  if rows:
   w=csv.DictWriter(f,fieldnames=sorted(set().union(*(r.keys() for r in rows))));w.writeheader();w.writerows(rows)
def sha(p):
 h=hashlib.sha256()
 with open(p,'rb') as f:
  for b in iter(lambda:f.read(8<<20),b''):h.update(b)
 return h.hexdigest()
def unit(d): return 'mini_'+d.replace('|','_').replace('.','')
def decode(x): return x.decode() if isinstance(x,bytes) else x
FILES=load(P/'manifests/FILES.json')['files'];ALLOW={r['recording'] for r in FILES if r['kind']=='mini_db'};DENY=set(load(P/'source/id_lists.json')['sealed20'])
assert not ALLOW&DENY
RAW=(P/'raw/nuplan-v1.1/mini').resolve()
def dbconn(name):
 p=(RAW/name).resolve();rec=next(r['recording'] for r in FILES if r['kind']=='mini_db' and Path(r['relative_path']).name==name)
 assert p.parent==RAW and rec in ALLOW and rec not in DENY
 return sqlite3.connect(p.as_uri()+'?mode=ro&immutable=1',uri=True)
def phase_scan():
 assert load(P/'PREPARATION_RESULT.json')['complete']
 keep=['recording','vehicle_day','city','role','db','map_name','grid_timestamp_us','anchor_token','anchor_timestamp_us','initial_token','initial_timestamp_us','shard_first_us','shard_last_us','sn_id','export_file']
 def slim(rows):return [{k:v for k,v in w.items() if k in keep} for w in rows]
 def trim():gc.collect();ctypes.CDLL('libc.so.6').malloc_trim(0)
 cand=slim(load(P/'manifests/TRAIN_CANDIDATES.json')['windows']);trim()
 val=slim(load(P/'manifests/VALIDATION_WINDOWS.json')['windows']);trim()
 tentative=collections.Counter(w['vehicle_day'] for w in load(P/'manifests/TRAIN_TENTATIVE_CAP500.json')['windows']);trim()
 allrows=cand+val;by=collections.defaultdict(list)
 for w in allrows: by[(w['role'],w['vehicle_day'])].append(w)
 assert sum(k[0]=='train' for k in by)==27 and sum(k[0]=='validation' for k in by)==8
 final=[];ledger=[];failures=[];scan=[];cap=[];cfiles=[];keyrows=[];abnormal=[]
 fields={'obj_trajs':(...,slice(0,2)),'obj_trajs_mask':None,'track_index_to_predict':None,'map_polylines':(...,slice(0,2)),'map_polylines_mask':None,'center_gt_trajs':(...,slice(0,2)),'center_gt_trajs_mask':None,'center_gt_final_valid_idx':None}
 for phase,day in sorted(by):
  u=unit(day);dest=P/'sn'/phase/u;s=load(dest/'selected_windows.json');cm=load(dest/'conversion_manifest.json');rc=load(dest/'CACHE_RECEIPT.json');idx=P/'cache'/u/phase/'file_list.pkl'
  fl=pickle.loads(idx.read_bytes());good=cm['success'];bad=cm['failures'];cw=by[(phase,day)];ct={w['anchor_token']:w for w in cw}
  assert len(ct)==len(cw) and {x['anchor_token'] for x in good}|{x['anchor_token'] for x in bad}==set(ct)
  assert not {x['anchor_token'] for x in good}&{x['anchor_token'] for x in bad}
  want=sorted(good,key=lambda x:(x['anchor_timestamp_us'],x['recording'],x['anchor_token']))
  if phase=='train' and len(want)>500: want=[want[((2*j+1)*len(want))//1000] for j in range(500)]
  eq={x['anchor_token'] for x in want}=={x['anchor_token'] for x in s['windows']}
  cap.append(dict(role=phase,vehicle_day=day,successful=len(good),selected=len(s['windows']),cap_triggered=phase=='train' and len(good)>500,independent_equal=eq))
  if not eq: abnormal.append(dict(role=phase,vehicle_day=day,reason='independent cap mismatch'));continue
  assert len(s['windows'])==len(fl)==rc['windows']==(min(len(good),500) if phase=='train' else len(good))
  sm={w['sn_id']:w for w in s['windows']};assert len(sm)==len(s['windows']);seen=[];per=collections.Counter();hps=collections.defaultdict(list)
  for k,v in fl.items(): hps[v['h5_path']].append(k)
  for hp,ks in hps.items():
   assert Path(hp).resolve().is_relative_to((P/'cache').resolve())
   with h5py.File(hp,'r') as hf:
    for k in ks:
     g=hf[k];sid=decode(g['scenario_id'][()]);assert sid in sm;w=sm[sid];seen.append(sid)
     tgt=decode(g['center_objects_id'][()]);ti=int(g['track_index_to_predict'][()]);hist=g['obj_trajs_mask'][()];gtmask=g['center_gt_trajs_mask'][()];fi=float(g['center_gt_final_valid_idx'][()])
     ego_hist=hist[ti];hm=bool(ego_hist.shape==(21,) and ego_hist.all());fm=bool(gtmask.shape==(30,) and gtmask.all());idxok=fi==29
     maps=g['map_polylines_mask'][()];empty_map=not bool(maps.any());other=hist.copy();other[ti]=False;empty_agents=not bool(other.any())
     nf=[]
     for name,sl in fields.items():
      a=g[name][()];a=a if sl is None else a[sl]
      if np.asarray(a).dtype.kind in 'fc' and not np.isfinite(a).all():nf.append(name)
     rec=dict(role=phase,vehicle_day=day,city=w['city'],scenario_id=sid,anchor_token=w['anchor_token'],target=str(tgt),ego_history_all_valid=hm,ego_future_all_valid=fm,final_idx_ok=idxok,empty_map=empty_map,empty_agents=empty_agents,nonfinite_fields='|'.join(nf))
     scan.append(rec);per.update(dict(samples=1,history_bad=not hm,future_bad=not fm,final_idx_bad=not idxok,empty_map=empty_map,empty_agents=empty_agents,nonfinite=bool(nf)))
     if not(hm and fm and idxok) or nf or empty_map:abnormal.append(rec)
     keyrows.append(dict(role=phase,unit=u,group=k,scenario_id=sid,target=str(tgt),h5_path=hp))
   cfiles.append(dict(path=str(Path(hp).relative_to(P)),bytes=Path(hp).stat().st_size,sha256=sha(hp),samples=len(ks)))
  assert sorted(seen)==sorted(sm) and len(set(seen))==len(seen)
  cfiles.append(dict(path=str(idx.relative_to(P)),bytes=idx.stat().st_size,sha256=sha(idx),samples=len(fl)))
  for w in cw:
   err=next((x['error'] for x in bad if x['anchor_token']==w['anchor_token']),'')
   failures.append(dict(role=phase,vehicle_day=day,city=w['city'],db=w['db'],recording=w['recording'],anchor_token=w['anchor_token'],converted=w['anchor_token'] in {x['anchor_token'] for x in good},selected=w['anchor_token'] in {x['anchor_token'] for x in s['windows']},reason=err,manual_classification_required=bool(err and 'actual frame identities differ' in err)))
  ledger.append(dict(role=phase,vehicle_day=day,city=cw[0]['city'],capacity_candidates=len(cw),tentative_cap_count=tentative[day] if phase=='train' else len(cw),converted=len(good),failed=len(bad),selected=len(s['windows']),cache_samples=len(fl),key_equal=True,cap_equal=eq,**dict(per)))
  final.extend(slim(s['windows']));save('logs/SCAN_PROGRESS.json',dict(last=day,role=phase,units_done=len(ledger),samples_done=len(scan),abnormal=len(abnormal)));print('SCAN',phase,day,len(fl),'anomalies',len(abnormal),flush=True)
  del cm,s,good,bad,want,sm,fl;trim()
 csvout('item1/candidate_ledger.csv',failures);csvout('item2/cap_comparison.csv',cap);csvout('item4/full_scan.csv',scan);csvout('item5/day_counts.csv',ledger);save('item4/abnormal.json',abnormal)
 save('item7/cache_keys.json',keyrows);save('item7/FINAL_WINDOWS.json',dict(windows=final));save('item7/CACHE_MANIFEST.json',dict(files=cfiles,bytes=sum(x['bytes'] for x in cfiles),train_samples=sum(x['role']=='train' for x in scan),validation_samples=sum(x['role']=='validation' for x in scan)))
 csvout('item7/cache_manifest.csv',cfiles)
 save('item4/summary.json',dict(scanned=len(scan),abnormal=len(abnormal),empty_map=sum(x['empty_map'] for x in scan),empty_agents=sum(x['empty_agents'] for x in scan),all_pass=not abnormal))
 save('item1/summary.json',dict(candidates=len(failures),success=sum(x['converted'] for x in failures),failures=sum(not x['converted'] for x in failures),failure_types=dict(collections.Counter(x['reason'] for x in failures if x['reason'])),production_code_sha256=sha(P/'code/prepare_mini.py'),production_code_mtime_ns=(P/'code/prepare_mini.py').stat().st_mtime_ns,historical_same_code='cannot certify full historical continuity from final file alone; compare archived prep hash and launch/log timestamps'))
 # Freeze selection BEFORE independent time checking / regeneration.
 selected=[];H=lambda k:hashlib.sha256(('autobot-data-time-v1|'+k).encode()).hexdigest()
 for phase in ['train','validation']:
  rr=[w for w in final if w['role']==phase]
  bydb=collections.defaultdict(list);bd=collections.defaultdict(list)
  for w in rr:bydb[w['db']].append(w);bd[w['vehicle_day']].append(w)
  for vv in bydb.values():selected += [min(vv,key=lambda w:w['anchor_timestamp_us']),max(vv,key=lambda w:w['anchor_timestamp_us'])]
  if phase=='validation':selected+=rr
  else:
   for vv in bd.values():selected+=sorted(vv,key=lambda w:H(w['recording']+'|'+w['anchor_token']))[:10]
 selected=list({(w['recording'],w['anchor_token']):w for w in selected}.values())
 full_by={}
 for w in selected:
  kk=(w['role'],w['vehicle_day'])
  if kk not in full_by:full_by[kk]={x['anchor_token']:x for x in load(P/'sn'/w['role']/unit(w['vehicle_day'])/'selected_windows.json')['windows']}
 selected=[full_by[(w['role'],w['vehicle_day'])][w['anchor_token']] for w in selected];del full_by;trim()
 save('item3/time_samples_frozen.json',dict(rule='per shard earliest/latest selected; per train day first10 SHA256(autobot-data-time-v1|recording|anchor_token); all validation',windows=selected))
 # Preserve original four samples, extend the deferred cities by THE SAME frozen walk.
 old=load(N/'source/crossmachine_samples.json');sample=old['samples'][:];walk=[];H=lambda k:hashlib.sha256(('autobot-crossmachine-v1|'+k).encode()).hexdigest();sf={w['anchor_token']:w for w in final}
 for city,slots in old['train_deferred_slots'].items():
  rr=sorted([w for w in cand if w['city']==city],key=lambda w:H(w['recording']+'|'+str(w['grid_timestamp_us'])))
  got=0
  for rank,w in enumerate(rr):
   k=w['recording']+'|'+str(w['grid_timestamp_us']);taken=w['anchor_token'] in sf;walk.append(dict(city=city,rank=rank+1,key=k,selected=taken))
   if not taken:continue
   x=sf[w['anchor_token']];sample.append(dict(role='train',city=city,key=k,sha256=H(k),rank_in_city=rank+1,unit=unit(w['vehicle_day']),vehicle_day=w['vehicle_day'],recording=w['recording'],db=w['db'],anchor_token=w['anchor_token'],sn_id=x['sn_id'],export_file=x['export_file']));got+=1
   if got==slots:break
  assert got==slots
 assert len(sample)==10
 save('item10/crossmachine_samples_full.json',dict(rule=old['rule'],samples=sample,original_samples=old['samples'],walk_log=walk));save('item10/crossmachine_samples.json',dict(samples=[s for s in sample if s['key'] not in {o['key'] for o in old['samples']}]))
 # Export only inputs/cache for six samples.
 export=N/'item10/prod_export';export.mkdir(exist_ok=True)
 for s in sample[4:]:
  # originals are train2+val2; all append entries are new train6.
  if s['key'] in {o['key'] for o in old['samples']}:continue
  dest=export/'sn'/s['role']/s['unit'];dest.mkdir(parents=True,exist_ok=True);shutil.copy2(P/'sn'/s['role']/s['unit']/s['export_file'],dest/s['export_file'])
  fl=pickle.loads((P/'cache'/s['unit']/s['role']/'file_list.pkl').read_bytes());found=None
  for hp in {v['h5_path'] for v in fl.values()}:
   with h5py.File(hp,'r') as f:
    for k,v in fl.items():
     if v['h5_path']!=hp or decode(f[k]['scenario_id'][()])!=s['sn_id']:continue
     g=f[k];rec={n:decode(g[n][()]) for n in g.keys()};meta=dict(group_name=k,h5_path=hp,file_list_entry=v,h5_dtypes={n:str(g[n].dtype) for n in g.keys()});found=dict(record=rec,meta=meta)
  assert found is not None
  d=export/'cache';d.mkdir(exist_ok=True);(d/f"{s['role']}__{s['unit']}__{s['sn_id']}.pkl").write_bytes(pickle.dumps(found,protocol=4))
 print('SCAN_DONE',len(scan),len(abnormal),flush=True)
def phase_time():
 from nuplan.planning.scenario_builder.nuplan_db.nuplan_scenario import NuPlanScenario
 from nuplan.planning.scenario_builder.nuplan_db.nuplan_scenario_utils import ScenarioExtractionInfo
 from nuplan.common.actor_state.vehicle_parameters import get_pacifica_parameters
 rows=load(N/'item3/time_samples_frozen.json')['windows'];out=[];dbs={}
 native=sqlite3.connect
 def ro(path,*a,**k):
  p=Path(str(path).removeprefix('file:').split('?')[0]).resolve();assert p.parent==RAW
  assert any(Path(f['relative_path']).name==p.name and f['recording'] in ALLOW and f['recording'] not in DENY for f in FILES if f['kind']=='mini_db')
  k.pop('uri',None);return native(p.as_uri()+'?mode=ro&immutable=1',*a,uri=True,**k)
 sqlite3.connect=ro
 failures=[]
 for i,w in enumerate(rows):
  if w['db'] not in dbs:
   c=dbconn(w['db']);r=c.execute("SELECT lp.token,lp.timestamp,ep.token IS NOT NULL FROM lidar_pc lp JOIN lidar l ON l.token=lp.lidar_token LEFT JOIN ego_pose ep ON ep.token=lp.ego_pose_token WHERE l.channel='MergedPointCloud' ORDER BY lp.timestamp").fetchall();c.close();dbs[w['db']]=(np.array([a[1] for a in r],np.int64),[bytes(a[0]).hex() for a in r],np.array([bool(a[2]) for a in r]))
  ts,tok,pose=dbs[w['db']];targets=w['grid_timestamp_us']+np.arange(-20,31)*100000;ix=[]
  for t in targets:
   j=int(np.searchsorted(ts,t));opts=[z for z in (j-1,j) if 0<=z<len(ts)];ix.append(min(opts,key=lambda z:(abs(int(ts[z])-int(t)),z)))
  nearest_t=[int(ts[j]) for j in ix];nearest_tok=[tok[j] for j in ix]
  # Validation rules explicitly use index-step around matched anchor; independently reconstruct that rule.
  if w['role']=='validation':
   j=tok.index(w['anchor_token']);vi=list(range(j-40,j+61,2));rule_t=[int(ts[z]) for z in vi];rule_tok=[tok[z] for z in vi]
  else:rule_t,rule_tok=nearest_t,nearest_tok
  sc=NuPlanScenario(data_root=str(RAW),log_file_load_path=str(RAW/w['db']),initial_lidar_token=w['initial_token'],initial_lidar_timestamp=w['initial_timestamp_us'],scenario_type='unknown',map_root=str(P/'raw/maps'),map_version='nuplan-maps-v1.0',map_name=w['map_name'],scenario_extraction_info=ScenarioExtractionInfo('unknown',5.1,0.,.5),ego_vehicle_parameters=get_pacifica_parameters())
  acttok=list(sc._lidarpc_tokens)[:51];actts=[int(sc.get_time_point(j).time_us) for j in range(51)]
  ok=(acttok==rule_tok==w['expected_tokens'] and actts==rule_t==w['expected_timestamps_us'] and acttok[20]==w['anchor_token'] and acttok[0]==w['sn_id'])
  row=dict(anchor_token=w['anchor_token'],db=w['db'],role=w['role'],vehicle_day=w['vehicle_day'],frames=51,all_equal=ok,nearest_rule_equal=acttok==nearest_tok,largest_target_delta_us=max(abs(a-int(b)) for a,b in zip(actts,targets)),scene_id_equal=acttok[0]==w['sn_id'])
  out.append(row)
  if not ok:failures.append(dict(window=w,actual_tokens=acttok,actual_timestamps=actts,independent_tokens=rule_tok));break
  if i%25==0:print('TIME',i+1,len(rows),flush=True);save('logs/TIME_PROGRESS.json',dict(done=i+1,total=len(rows)))
 csvout('item3/time_detail.csv',out);save('item3/summary.json',dict(planned=len(rows),checked=len(out),failures=failures,passed=not failures and len(rows)==len(out)))
 # Failure cause investigation via DB timestamps only.
 bad=[r for r in csv.DictReader((N/'item1/candidate_ledger.csv').open()) if r['reason']];cand={w['anchor_token']:w for w in load(P/'manifests/TRAIN_CANDIDATES.json')['windows']};why=[]
 for f in bad:
  w=cand[f['anchor_token']];c=dbconn(w['db']);rr=c.execute("SELECT lp.token,lp.timestamp FROM lidar_pc lp JOIN lidar l ON l.token=lp.lidar_token WHERE l.channel='MergedPointCloud' AND lp.timestamp BETWEEN ? AND ? ORDER BY lp.timestamp",(w['initial_timestamp_us']-100000,w['expected_timestamps_us'][-1]+100000)).fetchall();c.close();tt=[int(x[1]) for x in rr];gaps=[dict(before=tt[j],after=tt[j+1],gap_us=tt[j+1]-tt[j]) for j in range(len(tt)-1) if tt[j+1]-tt[j]>75000];why.append(dict(anchor_token=w['anchor_token'],vehicle_day=w['vehicle_day'],db=w['db'],reason=f['reason'],gaps=gaps))
 save('item1/failure_timestamp_causes.json',why);print('TIME_DONE',len(out),len(failures),flush=True)
def phase_targets():
 from omegaconf import OmegaConf
 m=types.ModuleType('unitraj.datasets');m.__path__=[str(R/'UniTraj/unitraj/datasets')];sys.modules['unitraj.datasets']=m
 from unitraj.datasets.autobot_dataset import AutoBotDataset
 from unitraj.datasets.common_utils import generate_mask
 cfg=OmegaConf.load(P/'source/config_used.yaml');cfg.only_train_on_ego=False;cfg.object_type=['VEHICLE']
 class Mem(AutoBotDataset):
  def __init__(self):self.is_validation=True;self.config=cfg;self.starting_frame=0
 ds=Mem();rows=load(N/'item7/FINAL_WINDOWS.json')['windows'];out=[]
 for i,w in enumerate(x for x in rows if x['role']=='train'):
  sd=pickle.loads((P/'sn/train'/unit(w['vehicle_day'])/w['export_file']).read_bytes())
  # Target selection reads summaries and validity only. Mirror their preprocessing,
  # then call the ORIGINAL trajectory_filter, without building unused map tensors.
  ids=list(sd['tracks']);summary=sd['metadata']['object_summary'];assert ids==list(summary)
  tr=np.zeros((len(ids),51,10),dtype=np.float32);freq=generate_mask(20,51,cfg['trajectory_sample_interval'])
  for j,k in enumerate(ids):
   valid=np.asarray(sd['tracks'][k]['state']['valid']).reshape(-1)
   if len(valid)<51:valid=np.pad(valid,(51-len(valid),0))
   tr[j,:,-1]=valid[:51]*freq
  filtered=ds.trajectory_filter(dict(track_infos=dict(trajs=tr),current_time_index=20,object_summary=summary))
  targets=[k for k,v in filtered.items() if v['object_type']=='VEHICLE']
  out.append(dict(anchor_token=w['anchor_token'],vehicle_day=w['vehicle_day'],city=w['city'],targets=len(targets)))
  if i%100==0:save('logs/TARGET_PROGRESS.json',dict(done=i+1,total=sum(w['role']=='train' for w in rows)));print('TARGET',i+1,flush=True)
 csvout('item6/target_counts.csv',out);dd=collections.defaultdict(list)
 for x in out:dd[(x['city'],x['vehicle_day'])].append(x['targets'])
 ag=[dict(city=k[0],vehicle_day=k[1],anchors=len(v),targets=sum(v),mean_targets=float(np.mean(v)),max_targets=max(v)) for k,v in dd.items()]
 csvout('item6/day_targets.csv',ag)
 measure=load(N/'source/item3_5_revised_config_measurement.json')['samples'];bytes_=np.mean([x['bytes_per_target'] for x in measure]);rate=np.mean([x['seconds_per_target'] for x in measure]);n=sum(x['targets'] for x in out)
 save('item6/summary.json',dict(note='读取 mini 训练标签的容量统计; reconstructs native validity preprocessing and calls original trajectory_filter; array bytes are NOT serialized on-disk cache bytes',anchors=len(out),targets=n,array_payload_bytes_estimate=float(n*bytes_),cpu_seconds_estimate=float(n*rate),extrapolation_samples=len(measure)))
 print('TARGET_DONE',len(out),n,flush=True)
def phase_capacity():
 files=[f for f in FILES if f['kind']=='mini_db'];split=list(csv.DictReader((P/'source/frozen_lists/mini_split.csv').open()));roles={g:r['role'] for r in split for g in r['recording_names'].split(';')};by=collections.defaultdict(list)
 for f in files:
  c=dbconn(Path(f['relative_path']).name);rr=c.execute("SELECT lp.token,lp.timestamp,ep.token IS NOT NULL FROM lidar_pc lp JOIN lidar l ON l.token=lp.lidar_token LEFT JOIN ego_pose ep ON ep.token=lp.ego_pose_token WHERE l.channel='MergedPointCloud' ORDER BY lp.timestamp").fetchall();c.close()
  by[f['recording']].append(dict(name=Path(f['relative_path']).name,ts=np.array([r[1] for r in rr],np.int64),tok=[bytes(r[0]).hex() for r in rr],pose=np.array([bool(r[2]) for r in rr])))
 expected_train=load(P/'manifests/TRAIN_CANDIDATES.json')['windows'];expected_val=load(P/'manifests/VALIDATION_WINDOWS.json')['windows'];out=[];tkeys=set();vkeys=set()
 for rec,ss in by.items():
  start=min(int(s['ts'][0]) for s in ss)+2000000;end=max(int(s['ts'][-1]) for s in ss);grid=np.arange(start,end+1,2000000,dtype=np.int64);seen=set();vv=[];n=0
  for s in sorted(ss,key=lambda x:x['ts'][0]):
   ts=s['ts'];T=grid[:,None]+np.arange(-20,31,dtype=np.int64)[None,:]*100000;j=np.searchsorted(ts,T);lo=np.clip(j-1,0,len(ts)-1);hi=np.clip(j,0,len(ts)-1);dl=np.abs(T-ts[lo]);dh=np.abs(T-ts[hi]);ix=np.where(dl<=dh,lo,hi);ok=(np.minimum(dl,dh)<=30000).all(1)&s['pose'][ix].all(1)
   for k in np.flatnonzero(ok):
    if int(grid[k]) in seen:continue
    seen.add(int(grid[k]));n+=1
    if roles[rec]=='train':tkeys.add((rec,s['tok'][ix[k,20]],int(grid[k])))
   if roles[rec]=='validation':
    for target in range(int(ts[0])+2000000,int(ts[-1])-3000000+1,15000000):
     j=int(np.searchsorted(ts,target));opts=[z for z in (j-1,j) if 0<=z<len(ts)];ii=min(opts,key=lambda z:(abs(int(ts[z])-target),z))
     if abs(int(ts[ii])-target)>75000 or ii<40 or ii+60>=len(ts):continue
     ix=np.arange(ii-40,ii+61,2)
     if not s['pose'][ix].all() or np.any(np.diff(ts[ii-40:ii+61])>100000):continue
     vv.append((s['tok'][ii],int(ts[ii])))
  if roles[rec]=='validation':
   vv=list(dict(vv).items());vv=sorted(vv,key=lambda x:hashlib.sha256(('power-capacity-v1-20261012|'+rec+'|'+x[0]).encode()).hexdigest())[:20]
   vkeys.update((rec,x[0]) for x in vv)
  out.append(dict(recording=rec,role=roles[rec],capacity_2s=n,validation_windows=len(vv) if roles[rec]=='validation' else 0))
  print('CAPACITY',rec,n,flush=True)
 a={(x['recording'],x['anchor_token'],x['grid_timestamp_us']) for x in expected_train};b={(x['recording'],x['anchor_token']) for x in expected_val};csvout('item5/independent_capacity.csv',out)
 save('item5/capacity_summary.json',dict(db_files=len(files),recordings=len(by),all_2s=sum(x['capacity_2s'] for x in out),train_candidates=len(tkeys),validation_windows=len(vkeys),train_keys_equal=tkeys==a,validation_keys_equal=vkeys==b,train_missing=sorted(a-tkeys),train_extra=sorted(tkeys-a),validation_missing=sorted(b-vkeys),validation_extra=sorted(vkeys-b)))
 assert tkeys==a and vkeys==b
if __name__=='__main__':
 phase=sys.argv[1]
 try:{'scan':phase_scan,'time':phase_time,'targets':phase_targets,'capacity':phase_capacity}[phase]()
 except Exception as e:save('logs/'+phase+'_ERROR.json',dict(error=str(e),traceback=traceback.format_exc()));raise
