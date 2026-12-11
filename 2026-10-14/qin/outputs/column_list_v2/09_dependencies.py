import os,sys,pathlib,json,hashlib,csv,io,sqlite3,numpy as np
from collections import defaultdict,Counter
base=pathlib.Path('/root/autodl-tmp');out=base/'column_list_v2';src=base/'data_size_learning_curve_v1'
snap=json.loads((out/'snapshots_before.json').read_text());manifest=json.loads((out/'source_manifest.json').read_text())
def snapshot(d,whitelist=None):
 if str(d) in snap:return
 items=[]
 for p in sorted(d.iterdir()) if whitelist is None else sorted(whitelist):
  s=p.lstat();items.append(dict(name=p.name,directory=p.is_dir(),size=s.st_size,mtime_ns=s.st_mtime_ns))
 snap[str(d)]=items
 if whitelist is not None:snapshot_scopes[str(d)]='whitelisted files only; no directory enumeration'
snapshot_scopes={}
def sha(p):
 h=hashlib.sha256()
 with p.open('rb') as f:
  for chunk in iter(lambda:f.read(1024*1024),b''):h.update(chunk)
 return h.hexdigest()
def record(p,fields):manifest.append(dict(path=str(p),sha256=sha(p),fields_accessed=fields))
def save():
 (out/'source_manifest.json').write_text(json.dumps(manifest,indent=1))
 (out/'snapshots_before.json').write_text(json.dumps(snap,indent=1))
 (out/'snapshot_scopes.json').write_text(json.dumps(snapshot_scopes,indent=1))
def csvout(name,rows):
 if not rows:return
 with (out/name).open('w',newline='') as f:
  w=csv.DictWriter(f,fieldnames=list(rows[0]));w.writeheader();w.writerows(rows)
class Stop(Exception):pass
def require(ok,message):
 if not ok:raise Stop(message)
