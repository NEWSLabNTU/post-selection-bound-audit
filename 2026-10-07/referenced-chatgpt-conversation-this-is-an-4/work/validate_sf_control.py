import json
from pathlib import Path
import numpy as np
from cross_backbone.common import config,write,load_npz
from cross_backbone.panel import panel,scene
from cross_backbone.adapters import create

c=config('config.server.json');p=panel(c);adapter=create(c,'SF');rows=[]
for e in p['entries']:
    s=scene(c,e,'SF');base=adapter.get_native_topk(s)
    y=adapter.predict_subset(s,base)
    repeat=adapter.predict_subset(s,base)
    j=adapter.evaluate_subset(s,base)['J']
    old=float(load_npz(Path(c['sf_source'])/'prepared'/e['scene_id']/'gains.npz')['J0'])
    rows.append(dict(scene_id=e['scene_id'],J0=j,original_J0=old,error_m=abs(j-old),repeat_max_error=float(np.abs(y-repeat).max())))
result=dict(scope='Independent SF native baseline control; does not bypass cross-model alignment gate',
            scenes=100,rows=rows,maximum_J0_error_m=max(r['error_m'] for r in rows),
            maximum_prediction_repeat_error=max(r['repeat_max_error'] for r in rows),
            passed=all(r['error_m']<=c['tolerances']['gain_replay'] and r['repeat_max_error']<=c['tolerances']['forward'] for r in rows))
write(Path(c['run_root'])/'audit/SF_control_baseline_probe.json',result)
print({k:v for k,v in result.items() if k!='rows'},flush=True)
