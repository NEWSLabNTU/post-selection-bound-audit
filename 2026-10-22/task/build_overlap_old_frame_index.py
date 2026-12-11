#!/usr/bin/env python3
import argparse,csv,gzip,json,pathlib,time
from scenarionet.converter.nuplan.utils import get_nuplan_scenarios
ap=argparse.ArgumentParser();ap.add_argument('--manifest',type=pathlib.Path,required=True);ap.add_argument('--allowlist',type=pathlib.Path,required=True);ap.add_argument('--dbroot',type=pathlib.Path,required=True);ap.add_argument('--maps',type=pathlib.Path,required=True);ap.add_argument('--out',type=pathlib.Path,required=True);a=ap.parse_args()
m=json.loads(a.manifest.read_text('utf-8'))
with gzip.open(a.allowlist,'rt',encoding='utf-8',newline='') as f: rows=list(csv.DictReader(f))
grp={}
for r in rows:grp.setdefault(r['recording_id'],[]).append(r)
out=[]
for rec in m['recordings']:
 x=rec['overlap_selection']; ident=x['canonical_old_scenario']; anchor=x['actual_anchor_timestamp_us']; rr=grp[rec['recording_id']]; paths=[(a.dbroot/r['member_path']).resolve() for r in rr]
 scenarios=get_nuplan_scenarios(str(paths[0].parent),str(a.maps),logs=[p.stem for p in paths]); hits=[]
 for s in scenarios:
  if str(s.log_name)==ident['old_log_name'] and str(s.scenario_name).lower()==ident['old_scenario_token'].lower():
   ts=[int(s.get_time_point(i).time_us) for i in range(s.get_number_of_iterations())]
   idx=[i for i,v in enumerate(ts) if v==anchor]
   hits.append({'old_length':len(ts),'anchor_indices':idx,'old_times_sha256':__import__('hashlib').sha256(json.dumps(ts,separators=(',',':')).encode()).hexdigest()})
 if len(hits)!=1 or len(hits[0]['anchor_indices'])!=1: raise RuntimeError(f"identity/anchor mismatch {rec['recording_id']} {ident} {hits}")
 out.append({'recording_id':rec['recording_id'],'split':rec['split'],'anchor_timestamp_us':anchor,'new_identity':f"{rec['recording_id']}__overlap__{anchor}",'old_log_name':ident['old_log_name'],'old_scenario_token':ident['old_scenario_token'],'old_length':hits[0]['old_length'],'old_anchor_index':hits[0]['anchor_indices'][0],'old_starting_frame':hits[0]['anchor_indices'][0]-20,'old_times_sha256':hits[0]['old_times_sha256']})
obj={'schema':'overlap-old-frame-index-v0.1','selection_sha256':m['selection_sha256'],'generated_server_utc':time.strftime('%Y-%m-%dT%H:%M:%SZ',time.gmtime()),'rows':out}
a.out.write_text(json.dumps(obj,indent=2,sort_keys=True)+'\n','utf-8');print(json.dumps({'rows':len(out),'min_start':min(x['old_starting_frame'] for x in out),'max_start':max(x['old_starting_frame'] for x in out)}))
