"""Pure, outcome-blind pool selection and operational future episode accounting."""
import hashlib,bisect
SALT='wf-risk-development-v2-20261011'
def key(v):return hashlib.sha256((SALT+'|'+v).encode()).hexdigest()
def overlaps(a,b):return a[0]<=b[1] and b[0]<=a[1]
def spaced(candidates,used_envelopes,gap=15000000):
 chosen=[];times=[];rejected=[]
 for row in sorted(candidates,key=lambda r:(key(r['scene_id']),r['scene_id'])):
  t=row['seed_timestamp_us'];window=(t-8000000,t+5000000)
  if any(overlaps(window,x) for x in used_envelopes):rejected.append(dict(scene_id=row['scene_id'],reason='prior_observed_window_overlap'));continue
  i=bisect.bisect_left(times,t)
  if (i and t-times[i-1]<gap) or (i<len(times) and times[i]-t<gap):rejected.append(dict(scene_id=row['scene_id'],reason='outcome_blind_temporal_spacing'));continue
  bisect.insort(times,t);chosen.append(row)
 return sorted(chosen,key=lambda r:(r['seed_timestamp_us'],r['scene_id'])),rejected
def round_robin(groups):
 out=[];order=sorted(groups,key=key);maximum=max([len(groups[g]) for g in order],default=0)
 for i in range(maximum):
  for g in order:
   if i<len(groups[g]):out.append(dict(groups[g][i],queue_index=len(out),group_order=order.index(g)))
 return out
def episode_clusters(positive_rows,gap=60000000):
 # A policy/seed repetition never creates another observed prediction-harm episode.
 unique={(r['group'],r['scene_id']):r for r in positive_rows};groups={}
 for row in unique.values():groups.setdefault(row['group'],[]).append(row)
 out=[]
 for group,rows in sorted(groups.items()):
  current=[];last=None
  for row in sorted(rows,key=lambda r:(r['seed_timestamp_us'],r['scene_id'])):
   t=row['seed_timestamp_us']
   if current and t-last>gap:out.append(dict(group=group,scene_ids=[r['scene_id'] for r in current],start_us=current[0]['seed_timestamp_us'],end_us=last));current=[]
   current.append(row);last=t
  if current:out.append(dict(group=group,scene_ids=[r['scene_id'] for r in current],start_us=current[0]['seed_timestamp_us'],end_us=last))
 return out
def closed_episodes(positive_rows,processed_through_us,finished_groups=(),gap=60000000):
 out=[]
 for e in episode_clusters(positive_rows,gap):
  closed=e['group'] in finished_groups or processed_through_us.get(e['group'],-1)>e['end_us']+gap
  out.append(dict(e,closed=closed,operational_proxy_not_physical_event=True))
 return out
