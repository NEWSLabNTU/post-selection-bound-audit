"""Frozen read-only metadata audit: no weights, gains, predictions or conversion."""
import os,sys,json,hashlib,csv,sqlite3,runpy,shutil,socket,ast,bisect
sys.dont_write_bytecode=True;os.environ['CUDA_VISIBLE_DEVICES']='';os.environ['OMP_NUM_THREADS']='2'
from pathlib import Path
from collections import defaultdict
B=Path('/root/autodl-tmp');O=B/'time_source_audit_v1';READ=[]
def read(p):
 p=Path(p);assert p.name not in ['gains.npz','complete.json','RESULTS.json']
 b=p.read_bytes();READ.append(dict(path=str(p),sha256=hashlib.sha256(b).hexdigest(),purpose='metadata/source'));return b
def J(p):return json.loads(read(p))
def save(n,v):(O/n).write_text(json.dumps(v,ensure_ascii=False,indent=2,allow_nan=False))
def csvsave(n,rows):
 if not rows:return
 with (O/n).open('w',newline='') as f:
  w=csv.DictWriter(f,fieldnames=list(rows[0]));w.writeheader();w.writerows(rows)
def day(s):return s[:10]+'|'+s.split('_veh-')[1]
def catalog():
 root=O/'inputs/recount_workspace';p=root/'outputs/data_source_planning_v1';p.mkdir(parents=True,exist_ok=True)
 for src in (O/'inputs/catalog_full').glob('*.json'):
  if src.name!='SUMMARY.json':(p/src.name).write_bytes(read(src))
 e=root/'outputs/data_expansion_audit_v1';(e/'archive_catalogs').mkdir(parents=True,exist_ok=True)
 for n in ['NEW_DATA_PARTITION.json','range_archive.py']:(e/n).write_bytes(read(B/'data_expansion_audit_v1'/n))
 for n in ['boston','pittsburgh','singapore','vegas_1']:(e/'archive_catalogs'/f'{n}.json').write_bytes(read(B/'data_expansion_audit_v1/archive_catalogs'/f'{n}.json'))
 m=root/'outputs/local_source_scope_audit_v3';m.mkdir(parents=True,exist_ok=True);(m/'OFFICIAL_MINI_CATALOG.json').write_bytes(read(B/'local_source_scope_audit_v3/OFFICIAL_MINI_CATALOG.json'))
 script=O/'inputs/catalog_full/original_count_script.py';read(script)
 previous=os.getcwd();oldconnect=socket.socket.connect
 def no_net(*args,**kwargs):raise RuntimeError('Network forbidden during metadata recount')
 socket.socket.connect=no_net
 try:
  os.chdir(root)
  from contextlib import redirect_stdout
  with (O/'original_count_stdout.log').open('w') as log,redirect_stdout(log):runpy.run_path(str(script),run_name='__main__')
 finally:os.chdir(previous);socket.socket.connect=oldconnect
 new=J(p/'SUMMARY.json');old=J(O/'inputs/catalog_full/SUMMARY.json')
 assert new==old,'Full source recount differs from original SUMMARY'
 sub=[new['stats']['train_'+n] for n in ['boston','pittsburgh','singapore','vegas_1']]
 assert sum(x['remaining_recordings'] for x in sub)==480 and sum(x['remaining_vehicle_days'] for x in sub)==103
 save('CATALOG_RECOUNT.json',dict(exact_original_script_used=True,original_script_sha256=hashlib.sha256(script.read_bytes()).hexdigest(),all_summary_fields_identical=True,unique_recordings=new['unique_recordings'],remaining_recordings=new['remaining_recordings'],remaining_vehicle_days=new['remaining_vehicle_days'],four_archive_recordings=480,four_archive_vehicle_days=103,raw_DB_access=False,network=False,stats=new['stats']))
 print('CATALOG_PASS',new['remaining_recordings'],new['remaining_vehicle_days'],flush=True)