W=json.loads((out/'window_classification.json').read_text());plan=json.loads((src/'plan.json').read_text());D={};time_cache={};window_tokens={};checks=[]
counts=json.loads((base/'composition_meta_v1/out/counts.json').read_text())
oldrecs=list(csv.DictReader((base/'composition_meta_v1/out/recordings.csv').open()))
oldmeta={r['recording']:r for r in csv.DictReader((base/'composition_meta_v1/out/db_metadata.csv').open())}
db_paths=sorted({pathlib.Path(q['file']) for q in plan['queue']})
require(all(p.parent.name=='ordinary_development' for p in db_paths),'non-development DB path in queue')
snapshot(db_paths[0].parent,db_paths)
F=dict(status='running',models={},time_check={},method='same composition metadata SQL; tokens from all plan.queue pools; complete.json only tokens; time SQL projected to identifiers/timestamps only')
try:
 for rec in sorted(set(q['group'] for q in plan['queue'])):
  paths={q['file'] for q in plan['queue'] if q['group']==rec};require(len(paths)==1,'ambiguous DB shards '+rec)
  p=pathlib.Path(paths.pop());record(p,['log.location','log.logfile','log.vehicle_name','log.map_version','lidar.token','lidar.channel','lidar_pc.token','lidar_pc.timestamp','lidar_pc.ego_pose_token','ego_pose.token'])
  con=sqlite3.connect(p.as_uri()+'?mode=ro&immutable=1',uri=True)
  try:
   logs=con.execute('SELECT location, logfile, vehicle_name, map_version FROM log').fetchall();require(len(logs)==1,'ambiguous log '+rec)
   lo,hi,n=con.execute("SELECT MIN(lp.timestamp), MAX(lp.timestamp), COUNT(*) FROM lidar_pc lp JOIN lidar l ON l.token=lp.lidar_token WHERE l.channel='MergedPointCloud'").fetchone()
   channels=con.execute("SELECT token FROM lidar WHERE channel='MergedPointCloud'").fetchall();require(len(channels)==1,'ambiguous merged channel '+rec)
   tsrows=con.execute('SELECT lp.token,lp.timestamp,ep.token FROM lidar_pc lp LEFT JOIN ego_pose ep ON ep.token=lp.ego_pose_token WHERE lp.lidar_token=? ORDER BY lp.timestamp ASC',(channels[0][0],)).fetchall()
  finally:con.close()
  require(logs[0][0] in ['las_vegas','us-ma-boston','us-pa-pittsburgh-hazelwood','sg-one-north'],'unknown city '+rec)
  require(logs[0][1]==p.stem and p.stem.startswith(rec+'_'),'log name mismatch '+rec)
  d=dict(recording=rec,vehicle_day=rec[:10]+'|'+rec.split('_veh-')[1],date=rec[:10],location=logs[0][0],city=logs[0][0],logfile=logs[0][1],vehicle_name=logs[0][2],map_version=logs[0][3],start_us=lo,end_us=hi,lidar_frames=n,db=str(p),metadata_source='composition_meta_v1/code/meta_count.py:50-61 SQL')
  if rec in oldmeta:
   require(all(str(d[k])==oldmeta[rec][k] for k in ['vehicle_day','location','city','start_us','end_us','logfile','vehicle_name','map_version','db']),'existing metadata differs '+rec)
  D[rec]=d;time_cache[rec]=tsrows
 print('METADATA_COMPLETE',len(D),flush=True);save()
 # Count only type/validity and identifiers across all whitelist windows.
 donor={};tok_by_rec={};only_non_target={}
 for name in ['SF','WF']:
  tok=defaultdict(set);tally={};unique={};conflicts=defaultdict(set);badmissing=0;typechanges=0
  cities=sorted({d['city'] for d in D.values()});types=['vehicle','pedestrian','bicycle'];cls_to_type={0:'pedestrian',1:'vehicle',2:'bicycle'}
  for part in ['target','non_target']:
   tally[part]={c:{t:0 for t in types} for c in cities};unique[part]={c:{t:set() for t in types} for c in cities}
  for number,w in enumerate(W[name],1):
   sid=w['scene_id'];d=src/'data'/name/sid;snapshot(d)
   p=d/'native.npz';record(p,['pool.type_columns_5_8','pool.all_ones_missing_frame_test'])
   with np.load(p,allow_pickle=False) as a:pool=a['pool']
   require(pool.shape==(w['N'],20,9),'pool shape '+name+' '+sid)
   cp=d/'complete.json';raw=cp.read_bytes();obj=json.loads(raw);tokens=obj['tokens'];del obj
   record(cp,['tokens'])
   require(len(tokens)==w['N'] and len(set(tokens))==len(tokens),'token alignment '+name+' '+sid)
   if name=='SF':
    pd=d/'pools';snapshot(pd);pp=pd/(sid+'.json');obj=json.loads(pp.read_text());pt=obj['agent_tokens'];del obj
    require(pt==tokens,'SF sidecar token mismatch '+sid);record(pp,['agent_tokens'])
   tok[w['recording']].update(tokens);window_tokens[(name,sid)]=tokens
   t=pool[:,:,5:8];valid=np.all((t==0)|(t==1),axis=2)&(t.sum(2)==1)
   bad=int((~valid&~np.all(pool==1,axis=2)).sum());badmissing+=bad;require(bad==0,'unknown invalid-frame representation '+name+' '+sid)
   require(valid.any(1).all(),'agent has no valid frame '+sid)
   part='target' if w['target'] else 'non_target';city=D[w['recording']]['city']
   for i in range(len(tokens)):
    class_values=set(t[i,valid[i]].argmax(1).tolist());typechanges+=int(len(class_values)>1)
    require(len(class_values)==1,'agent changes type '+name+' '+sid)
    typ=cls_to_type[class_values.pop()]
    if valid[i].all():
     tally[part][city][typ]+=1;unique[part][city][typ].add((w['recording'],tokens[i]));conflicts[(w['recording'],tokens[i])].add(typ)
   if number%200==0:print('COUNT_PROGRESS',name,number,flush=True)
  uniq={part:{c:{t:len(unique[part][c][t]) for t in types} for c in cities} for part in unique}
  require(all(len(v)==1 for v in conflicts.values()),'conflicting donor track types '+name)
  require(tally['target']==counts['models'][name]['B']['donor_instances_by_city_type'],'target donor instances differ from composition '+name)
  require(uniq['target']==counts['models'][name]['B']['donor_unique_tracks_by_city_type'],'target donor unique differs from composition '+name)
  donor[name]=dict(instances=tally,unique_recording_plus_track=uniq,invalid_frames_not_all_ones=badmissing,agents_with_type_change=typechanges)
  tok_by_rec[name]=tok
  targets={w['recording'] for w in W[name] if w['target']};only_non_target[name]=sorted(set(D)-targets)
  # Recompute the fixed relations, including all records with only non-target windows.
  recs=sorted(D);edges=[];parent={r:r for r in recs}
  def root(x):
   while parent[x]!=x:parent[x]=parent[parent[x]];x=parent[x]
   return x
  for i,a in enumerate(recs):
   for b in recs[i+1:]:
    da,db=D[a],D[b];reasons=[]
    if da['vehicle_day']==db['vehicle_day']:reasons.append(('same_vehicle_day',da['vehicle_day']))
    shared=tok[a]&tok[b]
    if shared:reasons.append(('shared_track_identifier',str(len(shared))))
    if da['city']==db['city']:
     if da['start_us'] is not None and db['start_us'] is not None:
      if da['start_us']<=db['end_us'] and db['start_us']<=da['end_us']:reasons.append(('same_city_closed_interval_overlap',str(min(da['end_us'],db['end_us'])-max(da['start_us'],db['start_us']))))
     elif da['date']==db['date']:reasons.append(('missing_time_same_city_day',da['date']))
    for kind,detail in reasons:
     edges.append(dict(model=name,rec_a=a,rec_b=b,type=kind,detail=detail));parent[root(a)]=root(b)
  comps=defaultdict(list)
  for r in recs:comps[root(r)].append(r)
  groups=[];changes=[];mapping={}
  for comp in sorted(comps.values(),key=lambda x:x[0]):
   gid=hashlib.sha256('\n'.join(sorted(comp)).encode()).hexdigest();component_targets=sorted(set(comp)&targets)
   groupcities=sorted({D[r]['city'] for r in comp});require(len(groupcities)==1,'dependency group spans cities '+name)
   groups.append(dict(group_id=gid,city=groupcities[0],recordings=comp,target_recordings=component_targets,has_target=bool(component_targets),assignment='participates_in_split' if component_targets else 'D'))
   for r in comp:mapping[r]=gid
  for r in oldrecs:
   if r['model']==name and mapping[r['recording']]!=r['group_id']:changes.append(dict(recording=r['recording'],old_group_id=r['group_id'],new_group_id=mapping[r['recording']]))
  bycity={c:dict(groups_with_target=sum(g['city']==c and g['has_target'] for g in groups),groups_without_target_direct_D=sum(g['city']==c and not g['has_target'] for g in groups)) for c in cities}
  F['models'][name]=dict(windows=len(W[name]),target_windows=sum(w['target'] for w in W[name]),non_target_windows=sum(not w['target'] for w in W[name]),recordings=len(recs),target_recordings=len(targets),only_non_target_recordings=only_non_target[name],groups=len(groups),edges_by_type=dict(Counter(e['type'] for e in edges)),edges=edges,groups_by_city=bycity,components=groups,changes_vs_composition=changes,donors=donor[name],metadata_complete=True)
  print('GROUPS_COMPLETE',name,json.dumps(dict(groups=len(groups),edges=len(edges),changes=len(changes),by_city=bycity)),flush=True);save()
 # Exact 20 / 30 row-offset sampling with actual timestamps; never read future coordinates.
 # nuplan sample_indices_with_time_horizon: (2,4,...40), (2,4,...60) at 0.05s DB interval.
 histidx=list(range(2,41,2));futureidx=list(range(2,61,2));require(len(histidx)==20 and len(futureidx)==30,'sample index contract')
 timestamps_output=[]
 for q in plan['queue']:
  rec=q['group'];rows=time_cache[rec];times=[r[1] for r in rows];require(len(times)==len(set(times)),'duplicate timestamps make native row sorting ambiguous '+rec)
  anchor=q['scene_id'].split('__')[0];found=[i for i,r in enumerate(rows) if r[0].hex()==anchor];require(len(found)==1,'anchor absent or ambiguous '+q['scene_id'])
  ix=found[0];require(times[ix]==q['timestamp_us'],'anchor timestamp differs '+q['scene_id'])
  hp=sorted([ix-j for j in histidx if ix-j>=0]);fp=[ix+j for j in futureidx if ix+j<len(rows)]
  require(len(hp)==20 and len(fp)==30,'missing history or evaluation timestamps '+q['scene_id'])
  require(all(rows[j][2] is not None for j in hp+fp),'missing ego pose identifier for sampled timestamp '+q['scene_id'])
  ht=[times[j] for j in hp];ft=[times[j] for j in fp];lo,hi=D[rec]['start_us'],D[rec]['end_us']
  within=lo is not None and hi is not None and all(lo<=t<=hi for t in ht+ft)
  r=dict(scene_id=q['scene_id'],recording=rec,anchor_us=times[ix],history_count=len(ht),evaluation_count=len(ft),history_start_us=min(ht),history_end_us=max(ht),evaluation_start_us=min(ft),evaluation_end_us=max(ft),db_start_us=lo,db_end_us=hi,all_timestamps_in_shard_span=within)
  checks.append(r);require(within,'out-of-span timestamp '+q['scene_id']+' '+rec)
  timestamps_output.append(dict(scene_id=q['scene_id'],recording=rec,history_us=ht,evaluation_us=ft))
  for name in ['SF','WF']:
   d=src/'data'/name/q['scene_id'];p=d/'native.npz'
   with np.load(p,allow_pickle=False) as a:
    if 'history_times' in a.files:
     cached=a['history_times'];expect=np.asarray([(t-times[ix])/1e6 for t in ht],dtype=np.float32)
     require(np.array_equal(cached,expect),'cached history timestamps differ from actual sampling '+name+' '+q['scene_id'])
  if len(checks)%200==0:print('TIME_PROGRESS',len(checks),flush=True)
 F['time_check']=dict(status='complete',windows_per_model=len(checks),history_frames=20,evaluation_frames=30,history_horizon_s=2,evaluation_horizon_s=3,all_within_span=True,missing_frames=0,offsets_history=histidx,offsets_evaluation=futureidx,cached_history_times_verified=True,selection_code='nuplan_scenario.py:311-343,429-447; nuplan_scenario_queries.py:403-447,494-555; scenario_utils.py:4-31')
 (out/'all_window_timestamps.json').write_text(json.dumps(timestamps_output,separators=(',',':')))
 F['status']='complete'
except Stop as e:
 F['status']='stopped';F['stop_reason']=str(e);print('F_STOPPED',str(e),flush=True)
finally:
 csvout('extended_db_metadata.csv',list(D.values()));csvout('window_time_checks.csv',checks)
 (out/'dependencies.json').write_text(json.dumps(F,ensure_ascii=False,indent=1));save()
 # Correct an evidence field name: cached history_times are relative seconds, not absolute microseconds.
 evidence=json.loads((out/'sample_evidence.json').read_text())
 for r in evidence:
  if 'historical_timestamps_us' in r:r['history_relative_to_anchor_s']=r.pop('historical_timestamps_us')
 (out/'sample_evidence.json').write_text(json.dumps(evidence,ensure_ascii=False,indent=1))
print('F_FINAL_STATUS',F['status'],flush=True)
