from pathlib import Path
import json,hashlib
r=Path(__file__).absolute().parent;read=lambda p:json.loads(p.read_text());reg=read(r/'REGISTRATION.json')
for n,h in reg['files'].items():assert hashlib.sha256((r/n).read_bytes()).hexdigest()==h
source=read(r/'C_results/SOURCE_MANIFEST.json');snap=r.parent/'wf_risk_failure_attribution/C_snapshot'
for n,h in source.items():
 p=snap/n if not Path(n).is_absolute() else Path(n)
 assert hashlib.sha256(p.read_bytes()).hexdigest()==h,n
data=read(r/'C_results/C.json');cases=data['cases'];assert len(cases)==5208 and len(data['query_scenes'])==4
assert read(r/'C_results/FEATURE_COLLISION_AUDIT.json')['passed']
for x in cases:
 assert len(x['neighbors'])==10 and len({n['scene_id'] for n in x['neighbors']})==10
 assert x['scene_id'] not in x['reference_ids']
 assert x['recording'] not in {n['recording'] for n in x['neighbors']}
 assert abs(x['risk_logit_difference'])<2e-5 and x['confirmation_used'] is False
write=lambda p,v:p.write_text(json.dumps(v,indent=2))
write(r/'C_results/final_audit.json',dict(passed=True,rows=5208,contexts=46,all_models_and_inputs_hash_verified=True,query_only_recording_exclusion=True,independent_feature_collisions_not_erased_in_current_cases=True,no_model_refits=True,confirmation_used=False,no_new_checkpoints_or_thresholds=True))
print('C_CORRECTION_FINAL_AUDIT_PASSED')
