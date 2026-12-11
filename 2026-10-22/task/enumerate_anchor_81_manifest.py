#!/usr/bin/env python3
import argparse,bisect,csv,gzip,hashlib,json,os,pathlib,sqlite3,time

NATIVE=50000; LABELS=('missing_goal_at_anchor','missing_goal_at_start','edge_scene','empty_route_at_start','route_none_at_start')
def canon(x):return json.dumps(x,sort_keys=True,separators=(',',':'),ensure_ascii=False).encode()
def sha(b):return hashlib.sha256(b).hexdigest()
def nearest(v,t):
 i=bisect.bisect_left(v,t);o=[]
 if i<len(v):o.append(v[i])
 if i:o.append(v[i-1])
 return min(o,key=lambda x:(abs(x-t),x)) if o else None
def gaps_ok(rows):return all(2*abs((b['timestamp_us']-a['timestamp_us'])-NATIVE)<=NATIVE for a,b in zip(rows,rows[1:]))
def scene_covers(seq,a):
 ts=seq['times'];i=bisect.bisect_left(ts,a)
 return i<len(ts) and ts[i]==a and i>=20 and i+60<len(ts) and all(2*abs((ts[k+1]-ts[k])-100000)<=NATIVE for k in range(i-20,i+60))
def route_state(raw):
 if raw is None:return 'none'
 try:v=json.loads(raw)
 except Exception:return 'unparseable'
 return 'empty' if isinstance(v,list) and not v else ('nonempty' if isinstance(v,list) else 'unparseable')