def timestamps():
 plan=J(B/'data_size_learning_curve_v1/plan.json');part=J(B/'data_expansion_audit_v1/NEW_DATA_PARTITION.json')
 allowed=set(plan['groups']);sealed=set(part['sealed_confirmation_groups']);assert len(allowed)==80 and len(sealed)==20 and not allowed&sealed
 selected=[]
 for city in sorted({q['city'] for q in plan['queue']}):
  selected.append(sorted((q for q in plan['queue'] if q['city']==city),key=lambda q:(q['group'],q['timestamp_us']))[0])
 selected.append(next(q for q in sorted(plan['queue'],key=lambda q:(q['group'],q['timestamp_us'])) if q['scene_id'] not in {x['scene_id'] for x in selected}))
 assert len(selected)==5
 save('TIMESTAMP_SAMPLE_PLAN.json',dict(rule='first recording then first timestamp per city; fifth first unused sorted anchor; no outcomes',windows=[{k:q[k] for k in ['scene_id','group','city','timestamp_us','file']} for q in selected]))
 sys.path.insert(0,str(B/'confirmation_assets_v1/nuplan-devkit'))
 from nuplan.planning.scenario_builder.nuplan_db.nuplan_scenario import NuPlanScenario
 from nuplan.planning.scenario_builder.scenario_utils import sample_indices_with_time_horizon
 from nuplan.common.actor_state.vehicle_parameters import get_pacifica_parameters
 from nuplan.database.nuplan_db.lidar_pc import LidarPc
 # Existing extraction's null-safe lidar metadata adapter, no position or ego-state access.
 fields=['token','next_token','prev_token','ego_pose_token','lidar_token','scene_token']
 def nullsafe(cls,row):
  keys=set(row.keys());d={f:(row[f].hex() if f in keys and row[f] is not None else None) for f in fields};d.update({f:row[f] if f in keys else None for f in ['filename','timestamp']});return cls(**d)
 LidarPc.from_db_row=classmethod(nullsafe)
 rows=[];sdkfiles=set()
 import nuplan.planning.scenario_builder.scenario_utils as su
 import nuplan.planning.scenario_builder.nuplan_db.nuplan_scenario as ns
 import nuplan.database.nuplan_db.nuplan_scenario_queries as nq
 for module in [su,ns,nq]:sdkfiles.add(module.__file__);read(module.__file__)
 for q in selected:
  assert q['group'] in allowed and q['group'] not in sealed and Path(q['file']).parent.name=='ordinary_development'
  con=sqlite3.connect(Path(q['file']).resolve().as_uri()+'?mode=ro',uri=True)
  try:
   mapname=con.execute('SELECT map_version FROM log').fetchone()[0]
   # Only sensor metadata columns are queried in this step.
   indexrows=con.execute("SELECT lower(hex(lp.token)),lp.timestamp FROM lidar_pc lp JOIN lidar l ON l.token=lp.lidar_token WHERE l.channel='MergedPointCloud' ORDER BY lp.timestamp").fetchall()
  finally:con.close()
  s=NuPlanScenario(data_root=str(Path(q['file']).parent),log_file_load_path=q['file'],initial_lidar_token=q['scene_id'].split('__')[0],initial_lidar_timestamp=q['timestamp_us'],scenario_type='unknown',map_root='/root/autodl-tmp/confirmation_assets_v1/maps',map_version='nuplan-maps-v1.0',map_name=mapname,scenario_extraction_info=None,ego_vehicle_parameters=get_pacifica_parameters())
  a=int(s.get_time_point(0).time_us);past=[int(x.time_us) for x in s.get_past_timestamps(0,2.,20)];future=[int(x.time_us) for x in s.get_future_timestamps(0,3.,30)]
  assert len(past)==20 and len(future)==30 and a==q['timestamp_us']
  idx={t:i for i,(_,t) in enumerate(indexrows)}
  rows.append(dict(scene_id=q['scene_id'],recording=q['group'],city=q['city'],anchor_us=a,history_timestamps_us=past,history_offsets_s=[(t-a)/1e6 for t in past],history_row_offsets=[idx[t]-idx[a] for t in past],future_timestamps_us=future,future_offsets_s=[(t-a)/1e6 for t in future],future_row_offsets=[idx[t]-idx[a] for t in future],present_us=a,normalization_pose_us=a,history_latest_us=past[-1],future_first_us=future[0],pointwise_time_nonoverlap=past[-1]<a<future[0],raw_position_values_read=False))
  READ.append(dict(path=q['file'],sha256='NOT_REHASHED: raw DB accessed by timestamp-only SQL; see existing staging receipt',purpose='5-window timestamp metadata'))
 save('TIMESTAMPS.json',dict(samples=rows,sample_indices_history=sample_indices_with_time_horizon(20,2.,.05),sample_indices_future=sample_indices_with_time_horizon(30,3.,.05),active_sdk_files=sorted(sdkfiles),model_import=False,positions_read=False))
 print('TIME_PASS',[(r['history_offsets_s'][-1],r['future_offsets_s'][0]) for r in rows],flush=True)
