"""Only nuPlan-val token/timestamp/tag metadata; strict SQLite authorizer."""
from pathlib import Path
import json,sqlite3,csv,hashlib,sys,time,bisect
from common import ROOT,read,sha,write,register
from d_rules import spaced,round_robin,key,overlaps
REMOTE=Path('/root/autodl-tmp');RAW=REMOTE/'nuplan_confirmation_v1_1/databases';OLD=REMOTE/'selector_selection_development_v1/development';OUT=ROOT/'D_preparation'
ALLOWED={'log':{'logfile','location'},'lidar_pc':{'token','timestamp'},'scenario_tag':{'lidar_pc_token','type'}}
def authorizer(action,a,b,db,trigger):
 if action==sqlite3.SQLITE_READ:return sqlite3.SQLITE_OK if a in ALLOWED and b in ALLOWED[a] else sqlite3.SQLITE_DENY
 if action in [sqlite3.SQLITE_SELECT,sqlite3.SQLITE_FUNCTION]:return sqlite3.SQLITE_OK
 return sqlite3.SQLITE_DENY
def metadata_query(p,allowed,reserved,access):
 group=p.stem.rsplit('_',2)[0];assert group in allowed and group not in reserved
 assert p.resolve().is_relative_to(RAW.resolve()) and '/val/' in p.as_posix()
 con=sqlite3.connect(p.resolve().as_uri()+'?mode=ro',uri=True);con.set_authorizer(authorizer);log=[]
 try:
  con.set_trace_callback(log.append)
  logfile,location=con.execute('SELECT logfile,location FROM log').fetchone()
  lo,hi=con.execute('SELECT min(timestamp),max(timestamp) FROM lidar_pc').fetchone()
  rows=con.execute('SELECT lower(hex(lp.token)),min(st.type),lp.timestamp FROM scenario_tag st JOIN lidar_pc lp ON lp.token=st.lidar_pc_token GROUP BY lp.token ORDER BY lp.timestamp').fetchall()
 finally:con.close()
 access.append(dict(database=str(p),group=group,SQL=log,read_only=True,column_whitelist=ALLOWED,labels_or_coordinates_read=False))
 digest=hashlib.sha256(json.dumps([logfile,location,lo,hi,rows],separators=(',',':')).encode()).hexdigest()
 return logfile,location,lo,hi,rows,digest
