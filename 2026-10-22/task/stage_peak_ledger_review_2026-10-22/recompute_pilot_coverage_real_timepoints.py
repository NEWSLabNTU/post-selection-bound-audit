"""Recompute timestamp-level pilot coverage using real NuPlanScenario.get_time_point(i)."""
import base64,csv,gzip,json,pathlib,shlex,subprocess,sys,zlib
here=pathlib.Path(__file__).parent
with gzip.open(here/'pilot_allowlist_134.csv.gz','rt',newline='',encoding='utf-8') as f: rows=list(csv.DictReader(f))
allow_json=json.dumps(rows,separators=(',',':'))
remote=r'''
import bisect,json,os,pathlib,sqlite3,time
import numpy as np
os.environ['NUPLAN_DATA_ROOT']='/mnt/disk1/thsxw/unitraj_av2_v1'
os.environ['NUPLAN_MAPS_ROOT']='/mnt/disk1/thsxw/unitraj_av2_v1/data/maps/nuplan-maps-v1.0'
from scenarionet.common_utils import read_dataset_summary
from scenarionet.converter.nuplan.utils import get_nuplan_scenarios
rows=__ALLOWLIST__
dbroot=pathlib.Path('/mnt/disk1/thsxw/unitraj_av2_v1/data/extracted/nuplan_v1.1_split_v2')
maps=pathlib.Path('/mnt/disk1/thsxw/unitraj_av2_v1/data/maps/nuplan-maps-v1.0')
outroot=pathlib.Path('/mnt/disk1/thsxw/unitraj_av2_v1/data/cache/gate_s_pilot_v0_1/published')
NATIVE=50000
def io():
 d={}
 for x in pathlib.Path('/proc/self/io').read_text().splitlines():k,v=x.split(':',1);d[k]=int(v)
 return d
def pressure():return pathlib.Path('/proc/pressure/io').read_text().strip()
def nearest(v,t):
 i=bisect.bisect_left(v,t);o=[]
 if i<len(v):o.append(v[i])
 if i:o.append(v[i-1])
 return min(o,key=lambda x:(abs(x-t),x)) if o else None
def source_covers(seq,a,h):
 i=bisect.bisect_left(seq,a)
 if i>=len(seq) or seq[i]!=a:return False
 past=40;future=h//50000
 if i<past or i+future>=len(seq):return False
 return all(2*abs((seq[k+1]-seq[k])-50000)<=NATIVE for k in range(i-past,i+future))
def scene_covers(seq,a,h):
 i=bisect.bisect_left(seq,a)
 if i>=len(seq) or seq[i]!=a:return False
 past=20;future=h//100000
 if i<past or i+future>=len(seq):return False
 return all(2*abs((seq[k+1]-seq[k])-100000)<=NATIVE for k in range(i-past,i+future))
groups={}
for r in rows:groups.setdefault(r['recording_id'],[]).append(r)
start_io=io();start_pressure=pressure();t0=time.monotonic();out=[];issues=[];processed=0
for rec_id in sorted(groups):
 shard_ts={};dbs=[]
 for r in groups[rec_id]:
  p=dbroot/r['member_path'];con=sqlite3.connect('file:'+str(p)+'?mode=ro&immutable=1',uri=True);con.execute('PRAGMA query_only=ON')
  lidars=con.execute('SELECT token,channel FROM lidar').fetchall();merged=[bytes(t) for t,c in lidars if str(c)=='MergedPointCloud']
  if len(merged)!=1:raise RuntimeError(f'{p}: MergedPointCloud count {len(merged)}')
  vals=[int(x[0]) for x in con.execute('SELECT timestamp FROM lidar_pc WHERE lidar_token=? ORDER BY timestamp',(merged[0],))]
  con.close();shard_ts[p.stem]=vals;dbs.append(p)
 summary,names,mapping=read_dataset_summary(str(outroot/rec_id));smap={(str(summary[n]['log_name']),str(summary[n]['scenario_token']).lower()):(n,summary[n]) for n in names}
 type_length={}
 for n in names:
  x=summary[n];k=f"{x.get('scenario_type')}|{int(np.asarray(x.get('ts',[])).size)}";type_length[k]=type_length.get(k,0)+1
 scenarios=get_nuplan_scenarios(str(dbs[0].parent),str(maps),logs=[p.stem for p in dbs])
 seqs={};unresolved_seqs={};first_lags=[];last_lags=[];max_syn_err=0;gap_bad=0;rec_issues=[];seen=set()
 for s in scenarios:
  key=(str(s.log_name),str(s.scenario_name).lower());seen.add(key);pair=smap.get(key)
  if pair is None:
   rec_issues.append({'issue':'scenario_missing_from_summary','key':key});continue
  n,x=pair;times=[int(s.get_time_point(i).time_us) for i in range(s.get_number_of_iterations())]
  toks=list(s.get_scenario_tokens());sl=int(np.asarray(x.get('ts',[])).size)
  if len(times)!=sl or len(toks)!=sl:
   rec_issues.append({'issue':'length_mismatch','name':n,'key':key,'get_time_points':len(times),'tokens':len(toks),'summary':sl});unresolved_seqs.setdefault(str(s.log_name),[]).append(times);continue
  if any(b<=a for a,b in zip(times,times[1:])):
   rec_issues.append({'issue':'non_increasing_time','name':n,'key':key});continue
  syn=np.asarray(x.get('ts',[]),dtype=float);true=np.asarray(times,dtype=np.int64)-times[0]
  err=int(np.max(np.abs(true-np.rint(syn*1e6).astype(np.int64)))) if len(times) else 0;max_syn_err=max(max_syn_err,err)
  gap_bad+=sum(1 for a,b in zip(times,times[1:]) if 2*abs((b-a)-100000)>NATIVE)
  info=x.get('scenario_extraction_info',{});reqstart=int(s._initial_lidar_timestamp+float(info['extraction_offset'])*1e6);reqend=int(reqstart+float(info['scenario_duration'])*1e6)
  first_lags.append(times[0]-reqstart);last_lags.append(reqend-times[-1]);seqs.setdefault(str(s.log_name),[]).append(times);processed+=1
 missing=set(smap)-seen
 for key in sorted(missing):rec_issues.append({'issue':'summary_missing_from_reconstructed_scenarios','key':key,'name':smap[key][0]})
 issues.extend({'recording_id':rec_id,**q} for q in rec_issues)
 allts=sorted(set(t for v in shard_ts.values() for t in v));split=groups[rec_id][0]['split'];stride=15000000 if split.startswith('development') else 2000000;L=min(allts);R=max(allts);j0=(L+stride-1)//stride;j1=R//stride
 physical=[];phase=0
 for j in range(j0,j1+1):
  target=j*stride;got=nearest(allts,target)
  if got is None or 2*abs(got-target)>NATIVE:phase+=1
  else:physical.append(got)
 physical=sorted(set(physical));wins={}
 for label,h in [('minus2_plus3',3000000),('minus2_plus6',6000000)]:
  counts={'T_raw_timestamp_complete':0,'C_exact_anchor_same_scenario_complete':0,'raw_window_reject':0,'no_scenario_interval_complete':0,'interval_complete_but_exact_frame_absent':0,'exact_anchor_absent':0,'exact_anchor_present_window_incomplete':0,'unresolved_sequence_at_anchor':0,'interval_only_diagnostic':0,'nearest_50ms_only_diagnostic':0,'multi_scenario_exact_anchor_overlap':0}
  for a in physical:
   if not any(source_covers(v,a,h) for v in shard_ts.values()):counts['raw_window_reject']+=1;continue
   counts['T_raw_timestamp_complete']+=1
   exact=[seq for seq_list in seqs.values() for seq in seq_list if a in seq]
   unresolved_exact=[seq for seq_list in unresolved_seqs.values() for seq in seq_list if a in seq]
   if len(exact)>1:counts['multi_scenario_exact_anchor_overlap']+=1
   lo=a-2000000;hi=a+h
   interval_complete=any(seq and seq[0]<=lo and seq[-1]>=hi for seq_list in seqs.values() for seq in seq_list)
   if any(scene_covers(seq,a,h) for seq in exact):counts['C_exact_anchor_same_scenario_complete']+=1
   elif exact:counts['exact_anchor_present_window_incomplete']+=1
   elif unresolved_exact:counts['unresolved_sequence_at_anchor']+=1
   else:
    counts['exact_anchor_absent']+=1
    if interval_complete:counts['interval_complete_but_exact_frame_absent']+=1
    else:counts['no_scenario_interval_complete']+=1
   if interval_complete:counts['interval_only_diagnostic']+=1
   if any(seq and min(abs(t-a) for t in seq)<=50000 and seq[0]<=lo and seq[-1]>=hi for seq_list in seqs.values() for seq in seq_list):counts['nearest_50ms_only_diagnostic']+=1
  counts['extra_loss']=counts['T_raw_timestamp_complete']-counts['C_exact_anchor_same_scenario_complete'];counts['post_cap_count_ceiling_only']=min(20 if split.startswith('development') else 500,counts['C_exact_anchor_same_scenario_complete']);wins[label]=counts
 out.append({'recording_id':rec_id,'vehicle_day':groups[rec_id][0]['vehicle_day'],'split':split,'theoretical_grid_count':max(0,j1-j0+1),'phase_reject':phase,'physical_anchor_count':len(physical),'published_summary_count':len(names),'reconstructed_scenario_count':len(scenarios),'valid_scenario_sequences':sum(len(x) for x in seqs.values()),'unresolved_count':len(rec_issues),'type_by_summary_length':type_length,'unknown_200_201_count':sum(v for k,v in type_length.items() if k in ('unknown|200','unknown|201')),'first_frame_minus_requested_start_us':{'min':min(first_lags) if first_lags else None,'max':max(first_lags) if first_lags else None},'requested_end_minus_last_frame_us':{'min':min(last_lags) if last_lags else None,'max':max(last_lags) if last_lags else None},'max_abs_summary_synthetic_vs_true_relative_us':max_syn_err,'non_100ms_gap_count':gap_bad,'windows':wins})
print('__RESULT__'+json.dumps({'schema':'pilot-real-timepoint-coverage-v4-absence-decomposition','status':'PASS_TIMESTAMP_RECONSTRUCTION' if not issues else 'UNRESOLVED','scope':'timestamp necessary condition only; absence decomposition is structural, not causal filter attribution','decision_rules_sha256':'a4f2a28f54664b38c0f15e7a9210521b4a38170611904006505e901da8f6224b','processed_scenarios':processed,'issues':issues,'elapsed_s':time.monotonic()-t0,'read_bytes':io()['read_bytes']-start_io['read_bytes'],'pressure_start':start_pressure,'pressure_end':pressure(),'recordings':out},sort_keys=True))
'''.replace('__ALLOWLIST__',allow_json)
enc=base64.urlsafe_b64encode(zlib.compress(remote.encode(),9)).decode();boot=f"import base64,zlib;exec(zlib.decompress(base64.urlsafe_b64decode('{enc}')).decode())"
cmd=' '.join(shlex.quote(x) for x in ['nice','-n','19','ionice','-c3','/mnt/disk1/thsxw/unitraj_av2_v1/env/miniforge3/envs/convert_nuplan/bin/python','-B','-c',boot])
cp=subprocess.run(['ssh.exe','-o','BatchMode=yes','-o','ConnectTimeout=15','-i',r'C:\Users\12254\.ssh\id_ed25519','thsxw@10.4.42.243',cmd],text=True,capture_output=True,timeout=1800)
if cp.returncode:sys.stderr.write(cp.stderr);raise SystemExit(cp.returncode)
line=next((x[len('__RESULT__'):] for x in reversed(cp.stdout.splitlines()) if x.startswith('__RESULT__')),None)
if line is None:sys.stderr.write(cp.stdout);raise RuntimeError('missing result marker')
path=here/'PILOT_REAL_TIMEPOINT_COVERAGE_V4_CAUSE_DECOMPOSITION_2026-10-23.json';path.write_text(json.dumps(json.loads(line),indent=2,sort_keys=True)+'\n',encoding='utf-8');print(path)