def training():
 sf=J(B/'data_expansion_audit_v1/source_history/SF_data_manifest.json');wf=J(O/'inputs/WF_CACHE_TOKEN_PROJECTION.json')
 roles=sf['parent_roles'];st=set(roles['train']);sv=set(roles['dev']);sday={day(p) for p in st}&{day(p) for p in sv}
 out=dict(SF=dict(checkpoint_sha256='a5948d2b1c11780526e58a3696975779016c2ca33b4ed93bedf50b71f14ff4c9',train_recordings=len(st),validation_recordings=len(sv),train_samples=sf.get('counts',{}).get('train'),validation_samples=sf.get('counts',{}).get('dev'),recording_overlap=sorted(st&sv),vehicle_day_overlap=sorted(sday),parent_roles=roles,selection='fixed final_epoch_070; dev monitored but not selected',source='bound controlled training manifest; not historical original SF training'))
 groups={};tokens={}
 for mode in ['train','val']:
  rr=[r for r in wf['records'] if r['mode']==mode];groups[mode]={g for r in rr for g in r['recordings']};tokens[mode]={r['token'] for r in rr}
 out['WF']=dict(train_samples=len([r for r in wf['records'] if r['mode']=='train']),validation_samples=len([r for r in wf['records'] if r['mode']=='val']),train_recordings=len(groups['train']),validation_recordings=len(groups['val']),recording_overlap=sorted(groups['train']&groups['val']),vehicle_day_overlap=sorted({day(p) for p in groups['train']}&{day(p) for p in groups['val']}),scenario_token_overlap=sorted(tokens['train']&tokens['val']),files=wf['files'],binding_to_historical_checkpoint='NOT_RECOVERED: overlap establishes recovered current cache properties, not exact historical last.ckpt sample binding',selection='training code saves best val_loss and last; evaluated asset is last.ckpt')
 save('TRAINING_SPLITS.json',out);print('TRAINING_PASS','SF',len(st&sv),len(sday),'WF',len(out['WF']['recording_overlap']),len(out['WF']['scenario_token_overlap']),flush=True)
def import_graph():
 root=B/'autobot_readonly_v1/repos/UniTraj/unitraj';entries={}
 for rel in ['models/__init__.py','models/mtr/MTR.py','models/mtr/encoder.py','models/mtr/decoder.py','models/mtr/ops/knn/knn_utils.py','models/mtr/ops/attention/attention_utils.py','models/autobot/autobot.py']:
  p=root/rel
  if not p.is_file():continue
  source=read(p).decode();tree=ast.parse(source);imports=[]
  for node in ast.walk(tree):
   if isinstance(node,(ast.Import,ast.ImportFrom)):
    imports.append(dict(line=node.lineno,module=node.module if isinstance(node,ast.ImportFrom) else ','.join(n.name for n in node.names),symbols=[n.name for n in node.names]))
  entries[rel]=imports
 save('IMPORT_GRAPH.json',dict(source_only=True,models_package_imports_MTR=any(x['module']=='unitraj.models.mtr.MTR' for x in entries['models/__init__.py']),files=entries,package_import_or_CUDA_extension_execution=False))
 print('IMPORT_GRAPH_PASS',flush=True)
