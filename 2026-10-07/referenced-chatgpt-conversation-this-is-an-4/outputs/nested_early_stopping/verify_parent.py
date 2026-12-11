"""Full replay of the300 existing source scenes in certified outer folds0..2."""
from bootstrap import *
from skill_context_selector_v2.motion import load
from cross_backbone.legacy_core import future_features
import torch,numpy as np
torch.set_num_threads(1);p=read(SNAPSHOT/'panel.json');c=motion_config();rows=[]
for f in range(3):
    s=p['splits'][str(f)]
    for k in range(5):
        part='train' if k<4 else 'test';label='motion_inner_'+str(k) if k<4 else 'motion_final'
        ids=s['inner'][k]['predict_ids'] if k<4 else s['outer_test'];train=s['inner'][k]['train_ids'] if k<4 else s['outer_train']
        path=ASSETS/'parent_weights'/str(f)/(label+'.pt');meta=read(path.with_suffix('.json'))
        assert sha(path)==meta['sha256'] and set(meta['contract']['train_ids'])==set(train) and not set(ids)&set(train)
        model=load(path,c,'cpu')
        for sid in ids:
            inp=load_npz(ASSETS/'prepared'/sid/'inputs.npz');expected=recover_future16(feature(None,'SF',f,part,sid),p['native_N']['SF'][sid])
            current=future_features(inp,predict(model,inp));error=np.abs(current-expected)
            not_time=np.arange(16)!=13;assert float(error[:,not_time].max())<2e-4
            for agent in np.flatnonzero(error[:,13]>.01):
                index=int(round(expected[agent,13]/.5))-1
                assert abs(current[agent,index]-current[agent,:6].min())<2e-4
            rows.append(dict(fold=f,scene_id=sid,part=part,donor=label,max_nontime_error=float(error[:,not_time].max()),
                times_tied=int((error[:,13]>.01).sum()),training_ids=train,predicted_scene_seen=False))
    print('PARENT_FULL_REPLAY_FOLD_PASSED',f,flush=True)
assert len(rows)==300
write(HERE/'results/audit/verified_legacy_parent_sources.json',dict(passed=True,scenes_replayed=300,rows=rows,
    max_nontime_error=max(x['max_nontime_error'] for x in rows),frozen_CPU_GPU_tie_tolerance=2e-4))
