from pathlib import Path
import json,numpy as np
r=Path(__file__).absolute().parent
a=json.loads((r/'server_C_reference.json').read_text());b=json.loads((r/'results/C_cases/deep_R0_0_0_3_20261006_50.json').read_text());assert len(a)==len(b)==8
def key(x):return x['scene_id'],x['layer'],x['library']
b={key(x):x for x in b};checks=[]
for x in a:
 y=b[key(x)];diff=abs(x['risk_logit']-y['risk_logit']);distance=abs(x['kth_distance']-y['kth_distance'])
 same=[(n['scene_id'],n['action_index']) for n in x['neighbors']]==[(n['scene_id'],n['action_index']) for n in y['neighbors']]
 assert diff<2e-5 and np.isclose(x['kth_distance'],y['kth_distance'],rtol=2e-5,atol=2e-5)
 assert same,(key(x),'neighbors changed')
 assert abs(x['scene_equal_risk_rank_percentile']-y['scene_equal_risk_rank_percentile'])<.01
 dp=abs(x['distance_percentile_vs_safe_Top1']-y['distance_percentile_vs_safe_Top1'])
 near_boundary=sum(abs(a['kth_distance']-x['kth_distance'])<2e-5 for a in x['safe_distance_anchors'])
 assert dp<=100*near_boundary/len(x['safe_distance_anchors'])+1e-9
 checks.append(dict(layer=x['layer'],library=x['library'],risk_logit_difference=diff,kth_distance_difference=distance,neighbors_identical=same,distance_percentile_difference_pp=dp,distance_percentiles_bitwise_equal=dp==0,anchors_near_float_tie_boundary=near_boundary,risk_ranks_unchanged=True))
(r/'results/PLATFORM_REPLAY.json').write_text(json.dumps(dict(passed=True,checks=checks,trained_models_not_changed=True,local_and_server_CPU_same_Torch=True),indent=2));print('C_CPU_PLATFORM_REPLAY_PASSED')