def counts():
 import numpy as np,math
 from pyquaternion import Quaternion
 from nuplan.common.actor_state.vehicle_parameters import get_pacifica_parameters
 plan=J(B/'data_size_learning_curve_v1/plan.json');part=J(B/'data_expansion_audit_v1/NEW_DATA_PARTITION.json');allowed=set(plan['groups']);sealed=set(part['sealed_confirmation_groups']);byfile=defaultdict(list)
 for q in plan['queue']:
  assert q['group'] in allowed and q['group'] not in sealed and Path(q['file']).parent.name=='ordinary_development';byfile[q['file']].append(q)
 result=[];types={'vehicle','pedestrian','bicycle','traffic_cone','barrier'}
 for fi,(filename,queue) in enumerate(sorted(byfile.items())):
  con=sqlite3.connect(Path(filename).resolve().as_uri()+'?mode=ro',uri=True)
  try:
   frames=con.execute("SELECT lower(hex(lp.token)),lp.timestamp FROM lidar_pc lp JOIN lidar l ON l.token=lp.lidar_token WHERE l.channel='MergedPointCloud' ORDER BY lp.timestamp").fetchall();pos={t:i for i,(_,t) in enumerate(frames)}
   for q in queue:
    for shift in [0,-100000]:
     wanted=q['timestamp_us']+shift;times=[t for _,t in frames];i=bisect.bisect_left(times,wanted);i=min(range(max(0,i-1),min(len(times),i+2)),key=lambda j:abs(times[j]-wanted));err=times[i]-wanted
     inds=list(range(i-40,i+1,2));valid=[j for j in inds if j>=0];complete=len(valid)==21 and abs(err)<=30000
     fs=[frames[j][0] for j in valid];params=[bytes.fromhex(t) for t in fs]
     sql="SELECT lower(hex(lb.lidar_pc_token)),lower(hex(tr.token)),ca.name,lb.x,lb.y FROM lidar_box lb JOIN track tr ON tr.token=lb.track_token JOIN category ca ON ca.token=tr.category_token WHERE lb.lidar_pc_token IN ("+','.join('?'*len(params))+')'
     objects=con.execute(sql,params).fetchall();track={};current={};ct=frames[i][0]
     for token,tid,cat,x,y in objects:
      if cat not in types:continue
      row=track.setdefault(tid,dict(type=cat,n=0));row['n']+=1
      if token==ct:current[tid]=(x,y)
     # Metadata-only ego center query is required for native current-distance sorting.
     ep=con.execute('SELECT ep.x,ep.y,ep.qw,ep.qx,ep.qy,ep.qz FROM ego_pose ep JOIN lidar_pc lp ON lp.ego_pose_token=ep.token WHERE lp.token=?',(bytes.fromhex(ct),)).fetchone()
     heading=Quaternion(ep[2:]).yaw_pitch_roll[0];off=get_pacifica_parameters().rear_axle_to_center
     center=(ep[0]+off*math.cos(heading),ep[1]+off*math.sin(heading))
     dist={tid:float(np.linalg.norm(np.asarray([current[tid][0]-center[0],current[tid][1]-center[1]],np.float32))) if tid in current else 1e10 for tid in track}
     tids=sorted(track);order=np.argsort(np.asarray([0.]+[dist[t] for t in tids]))[:15];ordered=[tids[j-1] for j in order if j>0]
     cutoff=sorted(dist.values())[min(14,len(dist))-1] if dist else None
     tied=[t for t in tids if dist[t]==cutoff] if cutoff is not None else []
     strict=[t for t in tids if dist[t]<cutoff] if cutoff is not None else []
     take=min(14,len(dist))-len(strict)
     def bounds(predicate):
      base=sum(predicate(t) for t in strict);yes=sum(predicate(t) for t in tied);no=len(tied)-yes
      return base+max(0,take-no),base+min(take,yes)
     sl,su=bounds(lambda t:track[t]['type'] in ['traffic_cone','barrier']);hl,hu=bounds(lambda t:track[t]['n']<2)
     static=sum(track[t]['type'] in ['traffic_cone','barrier'] for t in ordered);short=sum(track[t]['n']<2 for t in ordered)
     result.append(dict(scene_id=q['scene_id'],recording=q['group'],city=q['city'],current_offset_s=shift/1e6,current_timestamp_us=times[i],current_grid_error_us=err,history_complete=complete,history_frames=len(valid),candidate_non_ego=len(track),selected_non_ego=len(ordered),selected_static=static,selected_history_lt2=short,has_static=bool(static),has_history_lt2=bool(short),static_count_lower=sl,static_count_upper=su,short_count_lower=hl,short_count_upper=hu,cutoff_tie_size=len(tied),tie_affects_membership=len(tied)>take,tie_order='NumPy argsort on canonical token order; native set enumeration unverified; tie bounds supplied'))
  finally:con.close()
  READ.append(dict(path=filename,sha256='NOT_REHASHED: position/type/history-validity queries only',purpose='native-rule candidate counting, no model'))
  if fi%10==0:print('COUNT_PROGRESS',fi+1,len(byfile),flush=True)
 csvsave('CANDIDATE_WINDOWS.csv',result)
 summary=[]
 for shift in [0.,-.1]:
  rr=[r for r in result if r['current_offset_s']==shift];ok=[r for r in rr if r['history_complete']];gr=defaultdict(list)
  for r in ok:gr[r['recording']].append(r)
  summary.append(dict(current_offset_s=shift,total_windows=len(rr),history_complete_windows=len(ok),incomplete_windows=len(rr)-len(ok),window_static_rate=sum(r['has_static'] for r in ok)/len(ok),window_history_lt2_rate=sum(r['has_history_lt2'] for r in ok)/len(ok),window_static_rate_lower=sum(r['static_count_lower']>0 for r in ok)/len(ok),window_static_rate_upper=sum(r['static_count_upper']>0 for r in ok)/len(ok),window_short_rate_lower=sum(r['short_count_lower']>0 for r in ok)/len(ok),window_short_rate_upper=sum(r['short_count_upper']>0 for r in ok)/len(ok),cutoff_tie_windows=sum(r['tie_affects_membership'] for r in ok),recording_equal_static_rate=sum(sum(r['has_static'] for r in v)/len(v) for v in gr.values())/len(gr),recording_equal_history_lt2_rate=sum(sum(r['has_history_lt2'] for r in v)/len(v) for v in gr.values())/len(gr),recordings=len(gr),native_end_to_end_certified=False))
 save('CANDIDATE_COUNTS.json',dict(summaries=summary,rule='21 history frames at source 20Hz row stride2; current distance, ego center; target slot +14 non-ego; five converted classes',limitation='ScenarioNet order tie parity and raw SDK-object conversion are not executed; counts are source-rule reconstruction'))
 print('COUNT_COMPLETE',len(result),flush=True)
def main():
 catalog();timestamps();training();import_graph();counts();csvsave('FILES_READ.csv',READ)
 save('AUDIT_STATUS.json',dict(metadata_tasks_completed=True,sealed_DB_access=False,gains_or_predictions_read=False,backbone_forward=False,training=False,conversion=False,GPU=False,quality_pool_allocated=False))
if __name__=='__main__':main()
