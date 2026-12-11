"""Low-I/O, read-only audit of frozen-grid coverage for the fixed 15-recording pilot."""
import base64, csv, gzip, json, pathlib, shlex, subprocess, sys, zlib

here=pathlib.Path(__file__).parent
with gzip.open(here/'pilot_allowlist_134.csv.gz','rt',newline='',encoding='utf-8') as f:
    allowlist=list(csv.DictReader(f))
allow_json=json.dumps(allowlist,separators=(',',':'))

remote=r'''
import bisect,json,math,os,pathlib,sqlite3,statistics,time
import numpy as np
from scenarionet.common_utils import read_dataset_summary

rows=__ALLOWLIST__
dbroot=pathlib.Path('/mnt/disk1/thsxw/unitraj_av2_v1/data/extracted/nuplan_v1.1_split_v2')
outroot=pathlib.Path('/mnt/disk1/thsxw/unitraj_av2_v1/data/cache/gate_s_pilot_v0_1/published')
NATIVE=50000

def self_io():
    d={}
    for line in pathlib.Path('/proc/self/io').read_text().splitlines():
        k,v=line.split(':',1); d[k]=int(v)
    return d
def pressure(): return pathlib.Path('/proc/pressure/io').read_text().strip()
def nearest(values,target):
    i=bisect.bisect_left(values,target)
    options=[]
    if i<len(values): options.append(values[i])
    if i: options.append(values[i-1])
    return min(options,key=lambda x:(abs(x-target),x)) if options else None
def all_points_present(values,start,end):
    for target in range(start,end+1,100000):
        got=nearest(values,target)
        if got is None or 2*abs(got-target)>NATIVE: return False
    return True
def interval_cover(intervals,anchor,horizon):
    lo=anchor-2000000; hi=anchor+horizon
    return any(s<=lo and e>=hi for s,e in intervals)
def interval_same_shard_cover(shards,intervals_by_shard,anchor,horizon):
    for stem,vals in shards.items():
        got=nearest(vals,anchor)
        if got is not None and 2*abs(got-anchor)<=NATIVE and interval_cover(intervals_by_shard.get(stem,()),anchor,horizon):
            return True
    return False
def timestamp_cover(shards,intervals_by_shard,anchor,horizon):
    lo=anchor-2000000; hi=anchor+horizon
    for stem,vals in shards.items():
        if interval_cover(intervals_by_shard.get(stem,()),anchor,horizon) and all_points_present(vals,lo,hi):
            return True
    return False

groups={}
for row in rows: groups.setdefault(row['recording_id'],[]).append(row)
audit=[]; total_query_read=0; total_elapsed=0.0
pressure_start=pressure()
for rec_id in sorted(groups):
    shards={}; token_to_ts_by_shard={}; db_cost=[]
    for row in groups[rec_id]:
        p=dbroot/row['member_path']
        b=self_io(); t0=time.monotonic(); calls=[0]
        con=sqlite3.connect('file:'+str(p)+'?mode=ro&immutable=1',uri=True)
        con.execute('PRAGMA query_only=ON')
        def progress():
            calls[0]+=1
            if calls[0]%200==0: time.sleep(0.001)
            return 0
        con.set_progress_handler(progress,1000)
        vals=[]; tokmap={}
        for tok,ts in con.execute('SELECT token,timestamp FROM lidar_pc'):
            ts=int(ts); vals.append(ts); tokmap[bytes(tok).hex()]=ts
        con.close(); elapsed=time.monotonic()-t0; a=self_io()
        vals=sorted(set(vals)); stem=p.stem
        shards[stem]=vals; token_to_ts_by_shard[stem]=tokmap
        rb=a.get('read_bytes',0)-b.get('read_bytes',0)
        total_query_read+=rb; total_elapsed+=elapsed
        db_cost.append({'stem':stem,'file_bytes':p.stat().st_size,'rows':len(vals),'elapsed_s':elapsed,'read_bytes':rb})
        time.sleep(0.02)

    summary,names,mapping=read_dataset_summary(str(outroot/rec_id))
    intervals={}; unresolved=[]
    for name in names:
        x=summary[name]; stem=str(x['log_name']); token=str(x['scenario_token'])
        anchor=token_to_ts_by_shard.get(stem,{}).get(token)
        if anchor is None:
            unresolved.append({'name':name,'stem':stem,'token':token}); continue
        ts=np.asarray(x.get('ts',[]),dtype=float)
        span_us=int(round(float(ts[-1]-ts[0])*1e6)) if ts.size else 0
        offset_us=int(round(float(x.get('scenario_extraction_info',{}).get('extraction_offset',0.0))*1e6))
        intervals.setdefault(stem,[]).append((anchor+offset_us,anchor+offset_us+span_us))

    all_ts=sorted(set(t for vals in shards.values() for t in vals))
    diffs=[b-a for a,b in zip(all_ts,all_ts[1:]) if 0<b-a<=200000]
    split=groups[rec_id][0]['split']; stride=15000000 if split.startswith('development') else 2000000
    L=min(all_ts); R=max(all_ts)
    j0=(L+stride-1)//stride; j1=R//stride
    theoretical=(j1-j0+1) if j1>=j0 else 0
    physical=[]; phase_reject=0
    for j in range(j0,j1+1):
        target=j*stride; got=nearest(all_ts,target)
        if got is None or 2*abs(got-target)>NATIVE: phase_reject+=1
        else: physical.append(got)
    physical=sorted(set(physical))
    cap=20 if split.startswith('development') else 500
    windows={}
    for label,horizon in [('minus2_plus3',3000000),('minus2_plus6',6000000)]:
        interval_ok=sum(interval_same_shard_cover(shards,intervals,a,horizon) for a in physical)
        actual_ok=sum(timestamp_cover(shards,intervals,a,horizon) for a in physical)
        raw_same_shard_ok=sum(any(all_points_present(vals,a-2000000,a+horizon) for vals in shards.values()) for a in physical)
        windows[label]={'grid_physical_anchors':len(physical),'raw_same_shard_timestamp_complete':raw_same_shard_ok,'converted_interval_upper_bound':interval_ok,'converted_interval_and_raw_timestamp_complete':actual_ok,'post_cap_count_ceiling_before_target_validity':min(cap,actual_ok)}
    audit.append({'recording_id':rec_id,'split':split,'input_shards':len(shards),'lidar_rows_dedup':len(all_ts),'L_us':L,'R_us':R,'median_short_interval_us':statistics.median(diffs) if diffs else None,'theoretical_grid_count':theoretical,'phase_tolerance_rejects':phase_reject,'physical_anchor_count_pre_coverage_and_cap':len(physical),'pilot_local_cap':cap,'published_scenarios':len(names),'unresolved_scenario_tokens':len(unresolved),'windows':windows,'db_query_cost':db_cost})

print(json.dumps({'schema':'pilot-grid-coverage-diagnostic-v0.2','native_interval_us_assumed_from_nuplan_source':NATIVE,'method_labels':{'converted_interval_upper_bound':'Requires one published scenario interval in the same DB shard to contain the requested window; uses summary anchor, extraction_offset and observed ts span only, so it is not target-validity proof.','converted_interval_and_raw_timestamp_complete':'Additionally requires every 0.1s source timestamp in that same DB shard; still does not check target/object/map validity.','post_cap_count_ceiling_before_target_validity':'min(configured cap, interval+timestamp complete count). It is only a count ceiling, not the final selected list, because target/source eligibility is not yet established and the pilot is not a complete vehicle-day.'},'pressure_start':pressure_start,'pressure_end':pressure(),'total_query_elapsed_s':total_elapsed,'total_query_read_bytes':total_query_read,'recordings':audit},sort_keys=True))
'''.replace('__ALLOWLIST__',allow_json)

enc=base64.urlsafe_b64encode(zlib.compress(remote.encode(),9)).decode()
boot=f"import base64,zlib;exec(zlib.decompress(base64.urlsafe_b64decode('{enc}')).decode())"
cmd=' '.join(shlex.quote(x) for x in ['nice','-n','19','ionice','-c3','/mnt/disk1/thsxw/unitraj_av2_v1/env/miniforge3/envs/convert_nuplan/bin/python','-B','-c',boot])
cp=subprocess.run(['ssh.exe','-o','BatchMode=yes','-o','ConnectTimeout=15','-i',r'C:\Users\12254\.ssh\id_ed25519','thsxw@10.4.42.243',cmd],text=True,capture_output=True,timeout=600)
if cp.returncode:
    sys.stderr.write(cp.stderr); raise SystemExit(cp.returncode)
path=here/'PILOT_GRID_COVERAGE_DIAGNOSTIC_2026-10-23.json'
path.write_text(json.dumps(json.loads(cp.stdout),indent=2,sort_keys=True)+'\n',encoding='utf-8')
print(path)
