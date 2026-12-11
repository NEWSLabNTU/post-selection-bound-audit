"""Read-only identifiers/timestamps audit; no predictor or future-state imports."""
import bisect,csv,hashlib,json,math,sqlite3,struct,time
from pathlib import Path
ROOT=Path(__file__).resolve().parent
DATA=Path('/root/autodl-tmp/data_expansion_audit_v1')
def sha(p):return hashlib.sha256(Path(p).read_bytes()).hexdigest()
def f32(x):return struct.unpack('f',struct.pack('f',x))[0]
def pool_bounds(frames,elapsed):
 union=set().union(*map(set,frames));good=set(frames[0])&set(frames[-1]) if f32(elapsed)>=f32(1.8) else set()
 n=len(good);excess=max(0,len(union)-100)
 return dict(union=len(union),uncapped=n,N_lower=max(0,n-excess),N_upper=min(n,100),exact=len(union)<=100)
def tests():
 assert pool_bounds([{1,2},{2,3}],1.9)['N_lower']==1
 assert pool_bounds([{1},{1}],1.7)['N_upper']==0
 b=pool_bounds([set(range(101)),set(range(101))],1.9);assert b['N_lower']==b['N_upper']==100
 # Native ones-padding + timestamp filter: absence at first OR last fails.
 for frames in [[{1,2},{1,3},{1,2}], [{1},set(),{1}], [set(),{1},{1}]]:
  ids=list(set().union(*frames));fake={a:[1.]*len(frames) for a in ids}
  for i,ff in enumerate(frames):
   for a in ff:fake[a][i]=f32(i*1.9/(len(frames)-1))
  expected=sum(v[0]<.5 and v[-1]>=f32(1.8) for v in fake.values())
  assert pool_bounds(frames,1.9)['N_lower']==expected
 return dict(native_endpoint_mask_equivalence=True,cap_bounds_test=True,metadata_only=True)
def audit_db(row):
 p=Path(row['file']);assert p.parent.name==row['partition']
 c=sqlite3.connect(p.as_uri()+'?mode=ro',uri=True);c.execute('PRAGMA query_only=ON')
 allowed={'lidar_pc','lidar','lidar_box','track','category','ego_pose','log'};access={}
 def author(action,a,b,database,trigger):
  if action==sqlite3.SQLITE_READ:
   if a not in allowed:return sqlite3.SQLITE_DENY
   if a=='ego_pose' and b!='token':return sqlite3.SQLITE_DENY
   if a=='lidar_box' and b not in {'token','lidar_pc_token','track_token'}:return sqlite3.SQLITE_DENY
   access.setdefault(a,set()).add(b)
  if action in [sqlite3.SQLITE_INSERT,sqlite3.SQLITE_UPDATE,sqlite3.SQLITE_DELETE,sqlite3.SQLITE_CREATE_TABLE,sqlite3.SQLITE_DROP_TABLE]:return sqlite3.SQLITE_DENY
  return sqlite3.SQLITE_OK
 c.set_authorizer(author)
 sensors=c.execute('SELECT token FROM lidar WHERE channel=?',('MergedPointCloud',)).fetchall()
 if len(sensors)!=1:
  sensors=c.execute('SELECT token FROM lidar WHERE channel=?',('MERGED_PC',)).fetchall()
 assert len(sensors)==1,'Cannot uniquely identify merged lidar sensor'
 # Future existence is identifier-only; never reads ego_pose state columns.
 timeline=c.execute('SELECT lp.token,lp.timestamp,lp.ego_pose_token FROM lidar_pc lp WHERE lp.lidar_token=? ORDER BY lp.timestamp ASC',(sensors[0][0],)).fetchall()
 times=[r[1] for r in timeline];assert len(set(times))==len(times) and times==sorted(times)
 n=len(timeline);eligible=[];raw_grid=0;reasons={};begin=times[0]+2_000_000;end=times[-1]-3_000_000
 for target in range(begin,end+1,15_000_000):
  raw_grid+=1;i=bisect.bisect_left(times,target);choices=[j for j in [i-1,i] if 0<=j<n];i=min(choices,key=lambda j:(abs(times[j]-target),j))
  if abs(times[i]-target)>75_000:reasons['grid_gap']=reasons.get('grid_gap',0)+1;continue
  if i<40 or i+60>=n:reasons['sample_rows_missing']=reasons.get('sample_rows_missing',0)+1;continue
  hh=[i-off for off in range(40,0,-2)];ff=[i+off for off in range(2,61,2)]
  if any(timeline[j][2] is None for j in hh+ff+[i]):reasons['ego_token_missing']=reasons.get('ego_token_missing',0)+1;continue
  if any(times[b]-times[a]>100_000 for a,b in zip(range(i-40,i+60),range(i-39,i+61))):reasons['frame_gap']=reasons.get('frame_gap',0)+1;continue
  eligible.append((i,hh,ff))
 # grid>=15s, no overlaps of [-2,+3] evaluation intervals.
 unique={timeline[i][0]:(i,hh,ff) for i,hh,ff in eligible};eligible=list(unique.values())
 def key(v):return hashlib.sha256(('power-capacity-v1-20261012|'+row['group']+'|'+timeline[v[0]][0].hex()).encode()).hexdigest()
 chosen=sorted(sorted(eligible,key=key)[:20],key=lambda v:v[0]);scene_rows=[]
 counts={k:0 for k in ['SF_truncated_lower','SF_truncated_upper','WF_truncated_lower','WF_truncated_upper','SF_below_K_lower','SF_below_K_upper','WF_below_K_lower','WF_below_K_upper','ambiguous_cap100']}
 for i,hh,ff in chosen:
  hist=[]
  for j in hh:
   token=timeline[j][0]
   rr=c.execute('SELECT lb.track_token FROM lidar_box lb JOIN track t ON t.token=lb.track_token JOIN category cat ON cat.token=t.category_token WHERE lb.lidar_pc_token=? AND cat.name IN (?,?,?)',(token,'vehicle','pedestrian','bicycle')).fetchall()
   hist.append({z[0] for z in rr})
  b=pool_bounds(hist,(times[hh[-1]]-times[hh[0]])/1e6)
  counts['ambiguous_cap100']+=not b['exact']
  for model,K in [('SF',18),('WF',19)]:
   counts[model+'_truncated_lower']+=b['N_lower']>K;counts[model+'_truncated_upper']+=b['N_upper']>K
   counts[model+'_below_K_lower']+=b['N_upper']<K;counts[model+'_below_K_upper']+=b['N_lower']<K
  if row['partition']=='ordinary_development':scene_rows.append(dict(group=row['group'],city=row['city'],file=row['file'],scene_id=timeline[i][0].hex()+'__0',timestamp_us=times[i],**b))
 c.close()
 return dict(group=row['group'],city=row['city'],partition=row['partition'],N_grid=raw_grid,N_temporal_available=len(eligible),N_selected=len(chosen),counts=counts,technical_reasons=reasons,queried_columns={k:sorted(v) for k,v in access.items()}),scene_rows
