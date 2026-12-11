import json,hashlib
from pathlib import Path
N=Path('/root/autodl-tmp/autobot_data_check_v1');P=Path('/root/autodl-tmp/autobot_prepare_v1')
w=json.loads((P/'manifests/FINAL_VALIDATION_WINDOWS.json').read_text())['windows'];cache=[x for x in json.loads((N/'item7/cache_keys.json').read_text()) if x['role']=='validation']
assert len(w)==len(cache)==218
checks=dict(anchor_unique=len({x['anchor_token'] for x in w})==218,recording_grid_unique=len({(x['recording'],x['grid_timestamp_us']) for x in w})==218,scenario_id_unique=len({x['sn_id'] for x in w})==218,scene_id_is_minus2s=all(x['sn_id']==x['expected_tokens'][0] and x['anchor_token']==x['expected_tokens'][20] for x in w),cache_ids_exact={x['sn_id'] for x in w}=={x['scenario_id'] for x in cache})
rows=[dict(anchor_token=x['anchor_token'],recording=x['recording'],grid_timestamp_us=x['grid_timestamp_us'],scenario_id=x['sn_id']) for x in w]
(N/'item5/validation_identity.json').write_text(json.dumps(dict(windows=218,checks=checks,mapping=rows,all_pass=all(checks.values())),indent=1));assert all(checks.values())
print('VALIDATION_IDENTITY_PASS',218)
