#!/usr/bin/env python3
import argparse, hashlib, json, pathlib, time
from nuplan.planning.scenario_builder.nuplan_db.nuplan_scenario import NuPlanScenario
from nuplan.planning.scenario_builder.nuplan_db.nuplan_scenario_utils import ScenarioExtractionInfo
from nuplan.common.actor_state.vehicle_parameters import get_pacifica_parameters

def canon(x): return json.dumps(x,sort_keys=True,separators=(",", ":"),ensure_ascii=False).encode()
def sha(x): return hashlib.sha256(canon(x)).hexdigest()
ap=argparse.ArgumentParser(); ap.add_argument('--manifest',type=pathlib.Path,required=True); ap.add_argument('--dbroot',type=pathlib.Path,required=True); ap.add_argument('--map-root',type=pathlib.Path,required=True); ap.add_argument('--out',type=pathlib.Path,required=True); a=ap.parse_args()
m=json.loads(a.manifest.read_text('utf-8')); rows=[]
for rec in m['recordings']:
 for key in ('overlap_selection','stress_selection'):
  x=rec[key]
  if x is None: continue
  db=(a.dbroot/x['member_path']).resolve(); duration=(x['end_timestamp_us']-x['start_timestamp_us']+1)/1e6
  info=ScenarioExtractionInfo('anchor_81_trial',duration,0.0,0.5)
  s=NuPlanScenario(str(a.dbroot),str(db),x['start_token'],x['start_timestamp_us'],'anchor_81_trial',str(a.map_root),'nuplan-maps-v1.0',x['map_version'],info,get_pacifica_parameters())
  ts=[int(s.get_time_point(i).time_us) for i in range(s.get_number_of_iterations())]; gaps=[b-c for c,b in zip(ts,ts[1:])]; anchor=x['actual_anchor_timestamp_us']; dev=[(v-anchor)-(i-20)*100000 for i,v in enumerate(ts)]
  rows.append({'recording_id':rec['recording_id'],'slot':x['slot'],'n':len(ts),'timestamps_sha256':sha(ts),'registered_sha256':x['expected_timestamps_sha256'],'frame20_exact':len(ts)>20 and ts[20]==anchor,'gap_min_us':min(gaps),'gap_max_us':max(gaps),'max_abs_nominal_offset_deviation_us':max(map(abs,dev)),'prev_gap_us':anchor-ts[19],'next_gap_us':ts[21]-anchor})
out={'schema':'anchor-81-time-audit-v0.1','server_utc':time.strftime('%Y-%m-%dT%H:%M:%SZ',time.gmtime()),'selection_sha256':m['selection_sha256'],'rows':rows,'all_sequence_hashes_match':all(r['timestamps_sha256']==r['registered_sha256'] for r in rows),'all_frame20_exact':all(r['frame20_exact'] for r in rows),'n_min':min(r['n'] for r in rows),'n_max':max(r['n'] for r in rows),'global_gap_min_us':min(r['gap_min_us'] for r in rows),'global_gap_max_us':max(r['gap_max_us'] for r in rows),'global_max_abs_nominal_offset_deviation_us':max(r['max_abs_nominal_offset_deviation_us'] for r in rows)}
a.out.write_text(json.dumps(out,indent=2,sort_keys=True)+'\n','utf-8'); print(json.dumps({k:v for k,v in out.items() if k!='rows'}))
