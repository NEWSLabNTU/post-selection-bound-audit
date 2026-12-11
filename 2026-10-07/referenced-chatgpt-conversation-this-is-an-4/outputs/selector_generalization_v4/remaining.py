"""Outcome-blind remaining metadata pool, uniform all-attempt isolation."""
import sys,bisect,hashlib
from collections import Counter
from common import *
def key(x):return hashlib.sha256(('selector-development-v4-20261011|'+x).encode()).hexdigest()
def merge(intervals):
 out=[]
 for lo,hi in sorted(intervals):
  if out and lo<=out[-1][1]:out[-1]=(out[-1][0],max(hi,out[-1][1]))
  else:out.append((lo,hi))
 return out
def overlap(interval,merged):
 i=bisect.bisect_right(merged,(interval[1],float('inf')))-1
 return i>=0 and merged[i][1]>=interval[0]
def main():
 register();prep=PARENT/'wf_risk_cd_v2/D_preparation';m=read(prep/'manifest.json')
 for n in ['raw_metadata_candidates.json','queue.json','prior_attempt_exclusion.json','confirmation_reservation.json','exclusion_inventory.json']:assert sha(prep/n)==m['files'][n]
 raw=read(prep/'raw_metadata_candidates.json');prior=read(prep/'prior_attempt_exclusion.json');queue=read(prep/'queue.json');assert len(queue)==453
 dev=set(m['development_recordings']);reserved=set(m['confirmation_groups']);assert dev.isdisjoint(reserved)
 excluded=read(prep/'exclusion_inventory.json')
 for k in ['old100','previous_confirmation','backbone_training']:assert dev.isdisjoint(excluded[k]['groups'])
 windows={g:[tuple(w) for w in prior['windows'][g]] for g in dev}
 for q in queue:windows[q['group']].append((q['seed_timestamp_us']-68000000,q['seed_timestamp_us']+65000000))
 windows={g:merge(w) for g,w in windows.items()};attempted=set(prior['scene_ids'])|{q['scene_id'] for q in queue};counts=Counter();per={g:Counter() for g in dev};eligible={g:[] for g in dev}
 for x in raw:
  g=x['group'];assert g in dev and g not in reserved;t=x['seed_timestamp_us'];reason=None
  if x['scene_id'] in attempted:reason='prior_attempt_identity'
  elif overlap((t-8000000,t+5000000),windows[g]):reason='prior_attempt_temporal_envelope'
  if reason:counts[reason]+=1;per[g][reason]+=1
  else:eligible[g].append(x)
 selected={};spacing=0
 for g,rr in eligible.items():
  chosen=[];times=[]
  for x in sorted(rr,key=lambda x:(key(x['scene_id']),x['scene_id'])):
   t=x['seed_timestamp_us'];i=bisect.bisect_left(times,t)
   if (i and t-times[i-1]<15000000) or (i<len(times) and times[i]-t<15000000):spacing+=1;continue
   bisect.insort(times,t);chosen.append(x)
  selected[g]=sorted(chosen,key=lambda x:(x['seed_timestamp_us'],x['scene_id']))
 order=sorted(dev,key=key);new=[]
 for i in range(max([len(x) for x in selected.values()],default=0)):
  for g in order:
   if i<len(selected[g]):new.append(dict(selected[g][i],queue_index=len(new)))
 for x in new:assert not overlap((x['seed_timestamp_us']-8000000,x['seed_timestamp_us']+5000000),windows[x['group']]) and x['scene_id'] not in attempted
 assert len(new)+spacing+sum(counts.values())==len(raw)
 write(ROOT/'remaining/queue.json',new)
 write(ROOT/'remaining/audit.json',dict(passed=True,source_manifest_sha256=sha(prep/'manifest.json'),source_raw_metadata_sha256=sha(prep/'raw_metadata_candidates.json'),prior453_queue_sha256=sha(prep/'queue.json'),raw_metadata_candidates=len(raw),all_previous_attempts=len(attempted),eligible_before_spacing=sum(map(len,eligible.values())),remaining_queue=len(new),counts=dict(counts),spacing_rejections=spacing,per_recording={g:dict(per[g],remaining_before_spacing=len(eligible[g]),remaining_queue=len(selected[g])) for g in sorted(dev)},merged_exclusion_windows=windows,confirmation_used=False,labels_read=False,models_run=False,complete=True,stopping_reason='strict_isolation_remaining_development_pool_exhausted' if not new else 'remaining_queue_registered_before_labels',not_all_nuPlan_val_exhausted=True,development_groups=sorted(dev),confirmation_groups=sorted(reserved)))
 print('REMAINING_METADATA',len(raw),'QUEUE',len(new),'REASONS',dict(counts),flush=True)
if __name__=='__main__':main()
