"""Exact timestamp-level reconstruction of all fixed-pilot ScenarioNet scenarios."""
import base64,csv,gzip,json,pathlib,shlex,subprocess,sys,zlib

here=pathlib.Path(__file__).parent
with gzip.open(here/'pilot_allowlist_134.csv.gz','rt',newline='',encoding='utf-8') as f:
    allowlist=list(csv.DictReader(f))
allow_json=json.dumps(allowlist,separators=(',',':'))

remote=r'''
import bisect,json,math,pathlib,sqlite3,statistics,time
import numpy as np
from scenarionet.common_utils import read_dataset_summary

rows=__ALLOWLIST__
dbroot=pathlib.Path('/mnt/disk1/thsxw/unitraj_av2_v1/data/extracted/nuplan_v1.1_split_v2')
outroot=pathlib.Path('/mnt/disk1/thsxw/unitraj_av2_v1/data/cache/gate_s_pilot_v0_1/published')
NATIVE=50000

def self_io():
 d={}
 for line in pathlib.Path('/proc/self/io').read_text().splitlines():
  k,v=line.split(':',1);d[k]=int(v)
 return d
def pressure(): return pathlib.Path('/proc/pressure/io').read_text().strip()
def nearest(values,target):
 i=bisect.bisect_left(values,target); opts=[]
 if i<len(values):opts.append(values[i])
 if i:opts.append(values[i-1])
 return min(opts,key=lambda x:(abs(x-target),x)) if opts else None
def points_present(values,start,end):
 for target in range(start,end+1,100000):
  got=nearest(values,target)
  if got is None or 2*abs(got-target)>NATIVE:return False
 return True
def scenario_covers(sequences,anchor,horizon):
 lo=anchor-2000000;hi=anchor+horizon
 return any(points_present(seq,lo,hi) for seq in sequences)

groups={}
for row in rows:groups.setdefault(row['recording_id'],[]).append(row)
pressure_start=pressure();io0=self_io();t_all=time.monotonic();audit=[];mismatches=[]
for rec_id in sorted(groups):
 shards={}; tokenmaps={}; sensors={}; db_cost=[]
 for row in groups[rec_id]:
  p=dbroot/row['member_path'];before=self_io();t0=time.monotonic()
  con=sqlite3.connect('file:'+str(p)+'?mode=ro&immutable=1',uri=True);con.execute('PRAGMA query_only=ON')
  lidar_rows=con.execute('SELECT token,channel FROM lidar ORDER BY channel').fetchall()
  merged=[bytes(tok) for tok,ch in lidar_rows if str(ch)=='MergedPointCloud']
  if len(merged)!=1:
   raise RuntimeError(f'{p}: expected one MergedPointCloud lidar row, got {[(bytes(t).hex(),c) for t,c in lidar_rows]}')
  sensor=merged[0]
  data=[(bytes(tok).hex(),int(ts)) for tok,ts in con.execute('SELECT token,timestamp FROM lidar_pc WHERE lidar_token=? ORDER BY timestamp ASC',(sensor,))]
  con.close();elapsed=time.monotonic()-t0;after=self_io();stem=p.stem
  shards[stem]=data;tokenmaps[stem]={tok:ts for tok,ts in data};sensors[stem]=sensor.hex()
  db_cost.append({'stem':stem,'file_bytes':p.stat().st_size,'rows':len(data),'elapsed_s':elapsed,'read_bytes':after['read_bytes']-before['read_bytes'],'sensor_channel':'MergedPointCloud','sensor_token':sensor.hex()})
  time.sleep(0.02)

 summary,names,mapping=read_dataset_summary(str(outroot/rec_id));valid_sequences={}; rec_mismatch=[];offsets=[];first_lags=[];last_lags=[];gap_counts=0
 for name in names:
  x=summary[name];stem=str(x['log_name']);token=str(x['scenario_token']).lower();info=x.get('scenario_extraction_info',{})
  anchor=tokenmaps.get(stem,{}).get(token)
  duration=float(info.get('scenario_duration'));offset=float(info.get('extraction_offset'));ratio=float(info.get('subsample_ratio'))
  offsets.append(offset);start=int(anchor+offset*1e6) if anchor is not None else None;end=int(start+duration*1e6) if start is not None else None
  rows_in_window=[] if anchor is None else [ts for tok,ts in shards[stem] if start<=ts<=end]
  step=int(round(1.0/ratio));selected=rows_in_window[::step]
  summary_len=int(np.asarray(x.get('ts',[])).size)
  issue=None
  if anchor is None:issue='anchor_token_not_found'
  elif abs(step-(1.0/ratio))>1e-9:issue='non_integral_subsample_step'
  elif len(selected)!=summary_len:issue='reconstructed_length_mismatch'
  if issue:
   item={'recording_id':rec_id,'name':name,'scenario_token':token,'scenario_type':str(x.get('scenario_type')),'stem':stem,'issue':issue,'summary_length':summary_len,'reconstructed_length':len(selected),'duration':duration,'offset':offset,'ratio':ratio}
   mismatches.append(item);rec_mismatch.append(item)
  else:
   valid_sequences.setdefault(stem,[]).append(selected)
   first_lags.append(selected[0]-start);last_lags.append(end-selected[-1])
   gap_counts+=sum(1 for a,b in zip(selected,selected[1:]) if 2*abs((b-a)-100000)>NATIVE)

 all_ts=sorted(set(ts for data in shards.values() for tok,ts in data));split=groups[rec_id][0]['split'];stride=15000000 if split.startswith('development') else 2000000
 L=min(all_ts);R=max(all_ts);j0=(L+stride-1)//stride;j1=R//stride;theory=max(0,j1-j0+1);physical=[];phase_reject=0
 for j in range(j0,j1+1):
  target=j*stride;got=nearest(all_ts,target)
  if got is None or 2*abs(got-target)>NATIVE:phase_reject+=1
  else:physical.append(got)
 physical=sorted(set(physical));cap=20 if split.startswith('development') else 500;wins={}
 for label,horizon in [('minus2_plus3',3000000),('minus2_plus6',6000000)]:
  raw_ok=0;scenario_ok=0
  for anchor in physical:
   raw=any(points_present([ts for tok,ts in data],anchor-2000000,anchor+horizon) for data in shards.values())
   if raw:raw_ok+=1
   covered=any(scenario_covers(valid_sequences.get(stem,()),anchor,horizon) for stem in shards)
   if raw and covered:scenario_ok+=1
  wins[label]={'physical_anchors':len(physical),'raw_same_shard_timestamp_complete':raw_ok,'exact_scenario_sequence_complete':scenario_ok,'phase_rejects':phase_reject,'raw_window_rejects':len(physical)-raw_ok,'scenario_sequence_rejects_after_raw':raw_ok-scenario_ok,'post_cap_count_ceiling_before_target_validity':min(cap,scenario_ok)}
 audit.append({'recording_id':rec_id,'vehicle_day':groups[rec_id][0]['vehicle_day'],'split':split,'theoretical_grid_count':theory,'physical_anchor_count':len(physical),'published_scenarios':len(names),'valid_reconstructed_scenarios':len(names)-len(rec_mismatch),'unresolved_scenarios':len(rec_mismatch),'offset_counts':{str(v):offsets.count(v) for v in sorted(set(offsets))},'first_frame_minus_requested_start_us':{'min':min(first_lags) if first_lags else None,'max':max(first_lags) if first_lags else None,'counts':{str(v):first_lags.count(v) for v in sorted(set(first_lags))}},'requested_end_minus_last_frame_us':{'min':min(last_lags) if last_lags else None,'max':max(last_lags) if last_lags else None,'counts':{str(v):last_lags.count(v) for v in sorted(set(last_lags))}},'non_100ms_gap_count_by_half_interval_rule':gap_counts,'windows':wins,'db_query_cost':db_cost})

io1=self_io()
print(json.dumps({'schema':'pilot-grid-timestamp-coverage-v2','status':'PASS_TIMESTAMP_RECONSTRUCTION' if not mismatches else 'UNRESOLVED_LENGTH_MISMATCH','scope':'timestamp-level necessary-condition audit only; target/object/map validity not checked','native_interval_us':NATIVE,'sensor_channel':'MergedPointCloud','query_semantics':'inclusive [start,end], timestamp ASC, every int(1/subsample_ratio)-th row starting with row 1','total_elapsed_s':time.monotonic()-t_all,'total_read_bytes':io1['read_bytes']-io0['read_bytes'],'pressure_start':pressure_start,'pressure_end':pressure(),'mismatches':mismatches,'recordings':audit},sort_keys=True))
'''.replace('__ALLOWLIST__',allow_json)
enc=base64.urlsafe_b64encode(zlib.compress(remote.encode(),9)).decode();boot=f"import base64,zlib;exec(zlib.decompress(base64.urlsafe_b64decode('{enc}')).decode())"
cmd=' '.join(shlex.quote(x) for x in ['nice','-n','19','ionice','-c3','/mnt/disk1/thsxw/unitraj_av2_v1/env/miniforge3/envs/convert_nuplan/bin/python','-B','-c',boot])
cp=subprocess.run(['ssh.exe','-o','BatchMode=yes','-o','ConnectTimeout=15','-i',r'C:\Users\12254\.ssh\id_ed25519','thsxw@10.4.42.243',cmd],text=True,capture_output=True,timeout=600)
if cp.returncode:
 sys.stderr.write(cp.stderr);raise SystemExit(cp.returncode)
path=here/'PILOT_GRID_TIMESTAMP_COVERAGE_V2_2026-10-23.json';path.write_text(json.dumps(json.loads(cp.stdout),indent=2,sort_keys=True)+'\n',encoding='utf-8');print(path)
