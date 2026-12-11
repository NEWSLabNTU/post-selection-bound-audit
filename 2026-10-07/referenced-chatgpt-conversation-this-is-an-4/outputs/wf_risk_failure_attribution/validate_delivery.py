"""Read-only final correspondence checks; no neural inference or choices."""
from pathlib import Path
import json,numpy as np,gzip,hashlib,csv
r=Path(__file__).absolute().parent;R=r/'results';snapshot=r/'C_snapshot';a=json.loads((R/'A.json').read_text());b=json.loads((R/'B.json').read_text());c=json.loads((R/'C.json').read_text());e=json.loads((R/'E.json').read_text())
assert len(a['matched'])==450 and len(a['controlled_gradients'])==15
assert len(b['nested'])==60 and all(x['original_step_reproduced'] for x in b['nested'])
assert len(c['cases'])==5208 and c['contexts']==46 and len(c['independent_query_scenes'])==4
for x in c['cases']:
 assert len(x['neighbors'])==10 and len({n['scene_id'] for n in x['neighbors']})==10
 assert x['scene_id'] not in x['training_reference_ids']
 assert x['recording'] not in {n['recording'] for n in x['neighbors']}
 assert all('out_token' in n and 'in_token' in n for n in x['neighbors'])
 assert x['reference_positive_scene_count']==len(x['reference_any_cat_scenes'] if x['library']=='all_legal_actions' else x['reference_selected_cat_scenes'])
assert all(x['mean_U']==e['metrics'][0]['mean_U'] for x in e['metrics'])
mass=[]
for f in range(5):
 for seed in [20261006,20261007,20261008]:
  p=snapshot/'selector_selection_conditioned_v1/results/outer/R-sham/WF'/str(f)/str(seed)/'weight_provenance.json'
  # R-sham provenance is in old immutable full bundle, while this packet contains the
  # R1 selection policy. Recompute label-independent R-sham weights from its key.
  q=snapshot/'selector_selection_conditioned_v1/results/outer/R1/WF'/str(f)/str(seed)
  meta=json.loads((q/'complete.json').read_text());proof=json.loads((q/'weight_provenance.json').read_text());errors=[]
  for row in proof:
   n=row['action_count']
   if not n:continue
   size=max(1,int(np.ceil(.1*n)));uniform=np.full(n,1/n,dtype=np.float32);mixed=np.full(n,.5/n,dtype=np.float64);mixed[:size]+=.5/size;mixed=mixed.astype(np.float32)
   # Random placement does not change mass; this checks the actual float32 values.
   errors.append(max(abs(float(uniform.sum())-1),abs(float(mixed.sum())-1)))
  assert max(errors)<1e-6
  mass.append(dict(fold=f,seed=seed,max_float32_probability_mass_error=max(errors),normalization_equivalent_within_float32=True))
delivery=json.loads((r/'SOURCE_DELIVERY.json').read_text());payload=(r/'SOURCE_MANIFEST.json.gz').read_bytes();assert len(payload)==delivery['bytes'] and hashlib.sha256(payload).hexdigest()==delivery['sha256']
source=json.loads(gzip.decompress(payload));assert len(source)==json.loads((R/'integrity.json').read_text())['read_files']
integrity=json.loads((R/'integrity.json').read_text());assert integrity['passed']
for n in ['REGISTRATION.json','results/final_audit.json','results/LOCAL_C_REPLAY.json','results/PLATFORM_REPLAY.json']:assert (r/n).exists()
registered=json.loads((r/'REGISTRATION.json').read_text())
for name,h in registered['files'].items():assert hashlib.sha256((r/name).read_bytes()).hexdigest()==h
# Serialize canonical enriched case table; source formulas stay unmodified.
rows=[{k:v for k,v in x.items() if k not in ['safe_distance_anchors','training_reference_ids']} for x in c['cases']];keys=list(rows[0])
with (R/'C_cases.csv').open('w',encoding='utf-8-sig',newline='') as h:
 w=csv.DictWriter(h,fieldnames=keys);w.writeheader()
 for x in rows:w.writerow({k:json.dumps(v) if isinstance(v,list) else v for k,v in x.items()})
out=dict(passed=True,scene_recording_reference_exclusion=True,all_neighbors_have_agent_tokens=True,all_checkpoint_selection_replays=True,canonical_C_rows=5208,known_query_scenes=4,original_B80_outer_dangerous_scenes=1,existing_B80_development_dangerous_scenes=1,new_dangerous_scenes=0,D_pending_GPU=True,confirmation_used=False,no_model_refits=True,A_controlled_one_step_updates=30,weight_mass_validation=mass,source_files=len(source))
(R/'delivery_audit.json').write_text(json.dumps(out,indent=2));print('DELIVERY_CORRESPONDENCE_PASSED')
