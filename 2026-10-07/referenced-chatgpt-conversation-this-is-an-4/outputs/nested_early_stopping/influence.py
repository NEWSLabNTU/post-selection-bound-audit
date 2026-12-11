"""Predefined WF extreme-scene sensitivity; never a checkpoint criterion."""
from bootstrap import *
from cross_backbone.common import write_csv
import csv,numpy as np
plan=read(HERE/'plan.json');root=Path(plan['run_root']);s=read(root/'tables/summary.json')
with (root/'tables/per_scene.csv').open(encoding='utf-8-sig') as f:rows=list(csv.DictReader(f))
sid='aefc75dc572356d4__0';result=[]
for variant in ['fixed100','fixed1000','inner_stopped']:
    rr=[x for x in rows if x['model']=='WF' and x['variant']==variant]
    ext=[float(x['U']) for x in rr if x['scene_id']==sid];other=[float(x['U']) for x in rr if x['scene_id']!=sid]
    mean=float(np.mean([float(x['U']) for x in rr]));result.append(dict(model='WF',variant=variant,
        mean_U_all100=mean,predefined_extreme_scene=sid,extreme_scene_mean_U=float(np.mean(ext)),
        extreme_catastrophic_seeds=sum(x<-.5 for x in ext),mean_U_other99=float(np.mean(other)),
        extreme_contribution_to_all100_mean=float(np.mean(ext))/100,scene_removed_from_main=False))
baseline=next(x for x in result if x['variant']=='fixed100')
for r in result:
    r['delta_U_vs_fixed100']=r['mean_U_all100']-baseline['mean_U_all100']
    r['extreme_contribution_to_delta']=(r['extreme_scene_mean_U']-baseline['extreme_scene_mean_U'])/100
    r['other99_delta_U']=r['mean_U_other99']-baseline['mean_U_other99']
write_csv(root/'tables/WF_fixed_extreme_sensitivity.csv',result)
print('WF_PREDEFINED_EXTREME_SENSITIVITY_COMPLETE')
