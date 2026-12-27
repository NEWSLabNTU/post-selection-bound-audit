"""Independent offline metadata replay from the predetermined development history only. No model."""
from pathlib import Path
import sys,io,json,hashlib,zipfile
import numpy as np
q=Path(__file__).resolve().parent
t=q.parents[2]
sys.path.insert(0,str(t/'cl471_wayformer_training/cl787_stage_a'))
from wfledger.history import Window,AGENT_FIELDS,MAP_FIELDS,validate_window,build_action,action_key,input_sha
from wfledger.storage import array_sha,canonical,digest
def pinned(p,h):
 b=p.read_bytes()
 assert digest(b)==h
 return json.loads(b)
refs=pinned(q/'refs41.json','5f6f20f21511a36312864bd66fe227e49e9cced4b1781807867d6f9b1bc14296')
sub=pinned(q/'subset41.json','d05d409a2a011e1f6e81ae22d40f0ffb8e6a72645afdc7553167fde5ec751026')
with zipfile.ZipFile(q/'inputs41/cache0000.zip') as z:
 index=z.read('INDEX.json')
 assert digest(index)==sub['cache']
 rows=json.loads(index)['windows']
 total=0
 for i in sub['indices']:
  r=rows[i]
  b=z.read(r['window_id']+'.npz')
  assert digest(b)==r['shard_sha256']
  with np.load(io.BytesIO(b),allow_pickle=False) as a:
   w=Window(r['key'],r['vehicle_day'],r['coverage'],tuple(r['slot_ids']),tuple(r['candidate_ids']),
            {k:a['s0_'+k] for k in AGENT_FIELDS},{k:a['cand_'+k] for k in AGENT_FIELDS},{k:a[k] for k in MAP_FIELDS})
  validate_window(w)
  assert w.history_sha256==r['history_sha256']
  mh=array_sha(w.maps)
  history=[input_sha(w,*build_action(w,op),mh) for op in w.actions]
  n=len(w.actions)
  meta=dict(window_id=w.identity,key=w.key,vehicle_day=w.vehicle_day,slot_ids=w.slot_ids,candidate_ids=w.candidate_ids,
            actions=[action_key(w,op) for op in w.actions],input_sha256=history,batches=[(j,min(n,j+128)) for j in range(0,n,128)])
  h=digest(canonical(meta))
  print(i,n,h,[v[i][2] for v in refs.values()])
  assert all(v[i][:3]==[w.identity,n,h] for v in refs.values())
  total+=n
 print('MATCHED',len(sub['indices']),total,len(refs))