def main():
 reg=json.loads((ROOT/'REGISTRATION.json').read_text())
 for n,h in reg['scientific_sources_SHA256'].items():assert sha(ROOT/n)==h,n
 scope=Path('/root/autodl-tmp/local_source_scope_audit_v3/SOURCE_SCOPE_AUDIT.json')
 assert sha(scope)==reg['source_scope_SHA256']
 v=json.loads(scope.read_text());assert v['recording_independence_supported_under_attested_scope'] and v['overlap_with_mini52']==0
 assert sha(DATA/'NEW_DATA_PARTITION.json')==reg['partition_SHA256']
 with (DATA/'new_data_manifest.csv').open(newline='',encoding='utf-8-sig') as f:rows=list(csv.DictReader(f))
 assert len(rows)==100 and len({r['group'] for r in rows})==100
 part=json.loads((DATA/'NEW_DATA_PARTITION.json').read_text());lookup={r['group']:r for r in part['rows']}
 assert set(lookup)=={r['group'] for r in rows}
 for r in rows:assert (r['partition'],r['city'],Path(r['file']).name)==(lookup[r['group']]['partition'],lookup[r['group']]['city'],lookup[r['group']]['filename'])
 records=[];scenes=[]
 for row in sorted(rows,key=lambda x:(x['partition'],x['group'])):
  rr,ss=audit_db(row);records.append(rr);scenes.extend(ss)
  print('CAPACITY',row['partition'],len(records),rr['N_selected'],flush=True)
 out=dict(schema=1,records=records,tests=tests(),registration_SHA256=sha(ROOT/'REGISTRATION.json'),model_forward=False,future_state_access=False,new_gain_labels=False,sealed_label_access=False,sealed_output='recording-level aggregate counts only',full_native_evaluability_certified=False,notes='Timeline/history-candidate capacity; native map/builder validation pending. Cap100 ambiguity uses bounds; no raw candidate density replaces native rules.')
 (ROOT/'CAPACITY.json').write_text(json.dumps(out,indent=2),encoding='utf-8')
 with (ROOT/'development_anchors.csv').open('w',newline='',encoding='utf-8-sig') as f:
  w=csv.DictWriter(f,fieldnames=list(scenes[0]) if scenes else ['group']);w.writeheader();w.writerows(scenes)
 print('CAPACITY_COMPLETE',len(records),len(scenes),flush=True)
if __name__=='__main__':main()