def main():
 reg=register();OUT.mkdir(exist_ok=True);started=time.time();plan=read(OLD/'plan.json');reservation=read(OLD/'confirmation_reservation.json');assert reservation['labels_read'] is False and reservation['model_inference'] is False
 excluded=read(OLD/'exclusion_inventory.json');dev=set(plan['development_groups']);reserved=set(reservation['groups']);assert len(dev)==12 and len(reserved)==3 and not dev&reserved
 for name in ['old100','previous_confirmation','backbone_training']:assert not dev&set(excluded[name]['groups'])
 sf=read(OLD/'SF_extraction.json');attempts=sf['attempts'];observed={r['scene_id'] for r in attempts};observed.update(e['scene_id'] for e in sf['entries']);oldc={r['scene_id']:r for x in plan['groups'] for r in x['candidates']};windows={g:[] for g in dev}
 for s in observed:
  assert s in oldc;s0=oldc[s];t=s0['seed_timestamp_us'];windows[s0['group']].append((t-68000000,t+65000000))
 inventory=sorted(RAW.glob('**/*.db'));files=[p for p in inventory if p.stem.rsplit('_',2)[0] in dev];allparents={p.stem.rsplit('_',2)[0] for p in inventory}
 assert dev<=allparents and reserved<=allparents
 access=[];dbproof=[];candidates={};reject=[];dups=[];errors=[]
 for i,p in enumerate(files):
  group=p.stem.rsplit('_',2)[0];st=p.stat()
  try:
   logfile,location,lo,hi,rows,digest=metadata_query(p,dev,reserved,access)
   dbproof.append(dict(database=str(p),group=group,bytes=st.st_size,mtime_ns=st.st_mtime_ns,min_timestamp_us=lo,max_timestamp_us=hi,metadata_sha256=digest,tagged_tokens=len(rows)))
   for token,stype,t in rows:
    sid=token+'__0';row=dict(scene_id=sid,scenario_token=token,scenario_type=stype,seed_timestamp_us=t,database=str(p),database_bytes=st.st_size,database_mtime_ns=st.st_mtime_ns,database_metadata_sha256=digest,database_timestamp_range_us=[lo,hi],logfile=logfile,location=location,group=group,partition='nuPlan-val')
    if sid in observed:reject.append(dict(scene_id=sid,group=group,reason='previously_attempted_scene'));continue
    if not lo+8000000<=t<=hi-5000000:reject.append(dict(scene_id=sid,group=group,reason='shard_timestamp_margin'));continue
    candidatekey=(group,sid)
    if candidatekey in candidates:
     prev=candidates[candidatekey];assert prev['seed_timestamp_us']==t;dups.append(dict(scene_id=sid,group=group,duplicate_database=str(p),retained_database=prev['database']));continue
    candidates[candidatekey]=row
   assert (p.stat().st_size,p.stat().st_mtime_ns)==(st.st_size,st.st_mtime_ns)
  except Exception as exc:errors.append(dict(database=str(p),group=group,error=type(exc).__name__+': '+str(exc)))
  if i%10==0:print('D_METADATA_SHARD',i+1,len(files),len(candidates),flush=True)
 groups={};spacing=[]
 for g in sorted(dev):
  chosen,reasons=spaced([r for (grp,s),r in candidates.items() if grp==g],windows[g]);groups[g]=chosen;spacing.extend(dict(x,group=g) for x in reasons)
 queue=round_robin(groups)
 for r in queue:
  assert r['scene_id'] not in observed and r['group'] in dev and r['group'] not in reserved
  assert not any(overlaps((r['seed_timestamp_us']-8000000,r['seed_timestamp_us']+5000000),w) for w in windows[r['group']])
 for g,rr in groups.items():assert all(b['seed_timestamp_us']-a['seed_timestamp_us']>=15000000 for a,b in zip(rr,rr[1:]))
 assert len({(r['group'],r['scene_id']) for r in queue})==len(queue)
 assert all(r['group'] in dev and r['group'] not in reserved for r in access)
 write(OUT/'raw_metadata_candidates.json',list(candidates.values()));write(OUT/'queue.json',queue);write(OUT/'rejections.json',reject+spacing);write(OUT/'duplicate_shards.json',dups);write(OUT/'database_sources.json',dbproof);write(OUT/'SQL_access_audit.json',access);write(OUT/'technical_metadata_errors.json',errors)
 write(OUT/'confirmation_reservation.json',reservation);write(OUT/'exclusion_inventory.json',excluded);write(OUT/'prior_attempt_exclusion.json',dict(scene_ids=sorted(observed),windows=windows,all_previous_attempts_excluded=True))
 manifest=dict(registration=reg,dataset='nuPlan-val',source_plan_sha256=sha(OLD/'plan.json'),old_attempt_source_sha256=sha(OLD/'SF_extraction.json'),confirmation_sha256=sha(OLD/'confirmation_reservation.json'),available_DB_shards=len(inventory),available_recordings=len(allparents),development_recordings=sorted(dev),development_DB_shards=len(files),confirmation_groups=sorted(reserved),confirmation_content_access=False,all_read_DB_groups=sorted({r['group'] for r in access}),raw_distinct_eligible_tagged_scenes=len(candidates),selected_new_nonoverlapping_scenes=len(queue),groups_with_candidates=sum(bool(v) for v in groups.values()),metadata_failures=len(errors),pool_enumeration_complete=not errors,no_ten_candidate_cap=True,no_one_scene_per_recording_cap=True,WF_native_eligibility_not_yet_evaluated=True,SF_success_not_required=True,prior_attempt_scenes_excluded=len(observed),SQL_labels_or_coordinates_read=False,policy_inference=False,gain_acquisition=False,acquisition_complete=False,preparation_complete=not errors,selected_dangerous_new_count=None,episode_count=None,confirmation_adequacy_not_established=True,per_recording_counts={g:len(rr) for g,rr in groups.items()},seconds=time.time()-started)
 manifest['files']={p.name:sha(p) for p in OUT.glob('*.json')};write(OUT/'manifest.json',manifest)
 with (OUT/'queue.csv').open('w',newline='',encoding='utf-8-sig') as h:
  keys=list(queue[0]) if queue else ['scene_id'];w=csv.DictWriter(h,fieldnames=keys);w.writeheader();w.writerows(queue)
 assert sha(OLD/'confirmation_reservation.json')==manifest['confirmation_sha256']
 print('D_PREPARATION_COMPLETE',len(queue),'RECORDINGS',len(dev),'ERRORS',len(errors),flush=True)
if __name__=='__main__':main()