def main():
 ap=argparse.ArgumentParser();ap.add_argument('--allowlist',type=pathlib.Path,required=True);ap.add_argument('--dbroot',type=pathlib.Path,required=True);ap.add_argument('--maps',type=pathlib.Path,required=True);ap.add_argument('--published',type=pathlib.Path,required=True);ap.add_argument('--out',type=pathlib.Path,required=True);a=ap.parse_args()
 with gzip.open(a.allowlist,'rt',newline='',encoding='utf-8') as f:allow=list(csv.DictReader(f))
 groups={}
 for r in allow:groups.setdefault(r['recording_id'],[]).append(r)
 from scenarionet.converter.nuplan.utils import get_nuplan_scenarios
 out=[];represented=set();t0=time.monotonic()
 for rec_id in sorted(groups,key=lambda x:x.encode('utf-8')):
  rr=groups[rec_id];shards={};all_points=[];dbpaths=[];maps={}
  for ar in rr:
   p=(a.dbroot/ar['member_path']).resolve();dbpaths.append(p);con=sqlite3.connect('file:'+str(p)+'?mode=ro&immutable=1',uri=True);con.execute('PRAGMA query_only=ON')
   lid=con.execute("SELECT token FROM lidar WHERE channel='MergedPointCloud'").fetchone();
   if lid is None:raise RuntimeError(str(p)+': MergedPointCloud missing')
   log=con.execute('SELECT location,map_version FROM log LIMIT 1').fetchone();maps[p.stem]={'map_name':log[0],'map_version':log[1]}
   rows=[]
   for token,ts,scene,goal,road in con.execute('SELECT lp.token,lp.timestamp,lp.scene_token,s.goal_ego_pose_token,s.roadblock_ids FROM lidar_pc lp LEFT JOIN scene s ON lp.scene_token=s.token WHERE lp.lidar_token=? ORDER BY lp.timestamp,lp.token',(lid[0],)):
    rows.append({'token':bytes(token).hex(),'timestamp_us':int(ts),'scene_token':None if scene is None else bytes(scene).hex(),'goal_missing':goal is None,'route_state':route_state(road)})
   con.close();scene_first={}
   for x in rows:
    if x['scene_token'] is not None:scene_first.setdefault(x['scene_token'],x['timestamp_us'])
   ordered=sorted(scene_first,key=lambda k:(scene_first[k],k));rank={k:i+1 for i,k in enumerate(ordered)};n=len(ordered)
   for x in rows:
    x['scene_rank']=rank.get(x['scene_token']);x['scene_count']=n;x['edge_scene']=bool(x['scene_rank'] and (x['scene_rank']<=2 or x['scene_rank']>n-2));x['shard_stem']=p.stem;x['member_path']=ar['member_path'];x['db_bytes']=int(ar['uncompressed_db_bytes'])
    all_points.append((x['timestamp_us'],x['token'],p.stem))
   shards[p.stem]=rows
  all_points.sort();allts=sorted(set(x[0] for x in all_points));split=rr[0]['split'];stride=15000000 if split.startswith('development') else 2000000
  candidates=[];L=min(allts);R=max(allts)
  for j in range((L+stride-1)//stride,R//stride+1):
   nominal=j*stride;actual=nearest(allts,nominal)
   if actual is None or 2*abs(actual-nominal)>NATIVE:continue
   points=[x for x in all_points if x[0]==actual]
   if not points:continue
   _,tok,stem=min(points,key=lambda x:(x[1],x[2]));rows=shards[stem];idx=next(i for i,x in enumerate(rows) if x['token']==tok and x['timestamp_us']==actual)
   if idx<40 or idx+120>=len(rows):continue
   raw=rows[idx-40:idx+121]
   if len(raw)!=161 or not gaps_ok(raw):continue
   anchor=rows[idx];start=raw[0];end=raw[-1]
   labels={'missing_goal_at_anchor':anchor['goal_missing'],'missing_goal_at_start':start['goal_missing'],'edge_scene':anchor['edge_scene'],'empty_route_at_start':start['route_state']=='empty','route_none_at_start':start['route_state']=='none'}
   candidates.append({'grid_index':j,'nominal_grid_timestamp_us':nominal,'actual_anchor_timestamp_us':actual,'actual_anchor_token':tok,'source_row_index':idx,'shard_stem':stem,'member_path':anchor['member_path'],'db_bytes':anchor['db_bytes'],'start_token':start['token'],'start_timestamp_us':start['timestamp_us'],'end_token':end['token'],'end_timestamp_us':end['timestamp_us'],'raw_row_count':161,'expected_tokens_sha256':sha(canon([x['token'] for x in raw[::2]])),'expected_timestamps_sha256':sha(canon([x['timestamp_us'] for x in raw[::2]])),'map_name':maps[stem]['map_name'],'map_version':maps[stem]['map_version'],'start_route_state':start['route_state'],'labels':labels})
  scenarios=get_nuplan_scenarios(str(dbpaths[0].parent),str(a.maps),logs=[p.stem for p in dbpaths]);seqs=[]
  for s in scenarios:
   ts=[int(s.get_time_point(i).time_us) for i in range(s.get_number_of_iterations())]
   seqs.append({'log_name':str(s.log_name),'scenario_token':str(s.scenario_name).lower(),'times':ts})
  for c in candidates:
   ovs=sorted([{'old_log_name':q['log_name'],'old_scenario_token':q['scenario_token']} for q in seqs if scene_covers(q,c['actual_anchor_timestamp_us'])],key=lambda q:(q['old_log_name'],q['old_scenario_token']))
   c['old_c6']=bool(ovs);c['old_overlap_identities']=ovs
  ovs=[c for c in candidates if c['old_c6']];overlap=min(ovs,key=lambda c:(c['actual_anchor_timestamp_us'],c['actual_anchor_token'],c['old_overlap_identities'][0]['old_log_name'],c['old_overlap_identities'][0]['old_scenario_token'])) if ovs else None
  if overlap:overlap={**overlap,'slot':'overlap','canonical_old_scenario':overlap['old_overlap_identities'][0]}
  pool=[c for c in candidates if (overlap is None or (c['actual_anchor_timestamp_us'],c['actual_anchor_token'])!=(overlap['actual_anchor_timestamp_us'],overlap['actual_anchor_token'])) and any(c['labels'].values())]
  def rank(c):
   labs={k for k,v in c['labels'].items() if v};return (-len(labs-represented),-len(labs),c['actual_anchor_timestamp_us'],c['actual_anchor_token'])
  stress=min(pool,key=rank) if pool else None
  if stress:
   stress={**stress,'slot':'stress','canonical_old_scenario':stress['old_overlap_identities'][0] if stress['old_overlap_identities'] else None};represented.update(k for k,v in stress['labels'].items() if v)
  counts={k:sum(1 for c in candidates if c['labels'][k]) for k in LABELS}
  out.append({'recording_id':rec_id,'split':split,'vehicle_day':rr[0]['vehicle_day'],'eligible_raw_anchor_count':len(candidates),'old_c6_candidate_count':len(ovs),'stress_label_candidate_counts':counts,'overlap_selection':overlap,'stress_selection':stress,'stress_status':'SELECTED' if stress else 'NO_STRESS_CANDIDATE'})
 stable={'schema':'anchor-81-trial-manifest-v0.1','selection_rule':'utf8 recording order; overlap lexicographic first old_C6; stress greedy unseen-label count,total-label count,timestamp,token','allowlist_sha256':hashlib.sha256(a.allowlist.read_bytes()).hexdigest(),'represented_stress_labels':sorted(represented),'recordings':out,'selected_count':sum((1 if x['overlap_selection'] else 0)+(1 if x['stress_selection'] else 0) for x in out)}
 manifest={**stable,'selection_sha256':sha(canon(stable)),'generated_server_utc':time.strftime('%Y-%m-%dT%H:%M:%SZ',time.gmtime()),'elapsed_s':time.monotonic()-t0}
 a.out.write_bytes(json.dumps(manifest,indent=2,sort_keys=True).encode()+b'\n');print(json.dumps({'out':str(a.out),'selection_sha256':manifest['selection_sha256'],'selected_count':manifest['selected_count'],'represented_stress_labels':manifest['represented_stress_labels'],'elapsed_s':manifest['elapsed_s']}))
if __name__=='__main__':main()
